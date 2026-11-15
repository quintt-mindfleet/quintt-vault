#!/usr/bin/env node
'use strict';

/*
 * One-shot Cognito -> RDS identity-link runner.
 * - Reads only the hash-pinned local manifest.
 * - Reads Cognito and Secrets Manager through the caller's AWS CLI.
 * - Pipes a non-PII mapping plus DB credentials directly to the existing API
 *   container over SSH; no manifest or credential is written on the EC2 host.
 * - The remote runner verifies the official RDS CA in memory and inserts in one
 *   SERIALIZABLE transaction only after all assertions pass.
 */

const crypto = require('crypto');
const fs = require('fs');
const os = require('os');
const path = require('path');
const { spawn, spawnSync } = require('child_process');

const REGION = 'ap-south-1';
const USER_POOL_ID = 'ap-south-1_EnA8V10rK';
const RDS_CLUSTER_ID = 'academy-prod';
const RDS_HOST = 'academy-prod.cluster-cv0uuouw4aqm.ap-south-1.rds.amazonaws.com';
const RDS_DATABASE = 'academy_production';
const RDS_ROLE = 'academy_admin';
const FOUNDER_ID = '34e2a14a-b31e-4871-8b60-d985c08bba3e';
const FOUNDER_EMAIL = 'anand.ganesan@quintt.co.in';
const FOUNDER_TENANT = '33333333-3333-4333-8333-333333333333';
const EXPECTED_MANIFEST_SHA256 = 'eaef9c9d0fa2f2c70848329210fdea22eb4bf0beee89048dccc5bbc3f5975782';
const SSH_KEY = path.join(os.homedir(), '.ssh', 'academy-aws.pem');
const SSH_TARGET = 'ec2-user@15.252.127.16';
const MANIFEST = process.env.MANIFEST ||
  '/Users/ag/quintt-cutover-cognito/seed-only-20261115T183952Z/identity-links-43.json';

function assertion(condition, message) {
  if (!condition) throw new Error(message);
}

function safeFail(stage) {
  const error = new Error(stage);
  error.safeStage = stage;
  return error;
}

function runAwsJson(args) {
  const result = spawnSync('aws', args, {
    encoding: 'utf8',
    stdio: ['ignore', 'pipe', 'pipe'],
    maxBuffer: 20 * 1024 * 1024,
  });
  if (result.error || result.status !== 0) {
    throw safeFail(`AWS_READ_FAILED:${args[0]} ${args[1] || ''}`.trim());
  }
  try {
    return JSON.parse(result.stdout);
  } catch {
    throw safeFail(`AWS_JSON_PARSE_FAILED:${args[0]} ${args[1] || ''}`.trim());
  }
}

function sha256File(file) {
  return crypto.createHash('sha256').update(fs.readFileSync(file)).digest('hex');
}

function attr(user, name) {
  // ListUsers returns Attributes; AdminGetUser returns UserAttributes.
  // The founder contract uses AdminGetUser, while the pool census uses ListUsers.
  const attributes = [
    ...(Array.isArray(user.Attributes) ? user.Attributes : []),
    ...(Array.isArray(user.UserAttributes) ? user.UserAttributes : []),
  ];
  const pair = attributes.find((entry) => entry.Name === name);
  return pair && typeof pair.Value === 'string' ? pair.Value : null;
}

