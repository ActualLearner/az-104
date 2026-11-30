import json, re, html, os

BASE = '/home/actual/projects/az-104'


def strip_md(s):
    s = re.sub(r'\*\*([^*]+)\*\*', r'\1', s)
    s = re.sub(r'`([^`]+)`', r'\1', s)
    s = s.strip().strip('"“”* ')
    return s


def md_to_inline_html(s):
    s = html.escape(s.strip().strip('"“”* '))
    s = re.sub(r'\*\*([^*]+)\*\*', r'<strong>\1</strong>', s)
    s = re.sub(r'`([^`]+)`', r'<code>\1</code>', s)
    return s


def classify_domain_from_title(title):
    t = title.lower()
    if 'domain 1' in t or 'identity' in t or 'governance' in t or 'entra' in t or 'policy' in t or 'rbac' in t:
        return 'Domain 1: Identities & Governance', 1
    if 'domain 2' in t or 'storage' in t or 'azcopy' in t or 'blob' in t or 'file' in t:
        return 'Domain 2: Storage', 2
    if 'domain 3' in t or 'compute' in t or 'vmss' in t or 'container' in t or 'app service' in t:
        return 'Domain 3: Compute', 3
    if 'domain 4' in t or 'network' in t or 'vpn' in t or 'nsg' in t or 'bastion' in t or 'firewall' in t or 'balancer' in t:
        return 'Domain 4: Virtual Networking', 4
    if 'domain 5' in t or 'monitor' in t or 'backup' in t or 'alert' in t or 'recovery' in t:
        return 'Domain 5: Monitor & Maintain', 5
    return 'Domain 1: Identities & Governance', 1


def load_error_journal():
    with open(f'{BASE}/error_journal.md', 'r', encoding='utf-8') as f:
        text = f.read()

    # Determine source section per chunk (Pre-Alan/TD, Alan PT01, Alan PT02, SK PT01, etc.)
    sections = re.split(r'\n(?=## )', text)
    items = []
    idx = 0
    for sec in sections:
        sec_lines = sec.splitlines()
        sec_header = 'Baseline / Tutorials Dojo / Early Logs'
        if sec_lines and sec_lines[0].startswith('## '):
            sec_header = sec_lines[0].lstrip('# ').strip()
        chunks = re.split(r'\n(?=### )', sec)
        for c in chunks:
            c = c.strip()
            if not c.startswith('### '):
                continue
            idx += 1
            raw_title = c.splitlines()[0].lstrip('# ').strip()
            # Refine source tag
            src = 'TD / Baseline'
            if 'AR PT01' in raw_title or 'Alan Rodrigues Practice Test 01' in sec_header:
                src = 'Alan PT01'
            elif 'AR PT02' in raw_title or 'Alan Rodrigues Practice Test 02' in sec_header:
                src = 'Alan PT02'
            elif 'SK PT01' in raw_title or 'Shireen' in raw_title or 'ApexCore' in c:
                src = 'Shireen PT01'
            elif 'TD ' in raw_title:
                src = 'TD Sampler'

            heur = ''
            m_h = re.search(r'(?:Exam Heuristic|Golden Rule):\*\*\s*\n*(.+?)(?=\n\* \*\*|\n---|\Z)', c, re.S)
            if m_h:
                heur = re.sub(r'\s+', ' ', m_h.group(1)).strip()

            trap = ''
            m_t = re.search(r'Flawed Mental Model:\*\*\s*\n*(.+?)(?=\n\* \*\*(?:\d+\.\s*)?The Core|\n\* \*\*4\.|\Z)', c, re.S)
            if m_t:
                trap = re.sub(r'\s+', ' ', m_t.group(1)).strip()

            core = ''
            m_c = re.search(r'Core Azure Mechanic[^:]*:\*\*\s*\n*(.+?)(?=\n\* \*\*(?:\d+\.\s*)?(?:Distractor|Exam Heuristic)|\n---|\Z)', c, re.S)
            if m_c:
                core = re.sub(r'\s+', ' ', m_c.group(1)).strip()

            dname, dcode = classify_domain_from_title(raw_title)
            items.append({
                'uid': f'ej-{idx:02d}',
                'source': src,
                'domain': dname,
                'domainCode': dcode,
                'title': re.sub(r'^\[Domain[^\]]+\]\s*', '', raw_title),
                'trap': trap,
                'rule': heur,
                'core': core,
            })
    return items


def load_js_error_bank(filename, var_name, default_src_prefix):
    with open(f'{BASE}/{filename}', 'r', encoding='utf-8') as f:
        content = f.read()
    start = content.index('[')
    end = content.rindex(']') + 1
    data = json.loads(content[start:end])
    out = []
    for q in data:
        ex_num = q.get('originalExam', q.get('examNumber'))
        src = f'Shireen PT0{ex_num}' if ex_num in (3, 4, 5, 6) else default_src_prefix
        corr = q['correctAnswer']
        corr_set = set(corr) if isinstance(corr, list) else {corr}
        corr_texts = ' + '.join([o['text'] for o in q['options'] if o['id'] in corr_set])
        out.append({
            'uid': q['id'],
            'source': f"{src} (Q{q.get('originalQid', '')})",
            'domain': q['domain'],
            'domainCode': q['domainCode'],
            'title': re.sub(r'^\[Exam #\d+\s*-\s*Q\d+\]\s*', '', q['topic']),
            'trap': q['explanation']['flawedMentalModel'],
            'rule': f"{q['explanation']['heuristic']} [Ans: {corr_texts}]",
            'core': '',
        })
    return out