function validateManifest(document) {
  assertion(document && typeof document === 'object' && !Array.isArray(document), 'MANIFEST_ROOT_NOT_OBJECT');
  assertion(document.issuer === 'cognito', 'MANIFEST_ISSUER_NOT_COGNITO');
  assertion(document.user_pool_id === USER_POOL_ID, 'MANIFEST_WRONG_USER_POOL');
  assertion(typeof document.schema_version === 'string' && document.schema_version.length > 0, 'MANIFEST_SCHEMA_VERSION_MISSING');
  assertion(typeof document.source_roster_identity_sha256 === 'string' && /^[a-f0-9]{64}$/.test(document.source_roster_identity_sha256), 'MANIFEST_SOURCE_ROSTER_HASH_INVALID');
  assertion(document.mapping_count === 43 && Array.isArray(document.mappings) && document.mappings.length === 43, 'MANIFEST_NOT_43_MAPPINGS');

  const userIds = new Set();
  const subjects = new Set();
  let sourceConfirmed = 0;
  for (const mapping of document.mappings) {
    assertion(mapping && typeof mapping === 'object', 'MANIFEST_MAPPING_NOT_OBJECT');
    assertion(mapping.issuer === 'cognito', 'MANIFEST_MAPPING_ISSUER_NOT_COGNITO');
    assertion(typeof mapping.user_id === 'string' && /^[0-9a-f]{8}-(?:[0-9a-f]{4}-){3}[0-9a-f]{12}$/i.test(mapping.user_id), 'MANIFEST_USER_ID_INVALID');
    assertion(typeof mapping.subject === 'string' && /^[0-9a-f]{8}-(?:[0-9a-f]{4}-){3}[0-9a-f]{12}$/i.test(mapping.subject), 'MANIFEST_COGNITO_SUB_INVALID');
    assertion(typeof mapping.role === 'string' && mapping.role.length > 0, 'MANIFEST_ROLE_INVALID');
    assertion(typeof mapping.tenant_id === 'string' && /^[0-9a-f]{8}-(?:[0-9a-f]{4}-){3}[0-9a-f]{12}$/i.test(mapping.tenant_id), 'MANIFEST_TENANT_ID_INVALID');
    assertion(typeof mapping.source_confirmed === 'boolean', 'MANIFEST_SOURCE_CONFIRMED_INVALID');
    assertion(!userIds.has(mapping.user_id), 'MANIFEST_DUPLICATE_USER_ID');
    assertion(!subjects.has(mapping.subject), 'MANIFEST_DUPLICATE_COGNITO_SUB');
    userIds.add(mapping.user_id);
    subjects.add(mapping.subject);
    if (mapping.source_confirmed) sourceConfirmed += 1;
  }
  assertion(sourceConfirmed === 34, 'MANIFEST_SOURCE_CONFIRMED_COUNT_NOT_34');
  const founder = document.mappings.filter((mapping) => mapping.user_id === FOUNDER_ID);
  assertion(founder.length === 1, 'MANIFEST_FOUNDER_MAPPING_NOT_EXACTLY_ONE');
  assertion(founder[0].role === 'admin' && founder[0].tenant_id === FOUNDER_TENANT && founder[0].source_confirmed, 'MANIFEST_FOUNDER_CONTRACT_FAILED');
  return { mappings: document.mappings, founder, sourceConfirmed };
}

function listAllCognitoUsers() {
  const users = [];
  let token;
  do {
    const args = [
      'cognito-idp', 'list-users',
      '--region', REGION,
      '--user-pool-id', USER_POOL_ID,
      '--attributes-to-get', 'sub',
      '--no-paginate',
      '--output', 'json',
    ];
    if (token) args.push('--pagination-token', token);
    const page = runAwsJson(args);
    assertion(Array.isArray(page.Users), 'COGNITO_LIST_USERS_MALFORMED');
    users.push(...page.Users);
    token = page.PaginationToken;
  } while (token);
  return users;
}

const REMOTE_RUNNER = String.raw`
'use strict';
const crypto = require('crypto');
const https = require('https');
const { Client } = require('pg');

const RDS_HOST = 'academy-prod.cluster-cv0uuouw4aqm.ap-south-1.rds.amazonaws.com';
const RDS_DATABASE = 'academy_production';
const RDS_ROLE = 'academy_admin';
const CA_URL = 'https://truststore.pki.rds.amazonaws.com/ap-south-1/ap-south-1-bundle.pem';
const CA_SHA256 = 'ca4a9dc14e06c3f84274eff3ffed0e5d4d3463141593e1159eb4a0904df6cd74';
const FOUNDER_ID = '34e2a14a-b31e-4871-8b60-d985c08bba3e';
const FOUNDER_TENANT = '33333333-3333-4333-8333-333333333333';
const EXCLUDED_ARTIFACT_IDS = new Set([
  '00000000-0000-0000-0000-000000000001',
  '00000000-0000-0000-0000-000000000098',
  '00000000-0000-4000-8000-00000000e2e0',
  'aaaaaaaa-aaaa-4aaa-8aaa-aaaaaaaaaaa1',
  'bbbbbbbb-bbbb-4bbb-8bbb-bbbbbbbbbbb1',
  'cccccccc-cccc-4ccc-8ccc-ccccccccccc1',
  'dddddddd-dddd-4ddd-8ddd-ddddddddddd1',
]);

function assertion(condition, message) {
  if (!condition) throw new Error(message);
}
function readStdin() {
  return new Promise((resolve, reject) => {
    const chunks = [];
    process.stdin.on('data', (chunk) => chunks.push(chunk));
    process.stdin.on('end', () => resolve(Buffer.concat(chunks).toString('utf8')));
    process.stdin.on('error', reject);
  });
}
function fetchCa() {
  return new Promise((resolve, reject) => {
    const request = https.get(CA_URL, (response) => {
      if (response.statusCode !== 200) {
        response.resume();
        reject(new Error('RDS_CA_DOWNLOAD_FAILED'));
        return;
      }
      const chunks = [];
      response.on('data', (chunk) => chunks.push(chunk));
      response.on('end', () => {
        const raw = Buffer.concat(chunks);
        const digest = crypto.createHash('sha256').update(raw).digest('hex');
        if (digest !== CA_SHA256) {
          reject(new Error('RDS_CA_SHA256_MISMATCH'));
          return;
        }
        resolve(raw.toString('utf8'));
      });
    });
    request.setTimeout(15000, () => request.destroy(new Error('RDS_CA_DOWNLOAD_TIMEOUT')));
    request.on('error', () => reject(new Error('RDS_CA_DOWNLOAD_FAILED')));
  });
}
function normaliseMappings(mappings) {
  assertion(Array.isArray(mappings) && mappings.length === 43, 'REMOTE_MAPPING_COUNT_NOT_43');
  const users = new Set();
  const subjects = new Set();
  let confirmed = 0;
  for (const mapping of mappings) {
    assertion(mapping && mapping.issuer === 'cognito', 'REMOTE_MAPPING_ISSUER_INVALID');
    assertion(typeof mapping.user_id === 'string' && typeof mapping.subject === 'string', 'REMOTE_MAPPING_IDENTIFIERS_INVALID');
    assertion(typeof mapping.role === 'string' && typeof mapping.tenant_id === 'string', 'REMOTE_MAPPING_CONTRACT_INVALID');
    assertion(typeof mapping.source_confirmed === 'boolean', 'REMOTE_MAPPING_SOURCE_CONFIRMED_INVALID');
    assertion(!users.has(mapping.user_id) && !subjects.has(mapping.subject), 'REMOTE_MAPPING_DUPLICATE');
    users.add(mapping.user_id);
    subjects.add(mapping.subject);
    if (mapping.source_confirmed) confirmed += 1;
  }
  assertion(confirmed === 34, 'REMOTE_SOURCE_CONFIRMED_COUNT_NOT_34');
  const founder = mappings.filter((mapping) => mapping.user_id === FOUNDER_ID);
  assertion(founder.length === 1 && founder[0].role === 'admin' && founder[0].tenant_id === FOUNDER_TENANT && founder[0].source_confirmed, 'REMOTE_FOUNDER_CONTRACT_FAILED');
  return { users, subjects };
}
function sameSet(left, right) {
  return left.size === right.size && [...left].every((value) => right.has(value));
}
function noPiiError(error) {
  const known = [
    'RDS_CA_DOWNLOAD_FAILED', 'RDS_CA_DOWNLOAD_TIMEOUT', 'RDS_CA_SHA256_MISMATCH',
    'REMOTE_MAPPING_COUNT_NOT_43', 'REMOTE_MAPPING_ISSUER_INVALID', 'REMOTE_MAPPING_IDENTIFIERS_INVALID',
    'REMOTE_MAPPING_CONTRACT_INVALID', 'REMOTE_MAPPING_SOURCE_CONFIRMED_INVALID', 'REMOTE_MAPPING_DUPLICATE',
    'REMOTE_SOURCE_CONFIRMED_COUNT_NOT_34', 'REMOTE_FOUNDER_CONTRACT_FAILED',
    'RDS_DATABASE_OR_ROLE_OR_TLS_CONTRACT_FAILED', 'RDS_BASELINE_IDENTITY_LINKS_NOT_ZERO',
    'RDS_PUBLIC_USERS_NOT_50', 'RDS_AUTH_USERS_NOT_ZERO', 'RDS_MANIFEST_USERS_NOT_FOUND',
    'RDS_ROLE_OR_TENANT_MISMATCH', 'RDS_SUBSTANTIVE_ROSTER_NOT_EXACT',
    'RDS_EXCLUDED_ARTIFACT_IN_MAPPING', 'RDS_TRANSACTION_IDENTITY_LINKS_NOT_ZERO',
    'RDS_INSERT_ROWCOUNT_NOT_43', 'RDS_POST_LINK_COUNT_CONTRACT_FAILED', 'RDS_POST_LINK_SET_CONTRACT_FAILED',
  ];
  return known.includes(error && error.message) ? error.message : 'RDS_LINK_RUNNER_FAILED';
}

(async () => {
  let client;
  let transactionOpen = false;
  let commitAttempted = false;
  let committed = false;
  try {
    const input = JSON.parse(await readStdin());
    assertion(input && typeof input === 'object', 'REMOTE_INPUT_INVALID');
    assertion(typeof input.manifest_sha256 === 'string' && /^[a-f0-9]{64}$/.test(input.manifest_sha256), 'REMOTE_MANIFEST_HASH_INVALID');
    assertion(typeof input.source_roster_identity_sha256 === 'string' && /^[a-f0-9]{64}$/.test(input.source_roster_identity_sha256), 'REMOTE_SOURCE_HASH_INVALID');
    assertion(input.db && input.db.username === RDS_ROLE && typeof input.db.password === 'string' && input.db.password.length > 0, 'REMOTE_DB_CREDENTIAL_CONTRACT_FAILED');
    const mappingSets = normaliseMappings(input.mappings);
    const ca = await fetchCa();

    client = new Client({
      host: RDS_HOST,
      port: 5432,
      database: RDS_DATABASE,
      user: input.db.username,
      password: input.db.password,
      ssl: { ca, rejectUnauthorized: true, servername: RDS_HOST },
    });
    await client.connect();

    const connection = (await client.query(
      'SELECT current_database() AS database, current_user AS db_role, ' +
      '(SELECT ssl FROM pg_stat_ssl WHERE pid = pg_backend_pid()) AS tls'
    )).rows[0];
    assertion(connection.database === RDS_DATABASE && connection.db_role === RDS_ROLE && connection.tls === true, 'RDS_DATABASE_OR_ROLE_OR_TLS_CONTRACT_FAILED');

    const baseline = (await client.query(
      'SELECT ' +
      '(SELECT count(*)::int FROM public.identity_links) AS links, ' +
      '(SELECT count(*)::int FROM public.users) AS users, ' +
      '(SELECT count(*)::int FROM auth.users) AS auth_users'
    )).rows[0];
    assertion(baseline.links === 0, 'RDS_BASELINE_IDENTITY_LINKS_NOT_ZERO');
    assertion(baseline.users === 50, 'RDS_PUBLIC_USERS_NOT_50');
    assertion(baseline.auth_users === 0, 'RDS_AUTH_USERS_NOT_ZERO');

    const mappedUsers = (await client.query(
      'SELECT id::text AS id, role::text AS role, tenant_id::text AS tenant_id FROM public.users WHERE id = ANY($1::uuid[])',
      [input.mappings.map((mapping) => mapping.user_id)]
    )).rows;
    assertion(mappedUsers.length === 43, 'RDS_MANIFEST_USERS_NOT_FOUND');
    const mappedById = new Map(mappedUsers.map((row) => [row.id, row]));
    for (const mapping of input.mappings) {
      const row = mappedById.get(mapping.user_id);
      assertion(row && row.role === mapping.role && row.tenant_id === mapping.tenant_id, 'RDS_ROLE_OR_TENANT_MISMATCH');
      assertion(!EXCLUDED_ARTIFACT_IDS.has(mapping.user_id), 'RDS_EXCLUDED_ARTIFACT_IN_MAPPING');
    }
    const allUsers = (await client.query('SELECT id::text AS id FROM public.users')).rows.map((row) => row.id);
    const unlinkedRoster = new Set(allUsers.filter((id) => !mappingSets.users.has(id)));
    assertion(unlinkedRoster.size === 7 && sameSet(unlinkedRoster, EXCLUDED_ARTIFACT_IDS), 'RDS_SUBSTANTIVE_ROSTER_NOT_EXACT');

    await client.query('BEGIN ISOLATION LEVEL SERIALIZABLE');
    transactionOpen = true;
    await client.query("SET LOCAL lock_timeout = '5s'");
    await client.query("SET LOCAL statement_timeout = '30s'");
    await client.query("SET LOCAL idle_in_transaction_session_timeout = '30s'");
    await client.query("SELECT pg_advisory_xact_lock(hashtextextended('academy-cognito-identity-links-43-v1', 0))");
    await client.query('LOCK TABLE public.identity_links IN SHARE ROW EXCLUSIVE MODE');
    const lockedCount = (await client.query('SELECT count(*)::int AS links FROM public.identity_links')).rows[0].links;
    assertion(lockedCount === 0, 'RDS_TRANSACTION_IDENTITY_LINKS_NOT_ZERO');

    const insert = await client.query(
      'WITH input_rows AS (' +
      ' SELECT issuer, subject, user_id::uuid FROM jsonb_to_recordset($1::jsonb) ' +
      ' AS x(issuer text, subject text, user_id text)' +
      ') INSERT INTO public.identity_links (issuer, subject, user_id) ' +
      'SELECT issuer, subject, user_id FROM input_rows',
      [JSON.stringify(input.mappings.map(({ issuer, subject, user_id }) => ({ issuer, subject, user_id })))]
    );
    assertion(insert.rowCount === 43, 'RDS_INSERT_ROWCOUNT_NOT_43');

    const counts = (await client.query(
      "SELECT count(*)::int AS total, count(*) FILTER (WHERE issuer = 'cognito')::int AS cognito, " +
      'count(DISTINCT subject)::int AS subjects, count(DISTINCT user_id)::int AS users FROM public.identity_links'
    )).rows[0];
    assertion(counts.total === 43 && counts.cognito === 43 && counts.subjects === 43 && counts.users === 43, 'RDS_POST_LINK_COUNT_CONTRACT_FAILED');
    const actual = (await client.query('SELECT issuer, subject, user_id::text AS user_id FROM public.identity_links ORDER BY issuer, subject, user_id')).rows;
    const actualSet = new Set(actual.map((row) => row.issuer + '\u0000' + row.subject + '\u0000' + row.user_id));
    const expectedSet = new Set(input.mappings.map((row) => row.issuer + '\u0000' + row.subject + '\u0000' + row.user_id));
    assertion(sameSet(actualSet, expectedSet), 'RDS_POST_LINK_SET_CONTRACT_FAILED');

    commitAttempted = true;
    await client.query('COMMIT');
    transactionOpen = false;
    committed = true;

    const after = (await client.query(
      "SELECT count(*)::int AS total, count(*) FILTER (WHERE issuer = 'cognito')::int AS cognito, " +
      'count(DISTINCT subject)::int AS subjects, count(DISTINCT user_id)::int AS users FROM public.identity_links'
    )).rows[0];
    assertion(after.total === 43 && after.cognito === 43 && after.subjects === 43 && after.users === 43, 'RDS_POST_LINK_COUNT_CONTRACT_FAILED');

    console.log(JSON.stringify({
      manifest_sha256: input.manifest_sha256,
      source_roster_identity_sha256: input.source_roster_identity_sha256,
      user_pool_id: 'ap-south-1_EnA8V10rK',
      cognito: input.cognito,
      rds: {
        endpoint: RDS_HOST,
        ca_sha256: CA_SHA256,
        database: connection.database,
        role: connection.db_role,
        tls: connection.tls,
        public_users: baseline.users,
        initial_identity_links: baseline.links,
        inserted_identity_links: insert.rowCount,
        final_identity_links: after.total,
        final_cognito_links: after.cognito,
        final_distinct_subjects: after.subjects,
        final_distinct_users: after.users,
        retained_unlinked_artifacts: unlinkedRoster.size,
      },
      messages_sent: 0,
      verdict: 'COGNITO_IDENTITY_LINKS_COMMITTED'
    }, null, 2));
  } catch (error) {
    if (transactionOpen && !commitAttempted && client) {
      try { await client.query('ROLLBACK'); } catch (_) { /* connection is closing; no retry */ }
    }
    const verdict = commitAttempted && !committed
      ? 'COGNITO_IDENTITY_LINKS_COMMIT_OUTCOME_UNKNOWN_DO_NOT_RERUN'
      : committed
        ? 'COGNITO_IDENTITY_LINKS_COMMITTED_POSTVERIFY_INCOMPLETE_DO_NOT_RERUN'
        : 'COGNITO_IDENTITY_LINKS_NOT_COMMITTED';
    console.error(JSON.stringify({ verdict, failure: noPiiError(error) }));
    process.exitCode = 1;
  } finally {
    if (client) {
      try { await client.end(); } catch (_) { /* no-op */ }
    }
  }
})();
`;