CHAT_DEEP_DIVES = [
    {
        'domain': '1',
        'title': '1. [D1 Governance & ARM] Subscriptions, ARM Templates, Policy 6 Effects, Locks & Tag Scopes',
        'bullets': [
            '<strong>Platform Guardrail (<code>sys.regionrestriction</code>):</strong> Student/Trial subscriptions enforce Microsoft-injected <code>RequestDisallowedByAzure</code> region whitelists above subscription scope — even <code>Owner</code> cannot remove it; switch region instead.',
            '<strong>ARM vs. Entra ID &amp; Portal Blade Traps:</strong> Subscriptions, MGs &amp; RGs live in <strong>ARM</strong> (never Entra ID). Checking when ARM templates deployed resources (TD Q6) &rArr; RG <strong><code>Deployments</code></strong> blade (NOT <code>Properties</code>!). <strong>Portal Wizard Illusion:</strong> Portal looks simultaneous, but ARM runs strict dependencies (e.g., <code>VNet/Subnet</code> + <code>Standard PIP</code> before <code>Bastion/VM</code>).',
            '<strong>ARM Templates &amp; Scopes:</strong> Sections: <code>parameters</code>, <code>variables</code>, <code>resources</code>, <code>outputs</code>; functions: <code>dependsOn</code>, <code>copy</code> + <code>copyIndex()</code>, <code>resourceId()</code>; pass secrets via <strong>Key Vault reference</strong> in <code>parameters.json</code>; <code>Incremental</code> (adds/updates) vs. <code>Complete</code> (deletes unlisted RG items!); <code>what-if</code> dry-run. Deploy RGs via <strong>Subscription scope</strong> (<code>az deployment sub create</code>; also <code>group</code>, <code>mg</code>, <code>tenant</code>). <strong>Azure Blueprints</strong> = retired (EOL Jan 31, 2027) &mdash; <strong>NOT on AZ-104</strong>.',
            '<strong>All 6 Azure Policy Effects &amp; Scopes:</strong> <code>Deny</code> (blocks), <code>Audit</code> (flags non-compliant), <code>Disabled</code> (off), <code>Append</code> (adds fields pre-creation), <strong><code>Modify</code></strong> (adds/fixes tags or properties during/after), <strong><code>DeployIfNotExists</code> (<code>DINE</code>)</strong> (deploys missing child resource e.g. AMA extension). <strong>Critical Trap:</strong> Only <strong><code>Modify</code> &amp; <code>DINE</code></strong> require a <strong>Managed Identity + RBAC role + Remediation Task</strong> (for existing resources). <strong>Exclusions (<code>notScopes</code>)</strong> can exclude MGs/Subs/RGs/Resources &mdash; <strong>NEVER Tenant Root Group</strong>.',
            '<strong>Resource Locks &amp; Tag Scopes (Strict Hierarchy):</strong> Locks override RBAC (even <code>Owner</code> must delete the lock first); managed only by <strong><code>Owner</code></strong> or <strong><code>User Access Administrator</code></strong> (NOT <code>Contributor</code>); inherit top-down (most restrictive wins). <code>CanNotDelete</code> allows modify &amp; <strong>move</strong>; <code>ReadOnly</code> blocks modify, delete &amp; <strong>moving into/out of RG</strong>. <strong>Scope Rule:</strong> Policy &amp; RBAC apply at <strong>Management Groups</strong>; <strong>Locks &amp; Tags</strong> ONLY apply at <strong>Subscription, RG, or Resource</strong> (NO MG Locks, NO Entra ID locks on groups, NO MG Tags, and Tags do <strong>NOT</strong> inherit automatically without Policy; <code>Tag Contributor</code> fails in RG/Resource Portal UI, works in CLI/PS/API).'
        ]
    },
    {
        'domain': '1',
        'title': '2. [D1 Entra ID] App Reg vs Service Principal, 4 Group Types, Auth Roles, Custom Attrs & Hybrid Sync',
        'bullets': [
            '<strong>Apps, SPs, OAuth &amp; B2B/B2C:</strong> <strong>App Registration</strong> = 1:1 global codebase; <strong>Service Principal</strong> = tenant instance (<strong>1:1</strong> Single-Tenant vs. <strong>1:Many</strong> Multi-Tenant across customer tenants; First-party Microsoft Apps = pre-consented SPs targetable by Conditional Access). <strong>Delegated Permissions</strong> = acts on behalf of signed-in user (<code>appid + upn</code>; Single vs Multi-Tenant gates who can log in) vs. <strong>Application Permissions</strong> = daemon acts as itself. <strong>B2B</strong> invites partners as <strong><code>Guest</code></strong> users inside your corporate tenant; <strong>B2C / External</strong> separates millions of consumers into a dedicated tenant (Google/Facebook IdPs do <strong>NOT</strong> create Service Principals).',
            '<strong>4 Group Types Matrix (<code>securityEnabled</code> Gate):</strong> <strong>Security Group</strong> (Licensing YES, Azure RBAC YES [inherits through nesting!], SSPR YES, Entra Roles YES if <code>isAssignableToRole=true</code>; supports nesting — Note: Licensing does <em>NOT</em> inherit cleanly through nested groups). <strong>Microsoft 365 Group</strong> (Mailbox/SharePoint/Teams/Planner; Licensing YES if securityEnabled, Azure RBAC YES, SSPR YES, Entra Roles YES if set at creation; <strong>no nesting</strong>). <strong>Mail-Enabled Security Group</strong> (Licensing <strong>YES</strong>, Azure RBAC <strong>YES</strong>, <strong>SSPR NO ❌</strong>, Entra Roles NO). <strong>Distribution Group</strong> (email ONLY &mdash; NO Licensing/RBAC/SSPR).',
            '<strong>Role-Assignable Groups &amp; Naming Policy:</strong> <code>isAssignableToRole = true</code> is <strong>OFF (<code>No</code>) by default</strong>, immutable (<strong>set AT CREATION ONLY</strong>), blocks nesting, cannot be dynamic, and cannot be ARM-locked. <strong>Group Naming Policy (3 steps):</strong> <em>Entra Groups &rarr; Naming policy &rarr; Prefix-Suffix &rarr; Attribute (<code>Office</code>/<code>Department</code>) + Blocked words CSV</em>.',
            '<strong>Custom Security Attributes:</strong> Protected tenant schema (Attribute Sets &rarr; Definitions &rarr; Assignments). <strong>Even <code>Global Administrator</code> CANNOT read/define/assign them by default!</strong> Must hold <code>Attribute Definition Administrator</code> / <code>Attribute Assignment Administrator</code> / <code>Attribute Assignment Reader</code>. Supported targets = <strong>Users, Service Principals (Enterprise Apps), Managed Identities &amp; Devices</strong> &mdash; <strong>STRICTLY NOT Groups ❌</strong>!',
            '<strong>Entra Auth Admin Roles &amp; Devices:</strong> <strong>Auth Policy Admin</strong> = tenant-wide SSPR policy &amp; auth methods; <strong>Auth Admin</strong> = resets passwords/MFA for <strong>non-admin users only</strong>; <strong>Privileged Auth Admin</strong> = resets <strong>admins</strong>; <strong>Security Admin</strong> = Defender/Sentinel/ID Protection (no password resets). <strong>Devices:</strong> <strong>Entra Registered</strong> (BYOD), <strong>Entra Joined</strong> (cloud corp), <strong>Entra Hybrid Joined</strong> (on-prem AD + synced cloud object).',
            '<strong>Hybrid Identity, Sync &amp; Staging Mode:</strong> AD Hierarchy: <code>Object &lt; OU &lt; Domain &lt; Tree &lt; Forest</code> (ultimate security boundary). <strong>Entra Connect Sync</strong> (on-prem SQL; <strong>1 server = 1 Entra tenant strictly</strong>; 1 AD Forest can sync to multiple tenants via separate servers + mutually exclusive OU filtering, but <strong>ONLY ONE tenant may enable Writeback</strong> [Password/Device/Group Writeback]!) vs. <strong>Entra Cloud Sync</strong> (&lt;100MB agent, cloud rules engine, multi-agent active HA). <strong>Staging Mode</strong> = Active/Passive standby (Import+Sync run, <strong>Export disabled</strong> &mdash; used for DR, change preview, and <strong>Swing Migration</strong> OS upgrades). Sync talks outbound <strong>HTTPS TCP 443</strong> (<code>login.microsoftonline.com</code>, no VPN required; uses ER <em>Microsoft</em> Peering if configured). <strong>Auth:</strong> <strong>PHS</strong> (cloud sign-in, survives DC outage + Leaked Credential Detection) vs. <strong>PTA</strong> (agents pull outbound 443, breaks if on-prem down) vs. <strong>AD FS</strong>; <strong>Seamless SSO</strong> = <code>AZUREADSSOACC</code> Kerberos ticket.'
        ]
    },
    {
        'domain': '1',
        'title': '3. [D1/D2/D3 RBAC & ABAC] Control vs. Data Plane, Contributor Limits, App Deploy & VM Login',
        'bullets': [
            '<strong>Control Plane vs. Data Plane Isolation:</strong> <code>Reader</code> / <code>Contributor</code> / <code>Storage Account Contributor</code> / <code>Virtual Machine Contributor</code> / <code>Global Administrator</code> grant <strong>ZERO data-plane access</strong> inside Blobs, Queues, Key Vault secrets, or VM OS logins! Conversely, holding ONLY <code>Storage Blob Data Reader</code> cannot even list/find the Storage Account in the Portal without control-plane <code>Reader</code> (can still connect via direct URL/CLI).',
            '<strong>Contributor Scope Boundaries:</strong> <code>Website Contributor</code> can create/manage Web Apps &amp; Slots inside an existing App Service Plan, but <strong>cannot</strong> create/scale App Service Plans (<code>Web Plan Contributor</code>) or assign IAM roles. <code>Virtual Machine Contributor</code> can deploy VMs into an existing VNet, but <strong>cannot</strong> create VNets/Subnets (<code>Network Contributor</code>).',
            '<strong>App Service Deploy &amp; Login Isolation:</strong> Web Deploy (<code>443</code> + Entra OAuth) beats FTP (<code>21</code>) / FTPS (<code>990/21</code>); <code>basicPublishingCredentialsPolicies</code> disables legacy user/pass; <strong>Kudu SCM</strong> (<code>*.scm.azurewebsites.net</code>) = App Service deployment engine (vs. SCIM provisioning). <strong>VM Login:</strong> <code>Virtual Machine User Login</code> or <code>Virtual Machine Administrator Login</code> works cleanly <em>without</em> <code>VM Contributor</code>.',
            '<strong>Azure ABAC (Role Assignment Conditions):</strong> Supported ONLY on <strong>Blob Storage</strong> (containers/blobs/ADLS Gen2) and <strong>Queue Storage</strong> (NEVER Azure Files or Tables!). Evaluates <code>@Request</code>, <code>@Resource</code> (Blob Index Tags), and <code>@Principal</code> (Custom Security Attributes). Container permissions cascade downward to all blobs inside. <strong>Boolean <code>OR</code> Trap:</strong> <code>(Action != write) OR (Container == finance)</code> grants ALL reads everywhere because part 1 is true! Sub cap = <strong>4,000</strong> role assignments.'
        ]
    },
    {
        'domain': '2',
        'title': '4. [D2 Storage Core] Account Kinds, Blob Types, ADLS Gen2, Leases, Versioning, SAS & Replication',
        'bullets': [
            '<strong>Storage Services vs. Databases &amp; VHDs:</strong> Azure SQL &amp; Cosmos DB are standalone PaaS engines (Storage holds SQL <code>.bak</code> files/logs, not live DBs). <code>.iso</code> = installer disc; <code>.vhd</code> = installed hard disk stored as a 512-byte <strong>Page Blob</strong> (migration via <code>Add-AzVhd</code> vs. ongoing <strong>Azure Backup</strong>).',
            '<strong>3 Blob Types &amp; Account Compatibility:</strong> <strong>Block Blobs</strong> (99% files; Hot/Cool/Cold/Archive), <strong>Append Blobs</strong> (append-only logs), <strong>Page Blobs</strong> (512-byte random R/W disks). <strong>Premium Accounts (SSD):</strong> Strictly <strong>LRS or ZRS ONLY</strong> (NO GRS/GZRS, NO Hot/Cool/Archive tiers, cheaper transactions); 3 kinds: <strong><code>BlockBlobStorage</code></strong> (holds BOTH <strong>Block &amp; Append Blobs</strong>; Lifecycle = <strong>Delete ONLY</strong>), <code>PageBlobStorage</code>, <code>FileStorage</code> (Files only). <strong>GPv2 + ZRS/GZRS</strong> blocks the <strong>Archive</strong> tier; legacy <code>BlobStorage</code> supports LRS/GRS/RA-GRS + Archive; legacy <strong>GPv1</strong> has NO access tiers and NO Lifecycle.',
            '<strong>ADLS Gen2 (HNS):</strong> Enabling <strong>Hierarchical Namespace at creation ONLY</strong> turns GPv2 Blob into ADLS Gen2 (real atomic directory ops &amp; POSIX ACLs for Spark/Databricks/Synapse). <strong>Containers CANNOT be nested</strong> (top-level = Filesystem); HNS <strong>blocks Blob Versioning &amp; PITR</strong>.',
            '<strong>Leases &amp; Stored Access Policies:</strong> Container Lease triggers exclusive lock (<strong><code>HTTP 412 LeaseIdMissing</code></strong>) blocking Portal <code>Set Container ACL</code> / Access Policies until <strong>Break lease</strong>. <strong>Stored Access Policies</strong> attach ONLY to <strong>Container, File Share, Queue, or Table</strong> (NEVER individual blobs or root account!) with max <strong>5 per resource</strong> (6th throws <code>HTTP 400</code>).',
            '<strong>Redundancy Copies, Failover &amp; Feature Matrix:</strong> <code>LRS</code> = 3 copies (1 DC, 11 9s); <code>ZRS</code> = 3 copies (3 AZs, 12 9s); <code>GRS/RA-GRS</code> = 6 copies (16 9s); <code>GZRS/RA-GZRS</code> = 6 copies (16 9s). Read secondary without failover = <strong>RA-GRS / RA-GZRS</strong>; Customer-Managed Account Failover promotes secondary to full <strong>Read-Write LRS</strong> (takes over primary endpoint). <strong>Versioning:</strong> deleting hides blob and saves it as a previous version (old versions survive!). <strong>Object Replication:</strong> unidirectional Block Blobs only (dest container read-only; <strong>Versioning ON both + Change Feed ON source</strong>). <strong>Lifecycle:</strong> Block &amp; Append blobs only (NO Files/Page!); last-access rules require <strong>Last Access Time Tracking</strong> (updates once per <strong>24h</strong> on read; metadata calls ignored).',
            '<strong>SAS Types, Storage Explorer &amp; Routing:</strong> <strong>Account SAS</strong> (<code>ss=bfqt</code>, <code>srt=sco</code>, Master Key), <strong>Service SAS</strong> (1 container/share/queue/table, Master Key), <strong>User Delegation SAS</strong> (Blob/ADLS ONLY via Entra <code>Blob Delegator</code>). Disabling <code>Allow storage account key access</code> kills Account &amp; Service SAS immediately! <strong>Storage Explorer:</strong> <em>Connection String</em> supports custom endpoints/Azurite/SAS; <em>Account Name+Key</em> requires public cloud + Master Key. <strong>Routing Preference</strong> (<code>Microsoft global network</code> cold-potato vs. <code>Internet</code> hot-potato cheaper egress) affects public endpoints only (changeable post-creation alongside MMK&harr;CMK; <strong>Infrastructure encryption = creation-only</strong>).'
        ]
    },
    {
        'domain': '2',
        'title': '5. [D2 Azure Files, AzCopy & Bulk] SMB Mounts, Kerberos, Firewall Rules, AzCopy & Data Box',
        'bullets': [
            '<strong>Blob vs. Azure Files vs. Managed Disk:</strong> Managed Disk = internal SSD locked to 1 VM; Azure Files = multi-client NAS over <strong>SMB TCP 445</strong> (Windows + Linux <code>cifs-utils</code>) or <strong>NFS 4.1 TCP 2049</strong> (<strong>Premium <code>FileStorage</code> ONLY</strong> for POSIX permissions/symlinks). <strong>FSLogix AVD user profiles</strong> mandate <strong>Premium <code>FileStorage</code></strong> for concurrent login IOPS.',
            '<strong>Native SMB Mounting Auth (<code>net use</code> / <code>New-PSDrive</code> Port 445):</strong> Works ONLY with <strong>Storage Account Access Keys</strong> OR <strong>Kerberos Identity Auth</strong> (<code>On-prem AD DS</code>, <code>Entra Domain Services</code>, <code>Entra Kerberos</code>; AD Computer accounts use Default Share Permission + NTFS ACLs instead of Entra user RBAC; Cloud Entra users get IAM on <code>share1</code>). <strong>SAS tokens NEVER work with SMB mounting!</strong> If ISP blocks TCP 445, AzCopy/Storage Explorer (HTTPS 443) <em>copies</em> files (never mounts) or use <strong>P2S VPN</strong> to mount.',
            '<strong>Storage Firewall &amp; Encryption At Rest:</strong> VNet firewall rules ("Selected networks") <strong>strictly require Service Endpoints</strong> (IPv4 public allow rules do <strong>NOT</strong> match same-region Azure VMs!). Use Private Endpoints to disable public access completely. All Azure storage at rest uses <strong>AES-256 DEK</strong> wrapped by MMK or Key Vault RSA CMK; <strong>Encryption Scopes</strong> = Blob Containers &amp; Blobs ONLY.',
            '<strong>AzCopy v10 Rules (Verified Latest):</strong> Syntax <code>azcopy copy &lt;SRC&gt; &lt;DST&gt; [--recursive] [--block-blob-tier=Hot|Cool|Cold|Archive] [--preserve-smb-permissions=true]</code>; mirror+delete orphans = <code>azcopy sync --delete-destination=true</code>. <strong>Azure Files Auth Nuance:</strong> Older banks expect <strong>SAS Token</strong>; modern Azure also supports Entra ID ONLY with <strong><code>Storage File Data Privileged Contributor/Reader</code></strong> (standard <code>SMB Share Contributor</code> fails!). Blob &rarr; Azure Files requires <strong>SAS on BOTH</strong>; Cool/Archive S2S copy needs <code>--s2s-preserve-access-tier=false</code>.',
            '<strong>Offline Physical Bulk Transfer:</strong> <strong>Azure Data Box</strong> = <strong>Microsoft ships you</strong> rugged hardware (<code>Disk 35TB / Box 80TB / Heavy 800TB</code>). <strong>Azure Import/Export</strong> = <strong>customer ships their own SATA drives</strong> encrypted with BitLocker + <code>WAImportExport.exe</code>.'
        ]
    },
    {
        'domain': '3',
        'title': '6. [D3 Compute & Disks] AHB Licensing, Managed Disk ZRS, Host Write-Caching & Extensions',
        'bullets': [
            '<strong>VM Costs &amp; Azure Hybrid Benefit (AHB):</strong> Hourly bill = Compute + OS/App License + Managed Disk + Egress. Deallocating stops compute billing while OS (<code>C:\\</code>) &amp; Data (<code>E:\\</code>) Managed Disks keep all installed apps intact. <strong>AHB</strong> (Windows Software Assurance, Red Hat <code>Cloud Access</code>, SUSE <code>BYOS</code>) is strictly a <strong>commercial license/audit contract</strong> &mdash; <strong>zero Entra Connect or technical license transfer</strong>.',
            '<strong>VM Zone vs. Disk ZRS Independence:</strong> Choosing an Availability Zone on VM <em>Basics</em> does <strong>NOT</strong> make disks ZRS (defaults to LRS!); set <code>StandardSSD_ZRS</code> or <code>Premium_ZRS</code> on <em>Disks</em>. Only <strong>Standard SSD &amp; Premium SSD</strong> support ZRS (Standard HDD, Ultra, Premium v2 do <strong>NOT</strong>). Same VM can mix LRS &amp; ZRS disks; cannot convert LRS &harr; ZRS in place.',
            '<strong>VM Disk Host Caching &amp; Write-Cache Data Loss:</strong> <code>Read/Write</code> (write-back) acknowledges OS writes in volatile host SSD cache *before* lazily flushing to durable Managed Disk &rArr; host crash corrupts databases/logs! <strong>Matrix:</strong> OS Disk default = <strong>Read/Write</strong>; Read-heavy DB Data Disk = <strong>Read-only</strong>; Write-heavy DB / SQL T-Logs / AD <code>NTDS.dit</code> = <strong><code>None</code></strong>.',
            '<strong>Disk Encryption, NIC <code>ipconfig</code> &amp; Extensions:</strong> <strong>SSE-CMK</strong> uses a regional <strong>Disk Encryption Set (<code>DES</code>)</strong> (vs. inside-OS <strong>ADE</strong> BitLocker). <code>ipconfig</code> is a NIC child bundle holding 1 private IP + optional PIP + optional LB pool (enables multi-IP VMs; Azure CLI auto-creates on NIC create, requires <code>az network nic ip-config update</code> when adding PIP later). <strong>Custom Script Extension</strong> = runs <strong>once</strong> (imperative) vs. <strong>Azure DSC Extension</strong> (<code>Microsoft.Powershell.DSC</code>) = runs continuously on a 15-min loop to remediate config drift (declarative).'
        ]
    },
    {
        'domain': '3',
        'title': '7. [D3 Availability, Scaling & Apps] AvSet vs Zones vs VMSS, App Service Tiers/Backups, ACI/ACA/ACR',
        'bullets': [
            '<strong>VM Resiliency Hierarchy (Mutually Exclusive):</strong> <strong>Single VM SLA:</strong> Prem SSD/Ultra <strong>99.9%</strong>, Std SSD <strong>99.5%</strong>, Std HDD <strong>95.0%</strong>. <strong>Availability Set</strong> (1 DC, Free): max <strong><code>3</code> FDs</strong> (region-dependent 2–3), max <strong><code>20</code> UDs</strong> (default <code>5</code>), max <strong>200 VMs</strong>, <strong>99.95%</strong> SLA; join <strong>AT CREATION ONLY</strong>; <code>AllocationFailed</code> resize requires <strong>deallocating ALL VMs</strong> in the AvSet. <strong>Availability Zones</strong> (3 DCs in region, Free selection, ~$0.01/GB cross-zone): <strong>99.99%</strong> SLA; supersedes AvSets.',
            '<strong>VMSS Uniform vs. Flexible:</strong> Uniform placement group = <strong><code>5</code> FDs, <code>5</code> UDs</strong> (e.g. 10 VMs &divide; 5 UDs = max 2 down &rArr; 8 online). <strong>Flexible VMSS deprecates Update Domains</strong> (uses Live Migration + FD-by-FD updates) and requires <strong>Same Region + Same RG + Same VNet/subnet</strong> to attach existing VMs! Cross-Region DR = Paired Regions (&gt;300 mi) + ASR (~$25/mo/VM) / Front Door.',
            '<strong>App Service Plans, Stacks, Backups &amp; Autoscale:</strong> Hidden <strong>Webspace = (Original RG + Region + OS)</strong> &mdash; moving apps between plans requires Same RG + Region + OS! <strong>Runtime OS Matrix:</strong> <strong>Python &amp; PHP 8.x = Linux ONLY</strong>; <strong>.NET Framework 3.5–4.8 = Windows ONLY</strong>; .NET Core/Node/Java = Both. <strong>Tiers:</strong> <code>F1</code> = 0 custom domains; <code>D1</code> = custom domain (Win), no autoscale; <code>B1–3</code> = manual max <strong>3</strong>, VNet Int, prod backup; <strong><code>S1+</code></strong> = Autoscale max <strong>10</strong> + 5 slots + slot backups. <strong>App Service Backup</strong> targets a <strong>Blob Container via SAS token</strong> (max 10 GB; NOT Backup Vault, no Managed Identity); exclusion file = <strong><code>_backup.filter</code></strong> (NO <code>.txt</code>!) in <code>wwwroot</code> (Staging slot backups ignored; excluded folders preserved on restore!). <strong>Cooldown Math:</strong> Cooldown suppresses scale actions during window, NOT metric lookback &mdash; sustained load scales every cooldown tick.',
            '<strong>App Service VNet Direction:</strong> <strong>Regional VNet Integration</strong> = <strong>Outbound ONLY</strong> into empty delegated subnet (<code>Microsoft.Web/serverFarms</code>, min <code>/28</code>, rec <code>/26</code>; reaches host + same-region peered VNets w/ <code>WEBSITE_VNET_ROUTE_ALL</code>). <strong>Private Endpoint</strong> = <strong>Inbound ONLY</strong>. <strong>ASE (Isolated)</strong> = native VNet Inbound+Outbound across peering.',
            '<strong>ACI vs. Container Apps (ACA) vs. ACR:</strong> <strong>ACI</strong> supports Linux &amp; Windows, has <strong>NO autoscaling</strong>; <code>restartPolicy</code> = <code>Always</code> / <code>OnFailure</code> / <code>Never</code>; <code>Total CPU = sum(requests)</code> (<strong>remove <code>limit &gt; request</code></strong> to stop burst starvation!). <strong>Windows ACI</strong> = <strong>max 1 container/group &amp; NO Azure Files mounts</strong> (Azure Files SMB = Linux ACI only!). <strong>Container Apps (ACA)</strong> = <strong>Linux ONLY</strong>, KEDA horizontal autoscale (<code>0 &rarr; N</code>), <code>/23</code> Consumption (<code>/27</code> Workload Profiles). <strong>ACR (Regional):</strong> <code>Basic</code> (10 GB, webhooks), <code>Standard</code> (100 GB), <strong><code>Premium</code></strong> (500 GB + <strong>Geo-Replication + Private Link + CMK + Content Trust</strong> <code>DOCKER_CONTENT_TRUST=1</code>).'
        ]
    },
    {
        'domain': '4',
        'title': '8. [D4 Network Core & DNS] Subnets, CIDR Overlap, NSG/ASG Scopes, Dedicated Subnets & Custom DNS',
        'bullets': [
            '<strong>Subnet 5 Reserved IPs &amp; CIDR Overlap Trick:</strong> Azure reserves <strong>5 IPs</strong>/subnet (<code>.0</code> net, <code>.1</code> GW, <code>.2/.3</code> DNS, <code>.255</code> broadcast). <strong>CIDR Overlap:</strong> Different <code>/xx</code> masks still overlap (e.g., <code>10.0.0.0/16</code> swallows <code>10.0.1.0/24</code>). Lock octet trick: <code>/8</code> locks 1st octet; <code>/16</code> first 2; <code>/17</code> splits 3rd (<code>0–127</code> / <code>128–255</code>); <code>/24</code> first 3; <code>/25</code> splits 4th half; <code>/26</code> quarters.',
            '<strong>NSG Defaults, Evaluation &amp; <code>Internet</code> Tag:</strong> Subnets have <strong>NO NSG by default (<code>None</code> = wide open!)</strong>. <strong>Inbound:</strong> <code>Subnet NSG &rarr; NIC NSG &rarr; OS Firewall</code> (DROP at either stops traffic!). <strong>Outbound:</strong> <code>NIC NSG &rarr; Subnet NSG</code>. Built-in <strong><code>Internet</code> service tag</strong> excludes S2S VPN / RFC1918 private IPs.',
            '<strong>NSG vs. ASG Boundaries:</strong> <strong>NSG</strong> = <strong>Regional</strong> (spans subnets &amp; multiple same-region VNets). <strong>ASG</strong> = <strong>VNet-bound</strong> (groups VMs/VMSS NICs across multiple subnets strictly inside the <strong>SAME VNet</strong> &mdash; NEVER across peered VNets!).',
            '<strong>Exclusive Subnets (No other VMs allowed!):</strong> <code>AzureBastionSubnet</code> (<strong><code>/26+</code></strong>), <code>GatewaySubnet</code> (<strong><code>/27</code> rec</strong>, <code>/29</code> Basic legacy only &mdash; <strong>NO NSG!</strong>), <code>AzureFirewallSubnet</code> (<strong><code>/26</code></strong>), <code>AzureFirewallManagementSubnet</code> (<strong><code>/26</code></strong>), <code>RouteServerSubnet</code> (<strong><code>/27</code></strong>), Delegated (App Service <code>/28–/26</code>, ACI <code>/28</code>).',
            '<strong>DNS, Platform VIP &amp; Custom Domains:</strong> <strong><code>168.63.129.16</code></strong> = Azure resolver/LB probe/DHCP VIP. Default DNS registers auto-PTR (<code>[vmname].internal.cloudapp.net</code>, removed on deallocate) and does <strong>NOT</strong> resolve across peered VNets &rarr; use <strong>Private DNS Zones</strong> (max <strong>100</strong> auto-reg VNets/zone; 1 auto-reg zone/VNet vs. 1,000 resolution links) or Private Resolver. <strong>Domain Verification:</strong> <strong>Entra ID</strong> = <strong>TXT or MX</strong>; <strong>App Service</strong> = ALWAYS <strong><code>asuid</code> TXT first</strong> (never MX!) + <code>CNAME</code> (subdomain) or <code>A</code> (root/apex).'
        ]
    },
    {
        'domain': '4',
        'title': '9. [D4 Connectivity, Routing & Sec] Peering, Gateways, UDRs, Private Link, LB, App GW, FW & Bastion',
        'bullets': [
            '<strong>VNet Peering (Max 500/VNet, 1,000 w/ AVNM):</strong> Works across regions, subscriptions &amp; <strong>Entra tenants</strong> (mutual RBAC + non-overlapping CIDRs; overlapping CIDRs workaround = NAT/VNet GW/FW proxy). <strong>Non-transitive!</strong> Hub-and-Spoke gateway transit: Hub sets <strong><code>Allow gateway transit</code></strong>, Spokes set <strong><code>Use remote gateways</code></strong> (plus <code>Allow forwarded traffic</code> for NVAs).',
            '<strong>NAT Gateway vs. VNet Gateway vs. Route Server:</strong> <strong>NAT GW</strong> = Outbound public Internet SNAT only. <strong>VNet GW (<code>GatewaySubnet</code>)</strong> = Private hybrid: <strong>S2S VPN</strong> (IPSec + Local Network GW; <code>VpnGw1–3</code> max <strong>30 tunnels</strong>, <code>4–5</code> max <strong>100</strong>; Forced tunneling = <code>0.0.0.0/0</code> BGP/Default Site), <strong>P2S VPN</strong> (remote users reach full VNet/Private Endpoints via Cert/Entra/RADIUS; <strong>re-download client package on new peering!</strong>), <strong>ExpressRoute</strong> (50M–100Gbps SLA, unencrypted unless IPSec added; <strong>Global Reach</strong> links offices). <strong>ER+VPN Coexistence:</strong> Non-Basic SKUs, <code>/27+</code>, VPN ASN = <strong><code>65515</code></strong>. <strong>Azure Route Server (<code>RouteServerSubnet</code> <code>/27</code>):</strong> Control-plane BGP route exchange with NVAs (never touches data packets).',
            '<strong>UDRs / Route Tables:</strong> Attach to <strong>Subnets ONLY</strong> (max <strong>400 routes/table</strong>, 1,000 AVNM; 200 tables/region/sub). Evaluation: <strong>Longest Prefix Match</strong> first, then <strong><code>UDR &gt; BGP &gt; System Route</code></strong>. Keep BGP propagation ON and NO <code>0.0.0.0/0 &rarr; NVA/None</code> on <code>GatewaySubnet</code>.',
            '<strong>Service Endpoint vs. Private Endpoint vs. Private Link Service:</strong> <strong>Service Endpoint</strong> = Free, backbone path, PaaS keeps Public IP, locks firewall to subnet, <strong>NO on-prem access</strong> (<strong>0 endpoints needed for Entra ID!</strong>; 1 <code>Microsoft.Storage</code> covers all same-region storage accounts). <strong>Private Endpoint</strong> = Paid subnet NIC/IP, reachable from on-prem &amp; overlapping VNets, allows disabling Public Access + requires <code>privatelink.*</code> DNS. <strong>Private Link Service (<code>pls-*</code>)</strong> = strictly tied to a <strong>Standard Internal LB (ILB)</strong> + NAT subnet (<code>privateLinkServiceNetworkPolicies</code> disabled) + Alias.',
            '<strong>Load Balancer, App Gateway/WAF, Firewall &amp; Bastion:</strong> <strong>Basic LB</strong> (retired Sept 30 2025; open by default; single AvSet OR single VMSS ONLY). <strong>Standard LB</strong> (closed by default needing NSG + Standard/No PIP, Static IPv4/IPv6; custom NSG Deny 443 below <strong><code>65001 AllowAzureLoadBalancerInBound</code></strong> kills health probes from <code>168.63.129.16</code>!; regional NIC pools = Same VNet &amp; Region; Cross-Region Global LB wraps regional Standard LBs). <strong>App Gateway (L7 HTTP/S)</strong> = URL-path routing, multi-site, SSL termination, cookie affinity, peered VNet backends, <strong>WAF v2</strong> blocks OWASP SQLi/XSS regionally (<strong>Front Door + WAF</strong> = global). <strong>Azure Firewall (L3–7, <code>AzureFirewallSubnet</code> <code>/26</code>)</strong> = stateful <code>DNAT &rarr; Network &rarr; Application (FQDN)</code>, Static+Standard+Regional+IPv4 PIP. <strong>Bastion:</strong> <strong>Basic</strong> (2 fixed instances, browser portal <strong>peering YES in modern Azure</strong> [watch older banks expecting Standard!], NO native client/links); <strong>Standard</strong> (2–50 scaling, ~20 RDP / ~40 SSH per instance, native client, shareable links); <strong>Developer</strong> (no peering); <strong>Premium</strong> (session recording).'
        ]
    },
    {
        'domain': '5',
        'title': '10. [D5 Backup & ASR] RSV vs. Backup Vault, Min Frequencies, VM Enhanced Mandate & 4 Restore Modes',
        'bullets': [
            '<strong>Backup Center Vault Split:</strong> <strong>Recovery Services Vault (<code>RSV</code>)</strong> = Full Azure VMs (agentless <code>VMSnapshot</code>), <strong>Azure Files</strong> (snapshots + vaulted), <strong>SQL Server &amp; SAP HANA inside Azure VMs</strong>, On-prem <strong>MARS</strong> (<code>.VaultCredentials</code> expires <strong>10 days</strong>; encryption passphrase <strong>NEVER stored by Microsoft!</strong>) &amp; MABS/DPM, <strong>ASR</strong>. <strong>Backup Vault (<code>BV</code>)</strong> = <strong>Blobs</strong> (Vaulted Daily/Weekly + Operational), <strong>Individual Managed Disks</strong>, <strong>AKS</strong>, <strong>Azure PostgreSQL</strong>. <strong>No target Storage Account</strong> needed in backup policies (data lives in RSV)! Backup MUA = <strong>Resource Guard</strong>; Unmanaged disk backup + firewall = <strong>Trusted Microsoft Services</strong> bypass.',
            '<strong>Minimum Schedule Frequencies:</strong> <strong>VM Standard</strong> = <strong>24h</strong> (1x/day, 1–5d Instant Restore); <strong>VM Enhanced</strong> = <strong>4h</strong> (4/6/8/12/24h, up to 30d Instant Restore); <strong>Azure Files</strong> = <strong>1h</strong> (<code>1,2,4,6,8,12h</code>, max 200 recovery points; Q62 tested 4h); <strong>Managed Disks</strong> = <strong>1h</strong> Std/Prem v1 (<strong>12h</strong> Prem v2/Ultra); <strong>Blobs</strong> = <strong>24h</strong> Daily/Weekly; <strong>MARS</strong> = <strong>3x/day</strong> (System State 1x/day); <strong>SQL T-Logs</strong> = <strong>15 min</strong>.',
            '<strong>VM Enhanced Policy Mandate (RSV VMs ONLY!):</strong> Standard vs. Enhanced exists <strong>strictly for Azure VMs in RSV</strong> (NOT on Vaults, NOT on BV). Forced by: <strong>Ultra Disks</strong>, <strong>Premium SSD v2</strong>, <strong>Trusted Launch VMs</strong>, <strong>Confidential VMs</strong>, <strong>Sub-daily (&lt;24h) schedules</strong>, <strong>&gt;5d Instant Restore</strong>, <strong>Multi-disk crash consistency / ZRS snapshots</strong>. <strong>One-Way Lock-in:</strong> cannot edit Enhanced &rarr; Standard; must Stop backup &rarr; Delete data (bypassing 14d Soft Delete) &rarr; Re-protect.',
            '<strong>4 VM Restore Modes &amp; DR:</strong> <strong>File Recovery (<code>ILR</code>)</strong> downloads <code>.exe/.sh</code> iSCSI script (<strong>12h validity, zero downtime</strong>); <strong>Replace Existing Disks</strong> keeps exact VM ID, Private IP &amp; MAC; <strong>Create New</strong> = fastest turnkey replacement (minimizes downtime); <strong>Restore Disks</strong> outputs VHD + <strong>ARM JSON</strong> for custom NIC/VNet rebuilds. <strong>Cross-Region Restore (CRR)</strong> requires <strong>GRS vault + CRR checkbox</strong>. <strong>Why ASR if Storage has GRS?</strong> Managed Disks only support LRS/ZRS &mdash; <strong>ASR</strong> is required for cross-region VM replication/failover!'
        ]
    },
    {
        'domain': '5',
        'title': '11. [D5 Monitoring & Network Watcher] Diagnostics, AMA/DCR XPath, AMPLS, Alerts, Throttles & Watcher',
        'bullets': [
            '<strong>Diagnostic Settings (Max 5/resource, 4 Destinations):</strong> <strong>Log Analytics Workspace (LAW)</strong> (KQL/Workbooks/Log Alerts), <strong>Storage Account</strong> (1–7yr cheap cold audit <code>.json</code> archive), <strong>Event Hub</strong> (real-time Splunk/Datadog SIEM), <strong>Partner Solution</strong>. Retention: Platform Metrics <strong>93d</strong> (30d chart); Fired Alerts <strong>30d</strong>; LAW default <strong>30d</strong> (<code>AzureActivity</code> <strong>90d</strong>), interactive max <strong>730d</strong> (2 yr), archive max <strong>12 yr</strong>.',
            '<strong>Platform vs. Guest OS Metrics &amp; DCR XPath:</strong> <strong>Platform Metrics</strong> (Host CPU, Net In/Out, Disk IOPS) = <strong>zero setup, free</strong>. <strong>Guest OS Metrics (<code>Available Memory %</code>, <code>Free C:\\</code>) &amp; Windows Event/IIS Logs</strong> require <strong>AMA + DCR</strong> (MMA retired Aug 2024; on-prem requires <strong>Azure Arc</strong>). <strong>XPath queries</strong> filter Windows logs <em>pre-ingestion</em> in DCR to cut cost; <strong>KQL</strong> queries <em>post-ingestion</em> in LAW. <strong>AMPLS + DCE:</strong> groups LAW/App Insights behind a <strong>Private Endpoint + <code>privatelink.monitor.azure.com</code> DNS</strong> for zero-internet log ingestion.',
            '<strong>Alerts, Action Groups, Alert Processing &amp; Exact Throttles:</strong> <strong>Alert Condition</strong> (<code>Fired</code>/<code>Resolved</code>, system) vs. <strong>User Response</strong> (<code>New &harr; Acknowledged &harr; Closed</code> transitions ANY direction!). <strong>Activity Log</strong> = event-driven stateless control-plane (RG + Resource scopes both fire; <code>default-activitylogalerts</code> RG name does NOT restrict an Action Group!). <strong>Metric</strong> = 1-min+ (Stateful resolves after 3 clean checks; Stateless fires every tick). <strong>Log Search</strong> = KQL on LAW. <strong>Throttles (1/min = 60/hr math):</strong> <strong>Email = 100/hr</strong> (all <strong>60</strong> sent); <strong>SMS &amp; Voice = 1 per 5 min (= 12/hr max)</strong>; Push = 10/AG; max <strong>5 AGs/rule</strong>; Active rules/sub = 5,000 Metric, 5,000 Log Search (100 @ 1m), <strong>100 Activity Log</strong>, 1,000 Alert Processing Rules (suppress during maintenance or dynamically add AGs).',
            '<strong>Network Watcher Tool Disambiguation:</strong> <strong>Connection Troubleshoot</strong> = one-time test vs. <strong>Connection Monitor</strong> = 24/7 latency/loss + alerting (needs LAW + <code>AzureNetworkWatcherExtension</code>; NO packet payload capture!). <strong>IP Flow Verify</strong> = NSG Allow/Deny check; <strong>Next Hop</strong> = Effective Route check; <strong>Packet Capture</strong> = raw <code>.cap</code> payloads (Standard max <strong>18,000s = 5h</strong> / 1–4 GB; Continuous ring buffer <strong>7d</strong>); <strong>Traffic Analytics</strong> = NSG/VNet Flow Logs in <strong>Storage Account + LAW</strong> (~hourly; NO Sentinel/Workbooks needed!).'
        ]
    },
    {
        'domain': '0',
        'title': '12. [Cross-Domain Boundaries & Exam UI] Same-RG / Same-Sub Traps, Unmovable List & Case Studies',
        'bullets': [
            '<strong>4 Strict "Same Resource Group" Traps:</strong> (1) <strong>Azure Firewall &harr; Parent VNet</strong> (<code>AzureFirewallSubnet</code>), (2) <strong>Azure Bastion &harr; Parent VNet</strong> (<code>AzureBastionSubnet</code>), (3) <strong>VM &harr; Availability Set</strong> (must join at VM creation), (4) <strong>Moving a Web App between App Service Plans</strong> (<code>Original RG + Region + OS</code> webspace lock!). <em>Contrast (Same Region OK across different RGs):</em> VM/NIC/Disk/PIP, VPN Gateway &harr; VNet, App Gateway &harr; VNet/Backends, RSV &harr; VM Backup.',
            '<strong>"Same Subscription" &amp; Unmovable Resources:</strong> Everything plugging into VM hardware/network plane (<code>VM + NIC + Disk + AvSet + PIP + LB + Bastion + FW</code>) = <strong>Same Subscription</strong>. Cross-Subscription allowed: VNet Peering (+ cross-tenant), VNet-to-VNet VPN (+ cross-tenant), Private Endpoints, RSV Backup. <strong>Cannot Move Across RGs at All:</strong> <strong>Azure Firewall</strong>, <strong>Azure Bastion</strong> (also blocks moving its VNet!), <strong>ASE</strong>. <strong>Restricted Moves:</strong> <strong>VNets</strong> need peerings deleted first; <strong>App Service + Plan</strong> must move together from original creation RG; Storage/Key Vault/RSV stay in same Region.',
            '<strong>Test-Day Case Studies &amp; Exam UI Rules:</strong> Zero essay typing &mdash; code questions use <strong>embedded dropdowns</strong>. Inside a <strong>Case Study</strong> (4–6Q), you can review freely; once <strong>Submit Section</strong> is clicked, it locks <strong>permanently</strong>! <strong>Method:</strong> Read Question on the right FIRST, then scan <em>Requirements / Existing Environment</em> tabs on left; never keyword-speedrun past the last-line constraint or assume subnets have default NSGs!'
        ]
    }
]