async function main() {
  assertion(fs.existsSync(MANIFEST), 'MANIFEST_NOT_FOUND');
  const manifestSha = sha256File(MANIFEST);
  assertion(manifestSha === EXPECTED_MANIFEST_SHA256, 'MANIFEST_SHA256_MISMATCH');
  const document = JSON.parse(fs.readFileSync(MANIFEST, 'utf8'));
  const manifest = validateManifest(document);

  const users = listAllCognitoUsers();
  assertion(users.length === 43, 'COGNITO_PRINCIPAL_COUNT_NOT_43');
  assertion(users.every((user) => user.Enabled === true), 'COGNITO_DISABLED_PRINCIPAL_PRESENT');
  const statusCounts = users.reduce((counts, user) => {
    counts[user.UserStatus] = (counts[user.UserStatus] || 0) + 1;
    return counts;
  }, {});
  assertion(statusCounts.CONFIRMED === 1 && statusCounts.FORCE_CHANGE_PASSWORD === 42 && Object.keys(statusCounts).length === 2, 'COGNITO_STATUS_SHAPE_INVALID');
  const liveSubjects = new Set(users.map((user) => attr(user, 'sub')));
  assertion(liveSubjects.size === 43 && !liveSubjects.has(null), 'COGNITO_SUBJECT_SHAPE_INVALID');
  const manifestSubjects = new Set(manifest.mappings.map((mapping) => mapping.subject));
  assertion(liveSubjects.size === manifestSubjects.size && [...liveSubjects].every((subject) => manifestSubjects.has(subject)), 'COGNITO_MANIFEST_SUBJECT_SET_MISMATCH');

  const founder = runAwsJson([
    'cognito-idp', 'admin-get-user', '--region', REGION,
    '--user-pool-id', USER_POOL_ID, '--username', FOUNDER_EMAIL, '--output', 'json',
  ]);
  const founderSubject = attr(founder, 'sub');
  assertion(founder.Enabled === true && founder.UserStatus === 'CONFIRMED' && attr(founder, 'email_verified') === 'true', 'FOUNDER_COGNITO_CONTRACT_FAILED');
  assertion(manifest.founder[0].subject === founderSubject, 'FOUNDER_MANIFEST_SUBJECT_MISMATCH');

  const clusterResult = runAwsJson([
    'rds', 'describe-db-clusters', '--region', REGION,
    '--db-cluster-identifier', RDS_CLUSTER_ID, '--output', 'json',
  ]);
  assertion(Array.isArray(clusterResult.DBClusters) && clusterResult.DBClusters.length === 1, 'RDS_CLUSTER_NOT_FOUND');
  const cluster = clusterResult.DBClusters[0];
  assertion(cluster.Status === 'available' && cluster.Endpoint === RDS_HOST, 'RDS_CLUSTER_ENDPOINT_OR_STATUS_INVALID');
  let db;
  if (typeof process.env.ACADEMY_RDS_PASSWORD === 'string' && process.env.ACADEMY_RDS_PASSWORD.length > 0) {
    db = { username: RDS_ROLE, password: process.env.ACADEMY_RDS_PASSWORD };
  } else if (typeof process.env.ACADEMY_RDS_PASSWORD_FILE === 'string' && process.env.ACADEMY_RDS_PASSWORD_FILE.length > 0) {
    assertion(fs.existsSync(process.env.ACADEMY_RDS_PASSWORD_FILE), 'ACADEMY_RDS_PASSWORD_FILE_NOT_FOUND');
    const password = fs.readFileSync(process.env.ACADEMY_RDS_PASSWORD_FILE, 'utf8').trim();
    assertion(password.length > 0, 'ACADEMY_RDS_PASSWORD_FILE_EMPTY');
    db = { username: RDS_ROLE, password };
  } else {
    const secretArn = process.env.ACADEMY_RDS_SECRET_ARN || (cluster.MasterUserSecret && cluster.MasterUserSecret.SecretArn);
    assertion(typeof secretArn === 'string' && secretArn.length > 0, 'ACADEMY_RDS_CREDENTIAL_SOURCE_UNAVAILABLE');
    const secretResult = runAwsJson([
      'secretsmanager', 'get-secret-value', '--region', REGION,
      '--secret-id', secretArn, '--output', 'json',
    ]);
    try {
      db = JSON.parse(secretResult.SecretString);
    } catch {
      throw safeFail('RDS_SECRET_JSON_INVALID');
    }
  }
  assertion(db && db.username === RDS_ROLE && typeof db.password === 'string' && db.password.length > 0, 'RDS_CREDENTIAL_NOT_ACADEMY_ADMIN');

  const envelope = {
    manifest_sha256: manifestSha,
    source_roster_identity_sha256: document.source_roster_identity_sha256,
    mappings: manifest.mappings,
    db: { username: db.username, password: db.password },
    cognito: {
      principal_count: users.length,
      status_counts: { CONFIRMED: statusCounts.CONFIRMED, FORCE_CHANGE_PASSWORD: statusCounts.FORCE_CHANGE_PASSWORD },
      retained_founder: true,
      source_confirmed_count: manifest.sourceConfirmed,
      source_unconfirmed_count: 43 - manifest.sourceConfirmed,
    },
  };

  const remoteB64 = Buffer.from(REMOTE_RUNNER, 'utf8').toString('base64');
  const remoteCommand = `docker exec -i docker-api-1 node -e "$(printf %s '${remoteB64}' | base64 -d)"`;
  const ssh = spawn('ssh', [
    '-i', SSH_KEY,
    '-o', 'BatchMode=yes',
    '-o', 'ConnectTimeout=15',
    SSH_TARGET,
    remoteCommand,
  ], { stdio: ['pipe', 'pipe', 'pipe'] });

  const output = [];
  ssh.stdout.on('data', (chunk) => {
    output.push(chunk);
    process.stdout.write(chunk);
  });
  ssh.stderr.on('data', (chunk) => process.stderr.write(chunk));
  ssh.stdin.end(JSON.stringify(envelope));

  const exitCode = await new Promise((resolve, reject) => {
    ssh.on('error', reject);
    ssh.on('close', resolve);
  });
  const evidencePath = path.join(path.dirname(MANIFEST), 'identity-links-43-result.json');
  if (exitCode === 0) {
    fs.writeFileSync(evidencePath, Buffer.concat(output));
    process.stdout.write(`EVIDENCE_FILE=${evidencePath}\n`);
  } else {
    process.exitCode = exitCode || 1;
  }
}

main().catch((error) => {
  const failure = error && error.safeStage ? error.safeStage : (error && error.message ? error.message : 'LOCAL_LINK_RUNNER_FAILED');
  console.error(JSON.stringify({ verdict: 'COGNITO_IDENTITY_LINKS_NOT_COMMITTED', failure }));
  process.exitCode = 1;
});