def build_all():
    ej_items = load_error_journal()
    e34_items = load_js_error_bank('exam_questions_errors_3_and_4.js', 'AZ104_EXAM_ERRORS_3_4', 'Shireen PT03/04')
    e5_items = load_js_error_bank('exam_questions_errors_5.js', 'AZ104_EXAM_ERRORS_5', 'Shireen PT05')
    e6_items = load_js_error_bank('exam_questions_errors_6.js', 'AZ104_EXAM_ERRORS_6', 'Shireen PT06')

    all_errors = ej_items + e34_items + e5_items + e6_items
    print(f"Loaded counts -> ErrorJournal (TD/Alan/SK1): {len(ej_items)}, SK3/4: {len(e34_items)}, SK5: {len(e5_items)}, SK6: {len(e6_items)} | TOTAL: {len(all_errors)}")

    # Group by domainCode 1..5
    domain_names = {
        1: 'Domain 1: Manage Azure Identities & Governance',
        2: 'Domain 2: Implement & Manage Storage',
        3: 'Domain 3: Deploy & Manage Compute Resources',
        4: 'Domain 4: Implement & Manage Virtual Networking',
        5: 'Domain 5: Monitor & Maintain Azure Resources',
    }
    by_dom = {d: [] for d in range(1, 6)}
    for item in all_errors:
        by_dom[item['domainCode']].append(item)

    # Markdown generation
    num_dd = len(CHAT_DEEP_DIVES)
    md = [
        f'# AZ-104 Final Exam-Eve War-Room Master Review ({len(all_errors)} Errors + {num_dd} Complete Chat Topic Modules)',
        '',
        f'**Exam Appointment:** Tue Dec 1, 2026 @ 11:30 AM EAT (HaHuJobs Megenagna) | **Total Consolidated Coverage:** {num_dd} Complete Chat Topic Modules (Oct 23 – Nov 30) + {len(all_errors)} Exam Error Rules',
        '',
        '## Exam-Morning Execution Plan (Tue Dec 1 — Read First on Wakeup!)',
        f'1. **Morning Read (60–90m):** Skim ALL {num_dd} Chat Topic Modules + {len(all_errors)} Error Rules in this War Room. Tick checkboxes as you lock them in; click **Unchecked Only** for your final 15-min glance.',
        '2. **Drill Your Unreviewed Exam #6 Errors (26Q):** Use `exam_simulator.html?exam=errors6&mode=practice` (plus `errors5` & `errors34` if you want extra reps).',
        '3. **10:00 AM Sharp (from 4 Kilo):** Tell your 8 AM lab instructor you are leaving on the dot for **HaHuJobs Megenagna** (3rd Floor Sisay Plaza, beside Grace Plaza) for your **11:30 AM EAT** check-in.',
        '4. **Exam Kit:** **Signed Passport + Addis Residential ID (`Woreda 3`) + water + small prayer mat**!',
        '',
        '---',
        '',
        f'## Part 1: Every Chat Topic, Misconception & Verified Rule Covered (Oct 23 – Nov 30, {num_dd} Modules)',
        '',
    ]
    for dd in CHAT_DEEP_DIVES:
        md.append(f"### {dd['title']}")
        for b in dd['bullets']:
            clean_b = re.sub(r'<[^>]+>', '', b).replace('&gt;', '>').replace('&lt;', '<').replace('&ge;', '>=').replace('&le;', '<=').replace('&amp;', '&').replace('&harr;', '<->').replace('&rArr;', '=>').replace('&mdash;', '--').replace('&divide;', '/').replace('&rarr;', '->')
            md.append(f"- {clean_b}")
        md.append('')

    md.append('---')
    md.append(f'## Part 2: All {len(all_errors)} Logged Exam Errors by Domain (Alan PT01/PT02 + TD + Shireen PT01/PT03/PT04/PT05/PT06)')
    md.append('')
    for d in range(1, 6):
        md.append(f"### {domain_names[d]} ({len(by_dom[d])} rules)")
        for it in by_dom[d]:
            md.append(f"- **[{it['source']}] {strip_md(it['title'])}**  ")
            if it['trap']:
                md.append(f"  - *Trap:* {strip_md(it['trap'])}  ")
            md.append(f"  - *Rule:* {strip_md(it['rule'])}")
        md.append('')

    with open(f'{BASE}/final_exam_eve_master_review.md', 'w', encoding='utf-8') as f:
        f.write('\n'.join(md))

    # Build HTML Cards
    dd_html = []
    for dd in CHAT_DEEP_DIVES:
        lis = ''.join([f'<li>{b}</li>' for b in dd['bullets']])
        dd_html.append(f'''
        <section class="dd-card" data-domain="{dd['domain']}">
          <h3>{html.escape(dd['title'])}</h3>
          <ul>{lis}</ul>
        </section>''')

    dom_sections_html = []
    for d in range(1, 6):
        rows = []
        for it in by_dom[d]:
            trap_html = f'<div class="trap"><strong>Trap:</strong> {md_to_inline_html(it["trap"])}</div>' if it['trap'] else ''
            rows.append(f'''
            <div class="err-item" data-uid="{html.escape(it['uid'])}" data-domain="{d}" data-source="{html.escape(it['source'])}">
              <label class="chk-wrap">
                <input type="checkbox" class="rev-check" data-uid="{html.escape(it['uid'])}" />
                <div class="err-body">
                  <div class="err-head">
                    <span class="src-pill">{html.escape(it['source'])}</span>
                    <strong class="err-title">{html.escape(strip_md(it['title']))}</strong>
                  </div>
                  {trap_html}
                  <div class="rule"><strong>Rule:</strong> {md_to_inline_html(it['rule'])}</div>
                </div>
              </label>
            </div>''')
        dom_sections_html.append(f'''
        <section class="dom-section" id="dom-{d}" data-domain="{d}">
          <h2>{html.escape(domain_names[d])} <span class="cnt-pill">{len(by_dom[d])} rules</span></h2>
          {''.join(rows)}
        </section>''')

    html_doc = f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>AZ-104 Final Exam-Eve War Room ({num_dd} Chat Modules + {len(all_errors)} Errors)</title>
  <style>
    :root {{ --bg:#f8fafc; --card:#fff; --text:#0f172a; --muted:#475569; --border:#e2e8f0; --accent:#4f46e5; }}
    * {{ box-sizing:border-box; }}
    body {{ font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,sans-serif; background:var(--bg); color:var(--text); margin:0; padding:1rem; line-height:1.5; }}
    .wrap {{ max-width:1120px; margin:0 auto; }}
    .hero {{ background:linear-gradient(135deg,#0f172a,#1e1b4b); color:#fff; padding:1.4rem; border-radius:12px; margin-bottom:1rem; }}
    .hero h1 {{ margin:0 0 0.35rem; font-size:1.45rem; }}
    .schedule {{ background:#ecfdf5; border:1px solid #6ee7b7; border-left:5px solid #059669; border-radius:10px; padding:1rem 1.2rem; margin-bottom:1rem; font-size:0.86rem; color:#064e3b; }}
    .schedule h2 {{ margin:0 0 0.4rem; font-size:1rem; color:#065f46; }}
    .schedule ol {{ margin:0.35rem 0 0 1.2rem; padding:0; }}
    .toolbar {{ position:sticky; top:0.5rem; z-index:20; background:rgba(255,255,255,0.96); backdrop-filter:blur(6px); border:1px solid var(--border); border-radius:10px; padding:0.75rem; margin-bottom:1rem; display:flex; flex-wrap:wrap; gap:0.5rem; align-items:center; box-shadow:0 4px 12px rgba(0,0,0,0.06); }}
    .toolbar input[type="search"] {{ flex:1; min-width:210px; padding:0.45rem 0.7rem; border:1px solid #cbd5e1; border-radius:7px; font-size:0.85rem; }}
    .pill-btn {{ padding:0.35rem 0.65rem; border:1px solid #cbd5e1; background:#fff; border-radius:999px; font-size:0.76rem; font-weight:700; cursor:pointer; color:#334155; }}
    .pill-btn.active {{ background:#0f172a; color:#fff; border-color:#0f172a; }}
    .dd-card {{ background:#fff; border:1px solid #cbd5e1; border-left:4px solid #2563eb; border-radius:10px; padding:1rem 1.15rem; margin-bottom:0.85rem; overflow-wrap:anywhere; word-break:break-word; }}
    .dd-card h3 {{ margin:0 0 0.45rem; font-size:0.98rem; color:#1e3a8a; }}
    .dd-card ul {{ margin:0.25rem 0 0 1.2rem; padding:0; font-size:0.83rem; color:#1e293b; }}
    .dd-card li {{ margin-bottom:0.38rem; }}
    .dom-section {{ margin-top:1.4rem; }}
    .dom-section h2 {{ font-size:1.12rem; background:#0f172a; color:#fff; padding:0.6rem 0.9rem; border-radius:8px; display:flex; justify-content:space-between; align-items:center; gap:0.5rem; flex-wrap:wrap; }}
    .cnt-pill {{ font-size:0.75rem; background:rgba(255,255,255,0.16); padding:0.15rem 0.55rem; border-radius:999px; white-space:nowrap; }}
    .err-item {{ background:#fff; border:1px solid var(--border); border-radius:8px; padding:0.65rem 0.85rem; margin-bottom:0.5rem; transition:opacity 0.15s; }}
    .err-item.checked {{ opacity:0.5; background:#f1f5f9; }}
    .chk-wrap {{ display:flex; gap:0.65rem; align-items:flex-start; cursor:pointer; }}
    .rev-check {{ margin-top:0.25rem; width:16px; height:16px; flex-shrink:0; }}
    .err-body {{ flex:1; min-width:0; overflow-wrap:anywhere; word-break:break-word; }}
    .err-head {{ display:flex; flex-wrap:wrap; gap:0.4rem; align-items:center; margin-bottom:0.25rem; }}
    .src-pill {{ font-size:0.7rem; font-weight:800; padding:0.12rem 0.45rem; border-radius:5px; background:#e0e7ff; color:#3730a3; white-space:nowrap; }}
    .err-title {{ font-size:0.88rem; color:#0f172a; }}
    .trap {{ font-size:0.8rem; color:#991b1b; background:#fef2f2; padding:0.22rem 0.5rem; border-radius:5px; margin-bottom:0.25rem; overflow-wrap:anywhere; }}
    .rule {{ font-size:0.82rem; color:#065f46; background:#ecfdf5; padding:0.25rem 0.5rem; border-radius:5px; overflow-wrap:anywhere; }}
    code {{ background:#f1f5f9; padding:0.08rem 0.28rem; border-radius:4px; font-size:0.82em; overflow-wrap:anywhere; word-break:break-word; }}
    .btn-top {{ display:inline-block; padding:0.45rem 0.85rem; border-radius:7px; text-decoration:none; font-weight:700; font-size:0.8rem; margin-right:0.4rem; margin-top:0.4rem; }}
    @media (max-width: 768px) {{
      body {{ padding:0.6rem; }}
      .hero {{ padding:1rem; }}
      .schedule {{ padding:0.85rem 0.95rem; }}
      .toolbar {{ position:static; padding:0.65rem; }}
      .dd-card {{ padding:0.85rem 0.95rem; }}
    }}
  </style>
</head>
<body>
  <div class="wrap">
    <header class="hero">
      <div style="font-size:0.75rem;color:#a5b4fc;font-weight:700;text-transform:uppercase;">Tue Dec 1 @ 11:30 AM EAT • HaHuJobs Megenagna • Abdellah Shafi Kedir</div>
      <h1>⚡ AZ-104 Final Exam-Eve War Room ({num_dd} Chat Modules + {len(all_errors)} Errors)</h1>
      <div style="font-size:0.84rem;color:#cbd5e1;">Consolidates every topic &amp; verified rule from our Oct 23–Nov 30 chat ({num_dd} Modules) + Alan PT01/PT02, TD Sampler, Shireen PT01, PT03, PT04, PT05 &amp; PT06 ({len(all_errors)} logged error rules).</div>
      <div>
        <a class="btn-top" style="background:#dc2626;color:#fff;" href="exam_simulator.html?exam=errors6&mode=practice">🎯 Practice Exam #6 Errors (26Q)</a>
        <a class="btn-top" style="background:#b91c1c;color:#fff;" href="exam_simulator.html?exam=errors5&mode=practice">🔥 Exam #5 Errors (26Q)</a>
        <a class="btn-top" style="background:#991b1b;color:#fff;" href="exam_simulator.html?exam=errors34&mode=practice">👑 Exams #3/#4 Errors (48Q)</a>
        <a class="btn-top" style="background:#fff;color:#0f172a;" href="index.html">🏠 Study Hub</a>
      </div>
    </header>

    <section class="schedule">
      <h2>☀️ Exam-Morning Execution Plan (Tue Dec 1 • 11:30 AM Check-In @ Megenagna)</h2>
      <ol>
        <li><strong>Morning Read (60–90m):</strong> Skim all <strong>{num_dd} Complete Chat Topic Modules</strong> + all <strong>{len(all_errors)} Error Rules</strong> below. Tick each checkbox as you lock it in; switch to <strong>Unchecked Only</strong> for a final 15-min quick glance.</li>
        <li><strong>Fresh Exam #6 Practice:</strong> Run <a href="exam_simulator.html?exam=errors6&mode=practice" style="font-weight:800;color:#b91c1c;">Exam #6 Errors (26Q)</a> in Practice Mode (and revisit Exam #5 / #3–4 simulators via the red buttons above if needed).</li>
        <li><strong>10:00 AM Sharp from 4 Kilo:</strong> Leave your morning lab right at 10:00 AM for <strong>HaHuJobs</strong> (3rd Floor Sisay Plaza, beside Grace Plaza, Megenagna).</li>
        <li><strong>Carry With You:</strong> <strong>Signed Passport + Addis Residential ID (<code>Kolfe Keranio, Woreda 3</code>) + water + small prayer mat</strong>. Name on booking: <strong>Abdellah Shafi Kedir</strong> (<code>MS1101596048</code>).</li>
      </ol>
    </section>

    <div class="toolbar">
      <input type="search" id="search-box" placeholder="Filter BOTH Chat Modules &amp; Error Rules (e.g., Staging, asuid, AzCopy, Locks, AHB, Bastion, SMS)..." />
      <button class="pill-btn active" data-filter="all">All ({len(all_errors)})</button>
      <button class="pill-btn" data-filter="1">D1 Identity ({len(by_dom[1])})</button>
      <button class="pill-btn" data-filter="2">D2 Storage ({len(by_dom[2])})</button>
      <button class="pill-btn" data-filter="3">D3 Compute ({len(by_dom[3])})</button>
      <button class="pill-btn" data-filter="4">D4 Network ({len(by_dom[4])})</button>
      <button class="pill-btn" data-filter="5">D5 Monitor ({len(by_dom[5])})</button>
      <button class="pill-btn" data-filter="0">Boundaries/UI</button>
      <button class="pill-btn" id="btn-unreviewed">Unchecked Only</button>
      <span id="prog-text" style="font-size:0.78rem;font-weight:700;color:#4f46e5;">0 / {len(all_errors)} reviewed</span>
    </div>

    <h2 id="part1-hdr" style="margin:1.1rem 0 0.65rem;">🧠 Part 1: Every Chat Topic, Misconception &amp; Verified Rule (Oct 23 – Nov 30 &bull; {num_dd} Modules)</h2>
    <div id="dd-container">
      {''.join(dd_html)}
    </div>

    <h2 id="part2-hdr" style="margin:1.4rem 0 0.65rem;">📋 Part 2: Master Error Index ({len(all_errors)} Rules Across All Tests)</h2>
    {''.join(dom_sections_html)}
  </div>

  <script>
    const KEY = 'az104_final_eve_checked_v1';
    let checked = new Set(JSON.parse(localStorage.getItem(KEY) || '[]'));
    let activeDom = 'all';
    let onlyUnchecked = false;
    const total = {len(all_errors)};

    function updateProgress() {{
      document.getElementById('prog-text').textContent = checked.size + ' / ' + total + ' reviewed';
    }}
    function applyFilters() {{
      const q = document.getElementById('search-box').value.toLowerCase().trim();
      let ddVis = 0;
      document.querySelectorAll('.dd-card').forEach(el => {{
        const domOk = activeDom === 'all' || el.dataset.domain === activeDom;
        const textOk = !q || el.textContent.toLowerCase().includes(q);
        const show = domOk && textOk;
        el.style.display = show ? 'block' : 'none';
        if (show) ddVis++;
      }});
      document.getElementById('part1-hdr').style.display = ddVis > 0 ? 'block' : 'none';

      let errVis = 0;
      document.querySelectorAll('.err-item').forEach(el => {{
        const domOk = activeDom === 'all' || el.dataset.domain === activeDom;
        const unchkOk = !onlyUnchecked || !checked.has(el.dataset.uid);
        const textOk = !q || el.textContent.toLowerCase().includes(q);
        const show = domOk && unchkOk && textOk;
        el.style.display = show ? 'block' : 'none';
        if (show) errVis++;
      }});
      document.querySelectorAll('.dom-section').forEach(sec => {{
        const anyVis = Array.from(sec.querySelectorAll('.err-item')).some(el => el.style.display !== 'none');
        sec.style.display = anyVis ? 'block' : 'none';
      }});
      document.getElementById('part2-hdr').style.display = errVis > 0 ? 'block' : 'none';
    }}
    document.querySelectorAll('.rev-check').forEach(cb => {{
      const uid = cb.dataset.uid;
      if (checked.has(uid)) {{
        cb.checked = true;
        cb.closest('.err-item').classList.add('checked');
      }}
      cb.addEventListener('change', () => {{
        if (cb.checked) {{ checked.add(uid); cb.closest('.err-item').classList.add('checked'); }}
        else {{ checked.delete(uid); cb.closest('.err-item').classList.remove('checked'); }}
        localStorage.setItem(KEY, JSON.stringify([...checked]));
        updateProgress();
        if (onlyUnchecked) applyFilters();
      }});
    }});
    document.querySelectorAll('.pill-btn[data-filter]').forEach(btn => {{
      btn.addEventListener('click', () => {{
        document.querySelectorAll('.pill-btn[data-filter]').forEach(b => b.classList.remove('active'));
        btn.classList.add('active');
        activeDom = btn.dataset.filter;
        applyFilters();
      }});
    }});
    document.getElementById('btn-unreviewed').addEventListener('click', (e) => {{
      onlyUnchecked = !onlyUnchecked;
      e.target.classList.toggle('active', onlyUnchecked);
      applyFilters();
    }});
    document.getElementById('search-box').addEventListener('input', applyFilters);
    updateProgress();
  </script>
</body>
</html>'''

    with open(f'{BASE}/final_exam_eve_master_review.html', 'w', encoding='utf-8') as f:
        f.write(html_doc)
    print(f"Wrote {BASE}/final_exam_eve_master_review.html ({os.path.getsize(f'{BASE}/final_exam_eve_master_review.html')/1024:.1f} KB)")
    print(f"Wrote {BASE}/final_exam_eve_master_review.md ({os.path.getsize(f'{BASE}/final_exam_eve_master_review.md')/1024:.1f} KB)")


if __name__ == '__main__':
    build_all()
