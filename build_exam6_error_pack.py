import json, re, html, os

with open('/home/actual/projects/az-104/parsed_exam6_questions.json', 'r', encoding='utf-8') as f:
    raw_exam6 = json.load(f)

EXAM6_MAP = {q['qnum']: q for q in raw_exam6}
MISSED_QIDS = [1, 2, 3, 8, 9, 10, 20, 22, 27, 32, 38, 39, 41, 42, 43, 44, 46, 51, 53, 55, 56, 65, 66, 67, 71, 82]
MULTI_SELECT_QIDS = {39, 51}

MARKERS = {
    'Correct answer',
    'Your answer is incorrect',
    'Correct selection',
    'Your selection is correct',
    'Your selection is incorrect',
}

DEEP_DIVES = {
    'mau_backup_firewall': """
<div style="margin:0.85rem 0;padding:0.9rem;background:#eff6ff;border:1px solid #bfdbfe;border-radius:6px;">
  <strong style="color:#1e40af;font-size:0.92rem;">📌 Verified Deep-Dive: Backup Vault Security — Resource Guard (MUA) &amp; Storage Firewalls</strong>
  <ul style="margin-left:1.25rem;font-size:0.81rem;color:#1e3a8a;line-height:1.45;margin-top:0.35rem;">
    <li><strong>Multi-User Authorization (MUA) (Q1):</strong> Before enabling MUA on a Recovery Services vault (or Backup vault), you MUST create a separate Azure <strong>Resource Guard</strong> resource (ideally owned by a separate security admin in another subscription or tenant). Vault admins must NOT have contributor/owner permissions on the Resource Guard — critical operations (disabling soft delete, stopping backup &amp; deleting data, lowering retention) require JIT approval (e.g., via Entra PIM) on that Resource Guard.</li>
    <li><strong>Backup of Unmanaged Disks + Storage Firewall (Q32):</strong> When VMs still use <strong>unmanaged disks</strong> (page blobs inside your storage account) and you turn ON the storage account firewall ("Selected virtual networks and IP addresses"), Azure Backup is blocked from reading/writing blobs <strong>unless</strong> you check <strong>"Allow Azure services on the trusted services list to access this storage account"</strong>! <em>(Managed disks don't hit your storage account firewall.)</em></li>
  </ul>
</div>
""",
    'public_ips_lb_fw': """
<div style="margin:0.85rem 0;padding:0.9rem;background:#fef2f2;border:1px solid #fecaca;border-radius:6px;">
  <strong style="color:#991b1b;font-size:0.92rem;">📌 Verified Deep-Dive: Public IP SKUs/Tiers, Azure Firewall, Standard LB Probes &amp; Bastion</strong>
  <ul style="margin-left:1.25rem;font-size:0.81rem;color:#7f1d1d;line-height:1.45;margin-top:0.35rem;">
    <li><strong>Azure Firewall Public IP Rules (Q2):</strong> Requires <strong>Standard SKU + Static + Regional tier + IPv4</strong>. Why others fail: <em>Basic SKU</em> is unsupported (and Basic Public IPs retired Sept 30, 2025!); <em>Global tier</em> is strictly for cross-region Azure Load Balancers; classic <em>IPv6</em> is unsupported for standard AZ-104 single-IP firewall questions (2026 note: IPv6 preview exists in dual-stack mode only, never IPv6-only).</li>
    <li><strong>Standard Load Balancer Public IP (Q71):</strong> Public Standard LB requires <strong>Standard SKU + Static</strong> assignment — and supports <strong>BOTH IPv4 and IPv6</strong>! Basic SKU (Static or Dynamic) cannot bind to a Standard LB.</li>
    <li><strong>Load Balancer Health Probe Killed by NSG (Q67):</strong> Every NSG includes default rule Priority <code>65001 AllowAzureLoadBalancerInBound</code> allowing health probes from Azure's platform IP <code>168.63.129.16</code> (<code>AzureLoadBalancer</code> service tag). A custom Deny rule with priority <strong>&lt; 65001</strong> (like Priority <code>200 Block_All_Other_443</code>) blocks the probe first, marking the VM <strong>Unhealthy</strong> so NO client traffic reaches it — even if Priority <code>100</code> explicitly allowed the client's IP!</li>
    <li><strong>Azure Bastion Scaling &amp; Portal SSH (Q43 &amp; Q53):</strong>
      <ul>
        <li><strong>Basic SKU:</strong> Fixed at <strong>2 instances</strong> (no host scaling!), supports <strong>browser portal RDP &amp; SSH</strong> across directly peered VNets (Q53 = True), does NOT support native clients (<code>mstsc.exe</code> / <code>az network bastion ssh</code>).</li>
        <li><strong>Standard SKU:</strong> Unlocks host scaling (<strong>2 to 50 instances</strong>; each instance handles ~<strong>40 concurrent SSH</strong> or ~<strong>20 RDP</strong> sessions → 100 SSH needs ≥3 instances, and scaling requires <code>AzureBastionSubnet</code> ≥ <code>/26</code>!).</li>
      </ul>
    </li>
  </ul>
</div>
""",
    'rbac_governance_entra': """
<div style="margin:0.85rem 0;padding:0.9rem;background:#fefce8;border:1px solid #fde047;border-radius:6px;">
  <strong style="color:#854d0e;font-size:0.92rem;">📌 Verified Deep-Dive: RBAC Plane Separation, Co-Admin Scope, Entra Permissions &amp; ARM Inheritance</strong>
  <ul style="margin-left:1.25rem;font-size:0.81rem;color:#713f12;line-height:1.45;margin-top:0.35rem;">
    <li><strong>Co-Administrator Scope (Q3):</strong> Classic subscription role — can ONLY be assigned at the <strong>Subscription scope</strong> (never MG, RG, or VM). Grants Owner-like resource permissions without RBAC role-assignment power (Note: Microsoft retired Classic Administrators in favor of RBAC <code>Owner</code>).</li>
    <li><strong>Management Plane vs Data Plane RBAC (Q8, Q38, Q51, Q56):</strong>
      <ul>
        <li><code>Reader</code> / <code>Storage Account Contributor</code> / <code>Global Administrator</code> = <strong>ZERO data-plane read/write access</strong> to blobs or file shares!</li>
        <li>To read/upload blobs → need data-plane role (<code>Storage Blob Data Reader/Contributor</code>) assigned in IAM (does NOT grant Azure Files access!).</li>
        <li>To grant a cloud Entra user access to an Azure File share (<code>share1</code>) → go directly to <code>share1</code> → <strong>Access control (IAM)</strong> and assign <code>Storage File Data SMB Share Contributor</code>.</li>
      </ul>
    </li>
    <li><strong>Microsoft Entra Default User Role Permissions (Q39):</strong>
      <ul>
        <li>Stop standard users creating App Registrations / Service Principals → <strong>Users can register applications = No</strong>.</li>
        <li>Block UI management while keeping PowerShell / CLI / Microsoft Graph access → <strong>Restrict access to Microsoft Entra admin center = Yes</strong>.</li>
      </ul>
    </li>
    <li><strong>ARM Location Expression Rule (Q46):</strong> <code>[resourceGroup().location]</code> ALWAYS pulls the resource group's region (e.g., <code>centralus</code>), completely ignoring any unused template parameter like <code>"defaultValue": "westus"</code>!</li>
  </ul>
</div>
""",
    'storage_security_sas_routing': """
<div style="margin:0.85rem 0;padding:0.9rem;background:#ecfeff;border:1px solid #a5f3fc;border-radius:6px;">
  <strong style="color:#155e75;font-size:0.92rem;">📌 Verified Deep-Dive: Storage Post-Creation Settings, Routing Preference &amp; SAS When Key Access Disabled</strong>
  <ul style="margin-left:1.25rem;font-size:0.81rem;color:#164e63;line-height:1.45;margin-top:0.35rem;">
    <li><strong>Network Routing Preference (Q9):</strong> Default = <strong>Microsoft network routing</strong> (enters/stays on Microsoft backbone closest to user for lowest latency, higher egress cost). Switching to <strong>Internet routing</strong> routes via public transit ISP near the storage account to <strong>minimize egress cost</strong> (changeable anytime post-creation).</li>
    <li><strong>Post-Creation Storage Encryption Rules (Q10):</strong>
      <ul>
        <li><strong>Encryption type (MMK ↔ CMK):</strong> CAN be modified anytime after creation!</li>
        <li><strong>Infrastructure encryption (double encryption):</strong> Creation-time ONLY — cannot be enabled/disabled later!</li>
        <li><strong>Account kind / Premium account type &amp; legacy CMK support scope flags:</strong> Fixed at creation.</li>
      </ul>
    </li>
    <li><strong>Disable Storage Account Key Access (`Allow storage account key access = Disabled`) (Q41 &amp; Q42):</strong> Immediately invalidates <strong>Shared Keys, Connection Strings, Service SAS, AND Account SAS</strong> (because Service/Account SAS are HMAC-signed with the account key!). Only <strong>Entra ID RBAC</strong> and <strong>User Delegation SAS</strong> (signed with Entra ID delegation key) still work!</li>
  </ul>
</div>
""",
    'appservice_aca_compute': """
<div style="margin:0.85rem 0;padding:0.9rem;background:#f0fdf4;border:1px solid #bbf7d0;border-radius:6px;">
  <strong style="color:#166534;font-size:0.92rem;">📌 Verified Deep-Dive: App Service VNet/ASE, Autoscale Cooldown, Container Apps Subnet &amp; ACR Admin</strong>
  <ul style="margin-left:1.25rem;font-size:0.81rem;color:#14532d;line-height:1.45;margin-top:0.35rem;">
    <li><strong>App Service VNet Integration vs App Service Environment (ASE) (Q20 &amp; Q22):</strong>
      <ul>
        <li><strong>Regional VNet Integration</strong> (Multitenant Basic/Standard/Premium) = <strong>OUTBOUND-only</strong> into host VNet and <strong>directly peered VNets</strong> (`WebApp1` → `VM2` ✅; integration subnet inbound NSG does NOT control inbound app requests).</li>
        <li><strong>App Service Environment (ASE v3, Isolated)</strong> deploys directly inside your VNet subnet (`Subnet3`) so BOTH inbound &amp; outbound traffic flow natively in VNet and across peered VNets (`WebApp2` → `VM1` ✅).</li>
      </ul>
    </li>
    <li><strong>Autoscale Duration + Cooldown Math (Q44):</strong> Sliding window holds 80% &gt; 70% threshold continuously. Starts at <code>2</code> → scales +1 at <strong>15 min</strong> (now <code>3</code>) → 5-min cooldown → immediately eligible at <strong>20 min</strong> because sliding lookback is still &gt;70% (now <code>4</code>) → 5-min cooldown → scales +1 at <strong>25 min</strong> (hits max cap <strong><code>5</code></strong>) → stays at <code>5</code> at 30 min!</li>
    <li><strong>Azure Container Apps Subnet Sizing (Q65 &amp; Q66):</strong> Exam tests the classic <strong>Consumption-only environment minimum subnet = <code>/23</code> (512 IPs)</strong> — eliminating VNet1 (<code>/23</code> total minus <code>/24</code> Subnet1 = only <code>/24</code> left) and VNet2 (<code>/16</code> total minus two <code>/17</code>s = 0 left), leaving <strong>VNet3</strong> (<code>/16</code> with only one <code>/24</code> used). *(2026 Azure Update: modern <strong>Workload Profiles</strong> environments reduce minimum subnet size to <code>/27</code> [32 IPs], or <code>/25</code> Flexible!)*</li>
    <li><strong>Azure Container Registry (ACR) Admin User (Q55):</strong> Enabling Admin User sets the login username to the <strong>exact registry name itself</strong> (e.g., <code>ShireenReg1</code>), never <code>root</code>/<code>admin</code>/<code>administrator</code>!</li>
  </ul>
</div>
""",
    'monitor_alerts_logs': """
<div style="margin:0.85rem 0;padding:0.9rem;background:#f5f3ff;border:1px solid #ddd6fe;border-radius:6px;">
  <strong style="color:#5b21b6;font-size:0.92rem;">📌 Verified Deep-Dive: Activity Log Administrative Alerts &amp; Windows Event Log Alert Targets</strong>
  <ul style="margin-left:1.25rem;font-size:0.81rem;color:#4c1d95;line-height:1.45;margin-top:0.35rem;">
    <li><strong>Activity Log Alert Scope &amp; Administrative Events (Q27):</strong> Any ARM control-plane <strong>Create / Update / Delete</strong> operation is logged under the Activity Log <strong>Administrative</strong> category (typically ~3–20 min ingestion). Creating a new managed disk and attaching it to <code>VM1</code> generates create/update events inside <code>RG1</code> AND update on <code>VM1</code> — firing <strong>both</strong> the RG-scoped rule (`Alert1`) and the VM-scoped rule (`Alert2`)!</li>
    <li><strong>Alert Target for VM Windows System Event Logs (Q82):</strong> Direct VM alerts only inspect platform <strong>Metrics</strong> (CPU, Disk IOPS, Network). Windows Event Logs collected by AMA/MMA live inside the <strong>Azure Log Analytics Workspace</strong> (`Event` table), so the alert rule's <strong>target resource MUST be the Log Analytics workspace</strong> (running a KQL Log Search alert).</li>
  </ul>
</div>
"""
}

META = {
    1: {
        'title': 'Multi-User Authorization (MUA) Prerequisite Resource — Resource Guard',
        'domain_override': ('Domain 1: Manage Azure identities and governance', 1),
        'trap': 'Picking Managed Identity or Administrative Unit instead of the dedicated Resource Guard authorization proxy.',
        'core_rule': 'Multi-User Authorization (MUA) for a Recovery Services vault protects critical destructive actions (disabling soft delete, stopping backup) by routing approval through a separate Azure Resource Guard resource owned by a separate security admin/subscription.',
        'takeaway': 'Backup Vault / RSV Multi-User Authorization (MUA) ALWAYS requires a Resource Guard first.',
        'deep_dive': 'mau_backup_firewall',
        'url_override': 'https://learn.microsoft.com/en-us/azure/backup/backup-azure-sec-mua-configure',
    },
    2: {
        'title': 'Azure Firewall Public IP Eligibility (Standard, IPv4, Regional, Static)',
        'domain_override': ('Domain 4: Implement and manage virtual networking', 4),
        'trap': 'Including Global-tier Standard IPv4 (for Cross-Region LB only) or IPv6 public IPs for Azure Firewall.',
        'core_rule': 'Azure Firewall is a regional resource that requires Standard SKU, Static, Regional tier, IPv4 public IP addresses. Basic SKU and Global tier fail; standard single-IP firewall questions also exclude IPv6 (2026 note: Basic public IPs retired Sept 30 2025; IPv6 preview only supports dual-stack).',
        'takeaway': 'Azure Firewall Public IP = IPv4 + Standard SKU + Regional Tier + Static.',
        'deep_dive': 'public_ips_lb_fw',
    },
    3: {
        'title': 'Classic Co-Administrator Role Assignment Scope (Subscription Only)',
        'domain_override': ('Domain 1: Manage Azure identities and governance', 1),
        'trap': 'Thinking Co-administrator behaves like modern Azure RBAC Owner and can be scoped to Management Groups or Resource Groups.',
        'core_rule': 'Classic subscription roles (Account Admin, Service Admin, Co-Administrator) exist strictly at the Subscription scope — never MG, RG, or VM. Note: Microsoft retired Classic Administrators in favor of Azure RBAC Owner at Subscription/RG/MG scopes.',
        'takeaway': 'Co-administrator -> Subscription ONLY (never MG/RG/VM).',
        'deep_dive': 'rbac_governance_entra',
    },
    8: {
        'title': 'Assigning Storage File Data SMB Share Contributor to a Cloud Entra User',
        'domain_override': ('Domain 2: Implement and manage storage', 2),
        'trap': 'Picking "Enable identity-based data access" (needed only for AD DS / Entra Kerberos / Entra DS SMB mounting) instead of IAM role assignment first.',
        'core_rule': 'To grant an Entra user (User1) the Storage File Data SMB Share Contributor RBAC role on share1, open share1 -> Access control (IAM) and add the role assignment directly.',
        'takeaway': 'Assigning Azure RBAC roles on a specific share -> Access control (IAM) on share1 first.',
        'deep_dive': 'rbac_governance_entra',
    },
    9: {
        'title': 'Minimizing Storage Egress Networking Costs via Routing Preference',
        'domain_override': ('Domain 2: Implement and manage storage', 2),
        'trap': 'Changing Performance (Standard vs Premium storage IOPS) thinking it lowers WAN networking/egress charges.',
        'core_rule': 'Microsoft network routing (default) keeps client traffic on the Azure global WAN for lowest latency but higher egress billing. Changing Default routing tier to Internet routing hands traffic off to transit ISPs near the storage account to minimize network egress cost.',
        'takeaway': 'Lower storage egress network cost -> change Default routing tier from Microsoft network to Internet routing.',
        'deep_dive': 'storage_security_sas_routing',
    },
    10: {
        'title': 'Storage Account Settings Modifiable After Creation (Encryption Type)',
        'domain_override': ('Domain 2: Implement and manage storage', 2),
        'trap': 'Assuming Infrastructure Encryption (2x encryption) can be toggled on after provisioning.',
        'core_rule': 'After creation, you CAN switch Encryption type (Microsoft-managed keys <-> Customer-managed keys) and network routing preference. Infrastructure encryption and initial account type/CMK scope provisioning constraints cannot be retroactively flipped on.',
        'takeaway': 'Infrastructure encryption = creation-only! Encryption type (MMK <-> CMK) = changeable post-creation.',
        'deep_dive': 'storage_security_sas_routing',
    },
    20: {
        'title': 'Multitenant App Service Regional VNet Integration Outbound Across Peering',
        'domain_override': ('Domain 4: Implement and manage virtual networking', 4),
        'trap': 'Thinking VNet Integration cannot reach VMs inside a peered VNet (VNet2).',
        'core_rule': 'Regional VNet Integration gives App Service (WebApp1 on Premium) private outbound access into VNet1 AND same-region peered VNets (VNet2 -> VM2), subject to destination NSG rules (NSG2).',
        'takeaway': 'App Service VNet Integration allows outbound calls to its host VNet AND same-region peered VNets.',
        'deep_dive': 'appservice_aca_compute',
    },
    22: {
        'title': 'App Service Environment (ASE / Isolated Tier) Communication Across Peered VNet',
        'domain_override': ('Domain 4: Implement and manage virtual networking', 4),
        'trap': 'Thinking an ASE in VNet2 Subnet3 is isolated from peered VNet1 resources.',
        'core_rule': 'An App Service Environment (Isolated tier) deploys natively inside a VNet subnet (Subnet3 in VNet2). Just like a VM in Subnet3, WebApp2 can privately communicate with VMs in directly peered VNets (VM1 in VNet1), governed by NSG1.',
        'takeaway': 'ASE lives inside the VNet natively -> communicates across VNet peering in both directions (subject to NSGs).',
        'deep_dive': 'appservice_aca_compute',
    },
    27: {
        'title': 'Activity Log Administrative Alerts — RG Scope + VM Scope Triggered Together',
        'domain_override': ('Domain 5: Monitor and maintain Azure resources', 5),
        'trap': 'Thinking attaching a virtual disk only triggers the VM alert (Alert2) or neither.',
        'core_rule': 'Creating a managed disk in RG1 and attaching it to VM1 produces Activity Log Administrative Create/Update events both inside Resource Group RG1 and on VM1 itself — firing BOTH Alert1 (RG1 scope) and Alert2 (VM1 scope).',
        'takeaway': 'ARM Create/Update/Delete inside an RG fires alerts scoped to the Resource Group AND alerts scoped to the specific resource.',
        'deep_dive': 'monitor_alerts_logs',
    },
    32: {
        'title': 'Azure Backup of Unmanaged VM Disks Behind Storage Account Firewall',
        'domain_override': ('Domain 4: Implement and manage virtual networking', 4),
        'trap': 'Assuming Azure Backup automatically works during scheduled backups or VNet endpoint rules allow Microsoft.RecoveryServices by default.',
        'core_rule': 'With Storage Public Network Access restricted to Selected VNets/IPs, Azure Backup cannot access unmanaged disks (page blobs) unless "Allow Azure services on the trusted services list to access this storage account" is explicitly enabled.',
        'takeaway': 'Storage Firewall Enabled + Unmanaged Disk Backup fails ("never") unless Trusted Azure Services bypass is checked!',
        'deep_dive': 'mau_backup_firewall',
    },
    38: {
        'title': 'Global Administrator Role vs Azure Files Data-Plane Access',
        'domain_override': ('Domain 2: Implement and manage storage', 2),
        'trap': 'Assuming Microsoft Entra ID Global Administrator automatically grants data-plane permissions to all Azure File shares.',
        'core_rule': 'Entra Global Administrator is a directory role — it grants ZERO automatic control-plane Subscription RBAC and ZERO data-plane permissions on Azure Files or Blobs unless the user is explicitly assigned a Share data role (e.g., Storage File Data SMB Share Reader/Contributor).',
        'takeaway': 'Global Admin != Azure Storage data access! Explicit data-plane RBAC roles are always required.',
        'deep_dive': 'rbac_governance_entra',
    },
    39: {
        'title': 'Entra ID Default User Role Permissions — Block App Registration & Admin Portal UI',
        'domain_override': ('Domain 1: Manage Azure identities and governance', 1),
        'trap': 'Picking Setting 3 (Users can create security groups) instead of Setting 1 (App registration creates service principals).',
        'core_rule': 'To stop standard users creating new Service Principals -> turn OFF Setting 1 ("Users can register applications"). To restrict users to PowerShell/CLI/Graph instead of portal UI -> turn ON Setting 5 ("Restrict access to Microsoft Entra admin center").',
        'takeaway': 'Service Principal creation = "Users can register applications"; UI block keeping PS/Graph = "Restrict access to Microsoft Entra admin center".',
        'deep_dive': 'rbac_governance_entra',
    },
    41: {
        'title': 'Service SAS Invalidation When Storage Account Key Access Is Disabled',
        'domain_override': ('Domain 2: Implement and manage storage', 2),
        'trap': 'Thinking a Service SAS with full permissions still works when Allow storage account key access is Disabled.',
        'core_rule': 'Service SAS tokens are cryptographically signed using the Storage Account Key. Disabling "Allow storage account key access" immediately rejects ALL requests using Shared Keys or Key-signed SAS tokens (Service SAS and Account SAS) — only User Delegation SAS (Entra-signed) survives.',
        'takeaway': 'Storage Key Access = Disabled breaks Service SAS & Account SAS! Only User Delegation SAS (Entra ID) still works.',
        'deep_dive': 'storage_security_sas_routing',
    },
    42: {
        'title': 'Account SAS Invalidation When Storage Account Key Access Is Disabled',
        'domain_override': ('Domain 2: Implement and manage storage', 2),
        'trap': 'Thinking Account SAS applies to share1 independently of storage account key status.',
        'core_rule': 'Just like Service SAS, an Account SAS is signed with the Storage Account Key. With "Allow storage account key access" set to Disabled on contoso2024, User3\'s Account SAS is rejected for share1.',
        'takeaway': 'Account SAS relies on the Storage Account Key -> Blocked whenever Shared Key access is Disabled.',
        'deep_dive': 'storage_security_sas_routing',
    },
    43: {
        'title': 'Azure Bastion Concurrent SSH Scaling — Basic vs Standard SKU',
        'domain_override': ('Domain 4: Implement and manage virtual networking', 4),
        'trap': 'Trying to resize AzureBastionSubnet first instead of upgrading from Basic SKU (fixed 2 instances, no host scaling).',
        'core_rule': 'Basic SKU Bastion is locked to 2 instances with host scaling disabled (~20-40 sessions). To support 100 simultaneous SSH connections, first upgrade Bastion1 to Standard SKU (supports manual scaling 2-50 instances, ~40 concurrent SSH per instance -> 3+ instances; requires >= /26 subnet for scaling).',
        'takeaway': 'Host scaling on Bastion (>2 instances / 100 SSH sessions) requires upgrading Basic -> Standard SKU first.',
        'deep_dive': 'public_ips_lb_fw',
    },
    44: {
        'title': 'App Service Autoscale Sliding Window + Cooldown Timeline Math (Max 5 Instances)',
        'domain_override': ('Domain 3: Deploy and manage Azure compute resources', 3),
        'trap': 'Thinking the 15-minute duration resets from zero after every 5-minute cooldown (yielding 3 or 4 instances instead of 5).',
        'core_rule': 'Starts at 2 instances. After 15 min at 80% memory (>70%), adds +1 -> 3 instances. Cooldown waits 5 min (at t=20m); because the sliding 15-min average is STILL 80%, it adds +1 immediately -> 4 instances! After another 5-min cooldown (t=25m), adds +1 -> hits Maximum = 5 instances.',
        'takeaway': 'Cooldown does NOT wipe metric history! After cooldown expires, sustained high sliding-window average triggers immediately every cooldown cycle.',
        'deep_dive': 'appservice_aca_compute',
    },
    46: {
        'title': 'ARM Template Deployment Region: [resourceGroup().location] vs Default Parameter',
        'domain_override': ('Domain 3: Deploy and manage Azure compute resources', 3),
        'trap': 'Seeing "defaultValue": "westus" in parameters.location and assuming storage accounts deploy to West US.',
        'core_rule': 'The resource definition specifies "location": "[resourceGroup().location]". Because RG1 was created in "centralus", all 3 copied storage accounts deploy in Central US — the unused westus default parameter has zero effect.',
        'takeaway': 'Always check each resource\'s actual "location" expression: [resourceGroup().location] overrides unused template parameters.',
        'deep_dive': 'rbac_governance_entra',
    },
    51: {
        'title': 'Storage Account RBAC: Reader (Management) + Storage Blob Data Contributor (Data)',
        'domain_override': ('Domain 2: Implement and manage storage', 2),
        'trap': 'Thinking Reader + Blob Data Contributor lets User1 view Azure File shares or edit storage firewall.',
        'core_rule': 'Reader grants read-only metadata view of storageacct1234 (cannot change firewalls or assign RBAC roles). Storage Blob Data Contributor grants read/write/delete on BLOBS ONLY (Upload & View blobs) — Azure Files requires Storage File Data SMB Share Reader/Contributor.',
        'takeaway': 'Storage Blob Data Contributor = Blobs ONLY (no File shares, no Firewalls, no RBAC role assignments).',
        'deep_dive': 'rbac_governance_entra',
    },
    53: {
        'title': 'Azure Bastion Basic SKU Supporting Portal Browser SSH Across Peered VNets',
        'domain_override': ('Domain 4: Implement and manage virtual networking', 4),
        'trap': 'Confusing Basic SKU\'s lack of Native Client support (ssh.exe / mstsc.exe) with browser-based Azure Portal SSH.',
        'core_rule': 'Bastion Basic SKU in VNet1 supports BOTH RDP and SSH inside the Azure Portal browser across VNet1 AND directly peered VNet2 (VM2 Linux)! Only native local clients (mstsc.exe / az network bastion ssh) require Standard SKU.',
        'takeaway': 'Bastion Basic SKU = Portal browser RDP & SSH YES (across direct peering too!); Native Client (mstsc/CLI) NO.',
        'deep_dive': 'public_ips_lb_fw',
    },
    55: {
        'title': 'Azure Container Registry (ACR) Admin User Sign-In Username',
        'domain_override': ('Domain 3: Deploy and manage Azure compute resources', 3),
        'trap': 'Guessing Linux/generic usernames like root, admin, or administrator.',
        'core_rule': 'When you enable the Admin User on an Azure Container Registry (e.g., ShireenReg1), Azure sets the username to the exact name of the container registry itself (ShireenReg1) paired with an auto-generated access key password.',
        'takeaway': 'ACR Admin User login username = EXACT Registry Name (e.g., ShireenReg1).',
        'deep_dive': 'appservice_aca_compute',
    },
    56: {
        'title': 'Control-Plane Reader + Storage Account Level Public Access Flag vs Container Public Read',
        'domain_override': ('Domain 2: Implement and manage storage', 2),
        'trap': 'Seeing "Allow Blob public access: Enabled" + Reader role and thinking User1 can read File1.',
        'core_rule': 'First, Azure RBAC Reader gives control-plane configuration metadata only — ZERO blob data access. Second, "Allow Blob public access = Enabled" at the account level merely permits containers to opt into anonymous access; unless container1 itself is set to Public/Blob anonymous access, User1 cannot read File1.',
        'takeaway': 'Account Reader != Data Read, and Account Public Access Enabled != Anonymous Container Access enabled by default.',
        'deep_dive': 'rbac_governance_entra',
    },
    65: {
        'title': 'Container Apps Environment VNet Placement (Min /23 Subnet Exhaustion Check)',
        'domain_override': ('Domain 3: Deploy and manage Azure compute resources', 3),
        'trap': 'Thinking VNet1 (/23 with a /24 subnet already used) or VNet2 (/16 with two /17 subnets) still has room for a /23 subnet.',
        'core_rule': 'Legacy/Consumption Container Apps Environments require a new dedicated /23 subnet (512 IPs). VNet1 (/23 = 512 IPs, 256 used by Subnet1 -> only 256 left ❌). VNet2 (/16 = 65,536 IPs, two /17s = 100% full ❌). VNet3 (/16 with only Subnet3 /24 = 65,280 free ✅). (Note: 2026 Workload Profiles use /27).',
        'takeaway': 'Always subtract existing subnet CIDRs from total VNet address space! Two /17s = 100% of a /16; one /24 eats half a /23.',
        'deep_dive': 'appservice_aca_compute',
        'url_override': 'https://learn.microsoft.com/en-us/azure/container-apps/vnet-custom?tabs=bash&pivots=azure-portal#restrictions',
    },
    66: {
        'title': 'Container Apps Environment Minimum Dedicated Subnet Mask (/23 Legacy Consumption)',
        'domain_override': ('Domain 3: Deploy and manage Azure compute resources', 3),
        'trap': 'Picking /26 or /24 instead of AZ-104\'s tested /23 Consumption-only requirement.',
        'core_rule': 'Per the classic Container Apps VNet architecture tested in AZ-104, a Consumption-only Container Apps Environment requires a minimum /23 subnet (512 IPs). Note for real-world 2026 deployments: default Workload Profiles environments lower the minimum subnet to /27 (32 IPs).',
        'takeaway': 'AZ-104 Container Apps VNet Consumption subnet minimum = /23 (512 IPs); modern Workload Profiles = /27 (32 IPs).',
        'deep_dive': 'appservice_aca_compute',
    },
    67: {
        'title': 'Standard Load Balancer Outage Caused by NSG Blocking Health Probe (AllowAzureLoadBalancerInBound)',
        'domain_override': ('Domain 4: Implement and manage virtual networking', 4),
        'trap': 'Thinking Priority 100 Allow 131.107.100.50 TCP 443 guarantees client access even when Priority 200 blocks TCP 443.',
        'core_rule': 'Priority 200 Block_All_Other_443 (Deny Any->Any TCP 443) executes BEFORE default rule 65001 AllowAzureLoadBalancerInBound! Because the Load Balancer health probe from 168.63.129.16 uses TCP 443, the probe fails, marking VM2 Unhealthy and dropping client traffic. Deleting Priority 200 (or adding Priority 150 Allow AzureLoadBalancer) restores health probes and traffic.',
        'takeaway': 'Custom NSG Deny TCP 443/80/Any below 65001 kills Azure Load Balancer Health Probes -> Backend VM marked Unhealthy!',
        'deep_dive': 'public_ips_lb_fw',
    },
    71: {
        'title': 'Public Standard Load Balancer Compatible Public IP Addresses (IPv6 Standard Static OK!)',
        'domain_override': ('Domain 4: Implement and manage virtual networking', 4),
        'trap': 'Eliminating IP3 because it is IPv6 (confusing Azure Firewall\'s IPv4 requirement with Azure Standard Load Balancer!).',
        'core_rule': 'Azure Standard Load Balancer requires Standard SKU + Static assignment — and FULLY supports BOTH IPv4 and IPv6! Basic SKU (IP1, IP2) is never compatible with Standard Load Balancer, making IP3 (IPv6, Standard, Static, Zone-redundant) uniquely valid.',
        'takeaway': 'Standard Load Balancer = Standard + Static (IPv4 OR IPv6 both work!). Azure Firewall = IPv4 Standard Static.',
        'deep_dive': 'public_ips_lb_fw',
    },
    82: {
        'title': 'Azure Monitor Alert Target for VM Windows System Event Logs',
        'domain_override': ('Domain 5: Monitor and maintain Azure resources', 5),
        'trap': 'Selecting the VM or "metric alert" when alerting on Windows OS Event Logs.',
        'core_rule': 'Platform VM alerts only evaluate numerical Metrics (CPU, Network, Disk). Windows Event Logs collected from VM1 are stored inside an Azure Log Analytics workspace, so you MUST target the Log Analytics workspace to run a KQL Log Search alert on the System event log.',
        'takeaway': 'Alerting on OS Event Logs / Syslog / KQL queries -> Target resource = Log Analytics Workspace (Log Search alert).',
        'deep_dive': 'monitor_alerts_logs',
    },
}

CUSTOM_DISTRACTORS = {
    2: {
        'B': 'IP2 uses the Global tier (for Cross-Region Load Balancers only); Azure Firewall is regional and requires Regional-tier Standard IPv4 Static public IPs.',
        'C': 'IP2 is Global tier (invalid for Azure Firewall) and IP5 is IPv6 (Azure Firewall requires IPv4 in standard single-IP configurations).',
        'D': 'IP2 is Global tier, IP4 is Basic SKU (unsupported), and IP5 is IPv6.',
    },
    3: {
        'A': 'VM1 is a virtual machine resource; classic Co-administrator roles can never be scoped to individual resources.',
        'B': 'MG1 is a Management Group; only modern Azure RBAC roles (such as Owner) support Management Group scope — Co-administrator is strictly Subscription-scoped.',
        'C': 'RG1 is a Resource Group; Co-administrator cannot be assigned at the Resource Group level.',
    },
    20: {
        'B': 'Incorrect because App Service Regional VNet Integration (Premium tier) supports outbound private connectivity not only to VNet1, but also to directly peered same-region VNets like VNet2 (subject to NSG2 rules).',
    },
    22: {
        'B': 'Incorrect because WebApp2 runs inside an Isolated App Service Environment (ASE) natively deployed in VNet2/Subnet3, which communicates over VNet peering to VNet1/VM1 (subject to NSG1 rules).',
    },
    27: {
        'A': 'Creating and attaching a disk generates Activity Log Administrative events on both the RG and VM, so alerts do fire.',
        'B': 'Attaching the disk also updates VM1 directly, so VM-scoped Alert2 triggers alongside Alert1.',
        'C': 'Creating the managed disk inside RG1 logs an Administrative Create operation under RG1, triggering Alert1 in addition to Alert2.',
    },
    32: {
        'A': 'Storage account network rules block Microsoft.RecoveryServices unless "Allow Azure services on the trusted services list" is enabled — without that bypass, unmanaged disk backups always fail.',
        'B': 'Azure Backup has no automatic "during a backup" firewall bypass unless the Trusted Services exception is explicitly checked on the storage account.',
    },
    38: {
        'A': 'Incorrect because Microsoft Entra Global Administrator manages directory identity settings — it confers zero Azure Files data-plane RBAC permissions without explicit role assignment (e.g., Storage File Data SMB Share Reader).',
    },
    39: {
        'B': 'Setting 2 ("Restrict non-admin users from creating tenants") blocks creating separate Entra directories, not service principals within this tenant.',
        'C': 'Setting 3 controls whether users can create security groups, unrelated to app registrations/service principals.',
        'D': 'Setting 4 governs Guest user directory visibility, not standard user app registrations or admin center access.',
        'F': 'Setting 6 only toggles the "Stay signed in?" prompt on the sign-in page.',
    },
    41: {
        'A': 'Incorrect because a Service SAS token is HMAC-signed with the storage account key; disabling "Allow storage account key access" invalidates every Service SAS regardless of its permissions.',
    },
    42: {
        'A': 'Incorrect because an Account SAS is signed with the storage account key; disabling key access invalidates Account SAS access to share1 as well.',
    },
    44: {
        'A': 'Starts at 2 instances, then scales out 3 times (at 15m, 20m, and 25m) to reach 5 instances.',
        'B': '3 is only reached after the first scale-out at 15 minutes; two more occur at 20m and 25m.',
        'C': '4 is reached at 20 minutes; because cooldown is 5 min and the sliding 15-min memory average stays at 80%, a 3rd scale-out fires at 25 minutes bringing instances to max 5.',
    },
    46: {
        'A': 'Incorrect because deploy.json explicitly sets "location": "[resourceGroup().location]", so resources inherit RG1\'s Central US region and ignore the unused westus default parameter.',
    },
    53: {
        'B': 'Incorrect because Basic SKU Azure Bastion fully supports browser-based Azure Portal RDP and SSH across directly peered VNets (VNet1 -> VNet2); only native clients require Standard SKU.',
    },
    55: {
        'A': 'Azure Container Registry Admin User never uses "root" — the username equals the registry name (ShireenReg1).',
        'B': 'Azure Container Registry Admin User never uses "admin" — the username equals the registry name (ShireenReg1).',
        'C': 'Azure Container Registry Admin User never uses "administrator" — the username equals the registry name (ShireenReg1).',
    },
    56: {
        'A': 'Incorrect because Reader grants control-plane metadata only (zero data-plane read rights), and enabling public blob access at the account level does not automatically expose container1 blobs unless container1 itself is explicitly set to public anonymous access.',
    },
    65: {
        'A': 'VNet1 (/23 = 512 IPs) already has Subnet1 (/24 = 256 IPs), leaving only a /24 free — too small for a new /23 subnet.',
        'B': 'VNet2 (/16 = 65,536 IPs) is 100% consumed by Subnet21 (/17) + Subnet22 (/17), leaving 0 free IPs.',
        'D': 'Neither VNet1 nor VNet2 has space for a new /23 subnet.',
        'E': 'VNet2 is completely full (two /17 subnets exhaust its /16 address space).',
        'F': 'Only VNet3 has room for a new /23 subnet; VNet1 only has a /24 left and VNet2 has 0 IPs left.',
    },
    66: {
        'A': '/16 is larger than necessary; the requirement explicitly asks for the smallest supported subnet (/23 for Consumption ACA).',
        'C': '/24 (256 IPs) is too small for a Consumption Container Apps Environment (requires /23 = 512 IPs).',
        'D': '/26 (64 IPs) is far too small for a Consumption Container Apps Environment (note: modern Workload Profiles minimum is /27, still not /26, and AZ-104 tests /23).',
        'E': '/28 (16 IPs) cannot meet the /23 (or even Workload Profiles /27) Container Apps Environment minimum.',
    },
    67: {
        'B': 'Incorrect because Priority 200 Block_All_Other_443 blocks the Load Balancer TCP 443 health probe before default Priority 65001; deleting Priority 200 unblocks health probes and restores traffic to 131.107.100.50.',
    },
    71: {
        'A': 'IP2 uses Basic SKU and Dynamic assignment, neither of which works with a Standard Load Balancer.',
        'C': 'IP1 uses the Basic SKU, which cannot be attached to a Standard Load Balancer (only Standard Static IP3 works).',
        'D': 'Both IP1 and IP2 use the Basic SKU and are incompatible with Standard Load Balancer.',
    },
}


def parse_clean_question(qnum):
    q = EXAM6_MAP[qnum]
    lines = q['raw_body'].splitlines()
    first_marker_idx = next((idx for idx, l in enumerate(lines) if l.strip() in MARKERS), None)
    assert first_marker_idx is not None, f"No marker in Q{qnum}"

    prompt_end_idx = None
    for idx in range(first_marker_idx - 1, -1, -1):
        s = lines[idx].strip()
        if not s:
            continue
        if (s.endswith('?') or s.endswith('”') or s.endswith('"') or s.endswith(':') or 'Code Segment' in s):
            prompt_end_idx = idx
            break
    assert prompt_end_idx is not None, f"Could not find prompt end in Q{qnum}"

    scenario = '\n'.join(lines[:prompt_end_idx + 1]).strip()
    opt_lines = lines[prompt_end_idx + 1:]

    options_raw = []
    pending_marker = None
    for l in opt_lines:
        s = l.strip()
        if not s:
            continue
        if s in MARKERS:
            pending_marker = s
        else:
            is_correct = pending_marker in ('Correct answer', 'Correct selection', 'Your selection is correct')
            options_raw.append({'text': s, 'is_correct': is_correct})
            pending_marker = None

    assert len(options_raw) >= 2, f"Too few options in Q{qnum}"
    letters = ['A', 'B', 'C', 'D', 'E', 'F', 'G']
    options = []
    correct_ids = []
    for i, o in enumerate(options_raw):
        oid = letters[i]
        options.append({'id': oid, 'text': o['text']})
        if o['is_correct']:
            correct_ids.append(oid)

    if qnum in MULTI_SELECT_QIDS:
        assert len(correct_ids) == 2, f"Expected 2 correct in Q{qnum}, got {correct_ids}"
        return scenario, options, correct_ids, 'multiple'
    else:
        assert len(correct_ids) == 1, f"Expected 1 correct in Q{qnum}, got {correct_ids}"
        return scenario, options, correct_ids[0], 'single'


def format_json_and_ps(qnum, scenario):
    if qnum == 46:
        lines = scenario.splitlines()
        start_i = next((i for i, l in enumerate(lines) if l.strip().startswith('{')), None)
        end_i = next((i for i, l in enumerate(lines) if start_i is not None and i > start_i and l.strip() == '}'), None)
        if start_i is not None and end_i is not None:
            json_block = '\n'.join(lines[start_i:end_i + 1])
            scenario = '\n'.join(lines[:start_i]) + f"\n\n```json\n{json_block}\n```\n\n" + '\n'.join(lines[end_i + 1:])
        # Wrap PowerShell commands cleanly
        scenario = scenario.replace(
            'New-AZResourceGroup -Name RG1 -Location “centralus”\n\nNew-AZResourceGroupDeployment -ResourceGroupName RG1 -TemplateFile “deploy.json”',
            '<div style="margin:0.75rem 0;"><pre style="background:#0f172a;color:#e2e8f0;padding:0.85rem;border-radius:6px;overflow-x:auto;font-size:0.8rem;margin:0;"><code>New-AZResourceGroup -Name RG1 -Location "centralus"\nNew-AZResourceGroupDeployment -ResourceGroupName RG1 -TemplateFile "deploy.json"</code></pre></div>'
        )
    return scenario


def enrich_scenario(qnum, scenario):
    scenario = format_json_and_ps(qnum, scenario)

    if qnum in (9, 10):
        exhibit = (
            "<table><thead><tr><th>Storage Account Setting (<code>adatum22</code>)</th><th>Configured Value (Exhibit Summary)</th></tr></thead><tbody>"
            "<tr><td><strong>Performance / Kind</strong></td><td>Standard / StorageV2</td></tr>"
            "<tr><td><strong>Network connectivity</strong></td><td>Public endpoint (all networks)</td></tr>"
            "<tr><td><strong>Default routing tier</strong></td><td><strong>Microsoft network routing</strong></td></tr>"
            "<tr><td><strong>Encryption type</strong></td><td>Microsoft-managed keys (MMK)</td></tr>"
            "<tr><td><strong>Enable infrastructure encryption</strong></td><td>Disabled (configured at creation)</td></tr>"
            "</tbody></table>"
        )
        scenario = scenario.replace("configuration shown below.", f"configuration shown below:\n{exhibit}")

    elif qnum == 32:
        exhibit = (
            "<table><thead><tr><th>Storage Account Firewall Exhibit</th><th>Configured Value</th></tr></thead><tbody>"
            "<tr><td><strong>Public network access</strong></td><td>Enabled from selected virtual networks and IP addresses</td></tr>"
            "<tr><td><strong>Virtual networks</strong></td><td><code>VNet1</code> (<code>10.2.0.0/16</code>) &rarr; Subnet <code>Prod</code> (<code>10.2.0.0/24</code>, Service Endpoint Enabled)</td></tr>"
            "<tr><td><strong>Firewall IP ranges</strong></td><td>None</td></tr>"
            "<tr><td><strong>Exceptions (Trusted Microsoft Services)</strong></td><td><strong>Unchecked / Disabled</strong></td></tr>"
            "<tr><td><strong>Network routing preference</strong></td><td>Microsoft network routing (No private endpoints)</td></tr>"
            "</tbody></table>"
        )
        scenario = scenario.replace("as shown below.", f"as shown below:\n{exhibit}")

    elif qnum in (41, 42):
        acct_table = (
            "<table><thead><tr><th><code>contoso2024</code> Account Setting</th><th>Configured Value</th></tr></thead><tbody>"
            "<tr><td><strong>Account kind / Performance</strong></td><td>StorageV2 / Standard</td></tr>"
            "<tr><td><strong>Secure transfer required</strong></td><td>Enabled</td></tr>"
            "<tr><td><strong>Allow storage account key access</strong></td><td><strong>Disabled</strong></td></tr>"
            "<tr><td><strong>Minimum TLS version</strong></td><td>Version 1.2</td></tr>"
            "</tbody></table>"
        )
        users_table = (
            "<table><thead><tr><th>User</th><th>SAS Type</th><th>Target Resource</th></tr></thead><tbody>"
            "<tr><td><strong>User1</strong></td><td>User Delegation SAS (Entra-signed)</td><td><code>cont1</code> (Blob container)</td></tr>"
            "<tr><td><strong>User2</strong></td><td>Service SAS (Account-key signed)</td><td><code>cont1</code> (Blob container)</td></tr>"
            "<tr><td><strong>User3</strong></td><td>Account SAS (Account-key signed)</td><td><code>share1</code> (Azure File share)</td></tr>"
            "</tbody></table>"
        )
        scenario = scenario.replace("settings shown below.", f"settings shown below:\n{acct_table}")
        scenario = scenario.replace("for contoso2024:", f"for contoso2024:\n{users_table}")

    elif qnum == 43:
        exhibit = (
            "<table><thead><tr><th>Resource</th><th>Configuration (Exhibit Summary)</th></tr></thead><tbody>"
            "<tr><td><strong>VNet1</strong></td><td>Virtual Network containing 10 Virtual Machines + <code>AzureBastionSubnet</code></td></tr>"
            "<tr><td><strong>Bastion1</strong></td><td>Azure Bastion &mdash; <strong>Basic SKU</strong> (Fixed 2 instances; host scaling disabled)</td></tr>"
            "</tbody></table>"
        )
        scenario = scenario.replace("following resources:", f"following resources:\n{exhibit}")

    elif qnum == 44:
        exhibit = (
            "<table><thead><tr><th>App1 Autoscale Rule Parameter</th><th>Configured Value (Exhibit Summary)</th></tr></thead><tbody>"
            "<tr><td><strong>Metric / Threshold</strong></td><td>Average Memory Percentage &gt; <strong>70%</strong> (1-min time grain)</td></tr>"
            "<tr><td><strong>Duration (Time Window)</strong></td><td><strong>15 minutes</strong></td></tr>"
            "<tr><td><strong>Action</strong></td><td>Increase instance count by <strong>1</strong></td></tr>"
            "<tr><td><strong>Cooldown period</strong></td><td><strong>5 minutes</strong></td></tr>"
            "<tr><td><strong>Instance limits</strong></td><td>Starting/Current: <strong>2</strong> &bull; Maximum: <strong>5</strong></td></tr>"
            "</tbody></table>"
        )
        scenario = scenario.replace("as shown below.", f"as shown below:\n{exhibit}")

    elif qnum == 51:
        exhibit = (
            "<table><thead><tr><th>Principal</th><th>Role Assigned</th><th>Scope</th></tr></thead><tbody>"
            "<tr><td><strong>User1</strong></td><td><code>Reader</code> (Management plane)</td><td>Resource Group (inherited to <code>storageacct1234</code>)</td></tr>"
            "<tr><td><strong>User1</strong></td><td><code>Storage Blob Data Contributor</code> (Data plane)</td><td><code>storageacct1234</code> (Storage account)</td></tr>"
            "</tbody></table>"
        )
        scenario = scenario.replace("role assignments shown below.", f"role assignments shown below:\n{exhibit}")

    elif qnum == 53:
        vnet_tbl = (
            "<table><thead><tr><th>Virtual Network</th><th>Peering / Resources</th></tr></thead><tbody>"
            "<tr><td><strong>VNet1</strong></td><td>Peered with <code>VNet2</code> &bull; Hosts <code>Bastion1</code> (<strong>Basic SKU</strong>) &amp; <code>VM1</code></td></tr>"
            "<tr><td><strong>VNet2</strong></td><td>Peered with <code>VNet1</code> &bull; Hosts <code>VM2</code> (<strong>Linux VM</strong>, private IP only)</td></tr>"
            "<tr><td><strong>VNet3</strong></td><td>Not peered with VNet1 &bull; Hosts <code>VM3</code> (private IP only)</td></tr>"
            "</tbody></table>"
        )
        scenario = scenario.replace("following virtual networks:", f"following virtual networks:\n{vnet_tbl}")

    elif qnum in (65, 66):
        vnet_tbl = (
            "<table><thead><tr><th>Virtual Network</th><th>Total Address Space</th><th>Existing Subnets</th></tr></thead><tbody>"
            "<tr><td><strong>VNet1</strong></td><td><code>10.1.128.0/23</code> (512 IPs)</td><td><code>Subnet1</code>: <code>10.1.128.0/24</code> (256 IPs used &rArr; 256 left)</td></tr>"
            "<tr><td><strong>VNet2</strong></td><td><code>192.168.0.0/16</code> (65,536 IPs)</td><td><code>Subnet21</code>: <code>/17</code> + <code>Subnet22</code>: <code>/17</code> (100% full!)</td></tr>"
            "<tr><td><strong>VNet3</strong></td><td><code>172.16.0.0/16</code> (65,536 IPs)</td><td><code>Subnet3</code>: <code>172.16.1.0/24</code> (256 IPs used &rArr; 65,280 left)</td></tr>"
            "</tbody></table>"
        )
        scenario = scenario.replace("following virtual networks:", f"following virtual networks:\n{vnet_tbl}")

    elif qnum == 67:
        nsg_tbl = (
            "<table><thead><tr><th>Priority</th><th>Rule Name</th><th>Source</th><th>Destination / Port</th><th>Action</th></tr></thead><tbody>"
            "<tr><td><code>100</code></td><td>Allow_Client</td><td><code>131.107.100.50</code></td><td>Any / TCP 443</td><td><strong>Allow</strong></td></tr>"
            "<tr style=\"background:#fef2f2;\"><td><code>200</code></td><td><code>Block_All_Other_443</code></td><td>Any</td><td>Any / TCP 443</td><td><strong>Deny</strong></td></tr>"
            "<tr><td><code>65001</code> (Default)</td><td><code>AllowAzureLoadBalancerInBound</code></td><td><code>AzureLoadBalancer</code></td><td>Any / Any</td><td><strong>Allow</strong></td></tr>"
            "</tbody></table>"
        )
        scenario = scenario.replace("shown in the exhibit.", f"shown in the exhibit:\n{nsg_tbl}")

    elif qnum == 71:
        ip_tbl = (
            "<table><thead><tr><th>Public IP Name</th><th>IP Version</th><th>SKU</th><th>Assignment</th><th>Tier / Zone</th></tr></thead><tbody>"
            "<tr><td><strong>IP1</strong></td><td>IPv4</td><td><strong>Basic</strong></td><td>Static</td><td>Regional</td></tr>"
            "<tr><td><strong>IP2</strong></td><td>IPv4</td><td><strong>Basic</strong></td><td><strong>Dynamic</strong></td><td>Regional</td></tr>"
            "<tr style=\"background:#f0fdf4;\"><td><strong>IP3</strong></td><td><strong>IPv6</strong></td><td><strong>Standard</strong></td><td><strong>Static</strong></td><td>Zone-redundant</td></tr>"
            "</tbody></table>"
        )
        scenario = scenario.replace("following table.", f"following table:\n{ip_tbl}")

    return scenario.strip()


def clean_shireen_exp(qnum):
    exp = EXAM6_MAP[qnum]['raw_explanation']
    exp = re.sub(r'\n*Reference\(s\.?\):.*', '', exp, flags=re.S).strip()
    return exp


def extract_ms_learn_url(qnum):
    meta = META[qnum]
    if 'url_override' in meta:
        return meta['url_override']
    for r in EXAM6_MAP[qnum]['references']:
        if 'learn.microsoft.com' in r or 'docs.microsoft.com' in r:
            return r
    return 'https://learn.microsoft.com/en-us/azure/'


def build_distractors(qnum, options, correct_ans, q_type, shireen_exp):
    correct_set = set(correct_ans) if q_type == 'multiple' else {correct_ans}
    sentences = [s.strip() for s in re.split(r'\n+|(?<=[.!?])\s+(?=[A-Z0-9-])', shireen_exp) if 'is incorrect' in s]
    custom_map = CUSTOM_DISTRACTORS.get(qnum, {})
    distractors = {}
    for opt in options:
        oid = opt['id']
        if oid in correct_set:
            continue
        if oid in custom_map:
            distractors[oid] = custom_map[oid]
            continue
        text = opt['text'].rstrip('.')
        matched = None
        for s in sentences:
            if text[:min(len(text), 22)].lower() in s.lower():
                matched = s
                break
        if not matched:
            raise ValueError(f"Missing distractor explanation for Q{qnum} option {oid}: {text}")
        distractors[oid] = matched
    return distractors


def build_js_exam():
    items = []
    for idx, qnum in enumerate(MISSED_QIDS):
        qid = f"e6err-{idx+1:02d}"
        scenario, options, correct_ans, q_type = parse_clean_question(qnum)
        scenario = enrich_scenario(qnum, scenario)
        meta = META[qnum]
        shireen_exp = clean_shireen_exp(qnum)
        distractors = build_distractors(qnum, options, correct_ans, q_type, shireen_exp)
        ms_url = extract_ms_learn_url(qnum)
        domain_name, domain_code = meta['domain_override']

        if q_type == 'multiple':
            verdict = f"Options {', '.join(correct_ans)} are correct. {meta['takeaway']}"
        elif len(options) == 2 and options[0]['text'] in ('True', 'False'):
            ans_word = [o['text'] for o in options if o['id'] == correct_ans][0]
            verdict = f"The statement is {ans_word}. {meta['takeaway']}"
        elif len(options) == 2 and options[0]['text'] in ('Yes', 'No'):
            ans_word = [o['text'] for o in options if o['id'] == correct_ans][0]
            verdict = f"The answer is {ans_word}. {meta['takeaway']}"
        else:
            ans_word = [o['text'] for o in options if o['id'] == correct_ans][0]
            verdict = f"Option {correct_ans} (\"{ans_word}\") is correct. {meta['takeaway']}"

        deep_dive_html = DEEP_DIVES[meta['deep_dive']]
        core_mechanic_html = f"""
<div style="font-size:0.9rem;line-height:1.6;">
  <p><strong>🎯 Core Platform Rule &amp; Architectural Boundary:</strong><br>{html.escape(meta['core_rule'])}</p>
  <div style="margin:0.75rem 0;padding:0.75rem;background:rgba(239,68,68,0.08);border-left:3px solid #ef4444;border-radius:4px;">
    <strong>⚠️ Candidate Trap:</strong><br>{html.escape(meta['trap'])}
  </div>
  {deep_dive_html}
  <div style="margin-top:0.75rem;">
    <strong>🔍 Shireen Khan Technical Breakdown:</strong><br>{html.escape(shireen_exp).replace(chr(10), '<br>')}
  </div>
</div>
""".strip()

        items.append({
            'id': qid,
            'examNumber': 6,
            'originalExam': 6,
            'originalQid': qnum,
            'domain': domain_name,
            'domainCode': domain_code,
            'topic': f"[Exam #6 - Q{qnum:02d}] {meta['title']}",
            'scenario': scenario,
            'questionType': q_type,
            'options': options,
            'correctAnswer': correct_ans,
            'explanation': {
                'verdict': verdict,
                'triggerConstraints': f"Practice Test #6 - Q{qnum:02d} | {domain_name}",
                'flawedMentalModel': meta['trap'],
                'coreMechanic': core_mechanic_html,
                'distractors': distractors,
                'heuristic': meta['takeaway'],
                'msLearnUrl': ms_url,
            }
        })

    out_js = '/home/actual/projects/az-104/exam_questions_errors_6.js'
    with open(out_js, 'w', encoding='utf-8') as f:
        f.write("// AZ-104 Master Error Gauntlet — Practice Test #6 (26 Missed Questions of 82)\n")
        f.write("// Reconstructed exhibits, corrected MS Learn links & domains, deep-dives, and tailored distractors.\n\n")
        f.write("window.AZ104_EXAM_ERRORS_6 = ")
        json.dump(items, f, indent=2, ensure_ascii=False)
        f.write(";\n")
    print(f"Generated {out_js} ({len(items)} questions, {os.path.getsize(out_js)/1024:.1f} KB)")
    return items


def build_master_guides(items):
    md_lines = [
        "# AZ-104 Practice Test #6 — Master Error Guide & Verified Reference Notes (26 Missed Questions)",
        "",
        "**Score:** 56 / 82 (68.3%)  ",
        "**Launch Interactive Error Exam:** Open `exam_simulator.html?exam=errors6&mode=practice`",
        "",
        "---",
        "",
        "## Corrections Applied vs. Raw Udemy Dump",
        "1. **Q1 Broken Link Fixed:** Shireen linked Azure Storage Encryption Scopes instead of **Backup Multi-User Authorization (Resource Guard)** (`learn.microsoft.com/en-us/azure/backup/backup-azure-sec-mua-configure`).",
        "2. **Q65 Third-Party Calc Link Fixed:** Replaced `ipaddressguide.com` / `calculator.net` with official Azure Container Apps VNet doc + explained **Consumption (`/23` = 512 IPs)** vs **2026 Workload Profiles (`/27` = 32 IPs)**.",
        "3. **Udemy Domain Mislabels Fixed:** Reclassified **Q3** (Co-admin → Identity/Governance), **Q8/Q51/Q56** (File/Blob IAM → Storage), **Q20/Q22** (App Service VNet/ASE → Networking), **Q32** (Backup Firewall → Networking), **Q55** (ACR → Compute), **Q71** (Standard LB IP → Networking).",
        "4. **12 Missing Exhibits Reconstructed cleanly:** `Q9/Q10` (`adatum22`), `Q32`, `Q41/Q42` (`contoso2024` SAS users), `Q43` (`Bastion1`), `Q44` (`App1` 15m/5m autoscale), `Q51` (`storageacct1234` RBAC), `Q53` (`Bastion1` + VNet1/2/3), `Q65/Q66` (VNet CIDR capacity), `Q67` (`Block_All_Other_443`), `Q71` (`IP1/2/3`).",
        "",
        "---",
        "",
        "## All 26 Missed Questions — Verdict & Explanation Index",
        "",
    ]
    for it in items:
        corr_str = ', '.join(it['correctAnswer']) if isinstance(it['correctAnswer'], list) else it['correctAnswer']
        corr_texts = [o['text'] for o in it['options'] if o['id'] in (it['correctAnswer'] if isinstance(it['correctAnswer'], list) else [it['correctAnswer']])]
        md_lines.extend([
            f"### {it['topic']} (`{it['domain']}`)",
            f"- **Correct Answer:** **{corr_str}** — {' ; '.join(corr_texts)}",
            f"- **Candidate Trap:** {it['explanation']['flawedMentalModel']}",
            f"- **Golden Rule:** {it['explanation']['heuristic']}",
            f"- **Shireen Breakdown:** {clean_shireen_exp(it['originalQid']).replace(chr(10), ' ')}",
            f"- **Reference:** {it['explanation']['msLearnUrl']}",
            "",
        ])

    out_md = '/home/actual/projects/az-104/exam6_master_error_guide.md'
    with open(out_md, 'w', encoding='utf-8') as f:
        f.write('\n'.join(md_lines))
    print(f"Generated {out_md}")

    deep_dive_sections = [
        ("1. Backup Security: Resource Guard (MUA) & Unmanaged Disk Firewall", DEEP_DIVES['mau_backup_firewall']),
        ("2. Networking Edge Cases: Firewall Public IPs, Standard LB IPv6, Health Probes & Bastion", DEEP_DIVES['public_ips_lb_fw']),
        ("3. Identity, RBAC Plane Separation, Co-Admin Scope & ARM Location Expression", DEEP_DIVES['rbac_governance_entra']),
        ("4. Storage Routing Preference, Post-Creation Encryption & Disabled Key Access vs SAS", DEEP_DIVES['storage_security_sas_routing']),
        ("5. App Service VNet/ASE, Autoscale Sliding Cooldown, Container Apps Subnet & ACR Admin", DEEP_DIVES['appservice_aca_compute']),
        ("6. Monitoring: Activity Log Admin Scope & Log Analytics Workspace Alert Target", DEEP_DIVES['monitor_alerts_logs']),
    ]

    def render_guide_scenario(s):
        s = re.sub(
            r'```(?:json|powershell)?\n([\s\S]*?)```',
            lambda m: f'<pre style="background:#0f172a;color:#e2e8f0;padding:0.85rem;border-radius:6px;overflow-x:auto;font-size:0.78rem;margin:0.5rem 0;"><code>{html.escape(m.group(1).strip())}</code></pre>',
            s
        )
        return re.sub(r'\*\*([^*]+)\*\*', r'<strong>\1</strong>', s)

    q_cards_html = []
    for it in items:
        corr_ids = it['correctAnswer'] if isinstance(it['correctAnswer'], list) else [it['correctAnswer']]
        corr_texts = ' | '.join([f"<code>{o['id']}</code> {html.escape(o['text'])}" for o in it['options'] if o['id'] in corr_ids])
        q_cards_html.append(f"""
        <article style="background:#fff;border:1px solid #e2e8f0;border-radius:10px;padding:1.15rem;margin-bottom:1rem;box-shadow:0 1px 3px rgba(0,0,0,0.04);">
          <div style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:0.5rem;margin-bottom:0.5rem;">
            <strong style="font-size:1rem;color:#0f172a;">{html.escape(it['topic'])}</strong>
            <span style="font-size:0.75rem;font-weight:700;padding:0.2rem 0.55rem;border-radius:999px;background:#e0e7ff;color:#3730a3;">{html.escape(it['domain'])}</span>
          </div>
          <div style="background:#f8fafc;border-left:3px solid #94a3b8;padding:0.65rem 0.85rem;font-size:0.84rem;color:#334155;margin-bottom:0.65rem;white-space:pre-line;">{render_guide_scenario(it['scenario'])}</div>
          <div style="padding:0.55rem 0.8rem;background:#ecfdf5;border:1px solid #a7f3d0;border-radius:6px;font-size:0.85rem;color:#065f46;margin-bottom:0.55rem;">
            <strong>✅ Correct Answer:</strong> {corr_texts}
          </div>
          <div style="padding:0.55rem 0.8rem;background:#fef2f2;border:1px solid #fecaca;border-radius:6px;font-size:0.82rem;color:#991b1b;margin-bottom:0.55rem;">
            <strong>⚠️ Trap:</strong> {html.escape(it['explanation']['flawedMentalModel'])}<br>
            <strong>💡 Rule:</strong> {html.escape(it['explanation']['heuristic'])}
          </div>
          <details style="font-size:0.82rem;color:#334155;margin-top:0.4rem;">
            <summary style="cursor:pointer;font-weight:700;color:#4f46e5;">🔍 View Shireen Khan Explanation &amp; Verified MS Learn Link</summary>
            <div style="margin-top:0.45rem;padding:0.65rem;background:#f8fafc;border-radius:6px;line-height:1.5;">
              {html.escape(clean_shireen_exp(it['originalQid'])).replace(chr(10), '<br>')}
              <div style="margin-top:0.45rem;"><a href="{html.escape(it['explanation']['msLearnUrl'])}" target="_blank" style="color:#2563eb;font-weight:700;">📖 Microsoft Learn Reference ↗</a></div>
            </div>
          </details>
        </article>
        """)

    guide_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>AZ-104 Exam #6 Master Error Guide (26 Missed + Verified Limits)</title>
  <style>
    * {{ box-sizing: border-box; }}
    html, body {{ max-width: 100%; overflow-x: hidden; }}
    body {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; background: #f8fafc; color: #0f172a; margin: 0; padding: 1.5rem; line-height: 1.55; }}
    .wrap {{ max-width: 1080px; margin: 0 auto; width: 100%; }}
    .hero {{ background: linear-gradient(135deg, #0f172a, #1e293b); color: #fff; padding: 1.75rem; border-radius: 12px; margin-bottom: 1.25rem; }}
    .nav-row {{ display: flex; flex-wrap: wrap; gap: 0.5rem; margin-top: 1rem; }}
    .btn {{ display: inline-block; padding: 0.55rem 0.95rem; border-radius: 8px; text-decoration: none; font-weight: 700; font-size: 0.85rem; }}
    .btn-red {{ background: #dc2626; color: #fff; }}
    .btn-light {{ background: #fff; color: #0f172a; }}
    .card {{ background: #fff; border: 1px solid #e2e8f0; border-radius: 10px; padding: 1.25rem; margin-bottom: 1.15rem; overflow-wrap: anywhere; word-break: break-word; }}
    code {{ background: #f1f5f9; padding: 0.1rem 0.32rem; border-radius: 4px; font-size: 0.82em; overflow-wrap: anywhere; word-break: break-word; }}
    pre {{ max-width: 100%; overflow-x: auto; white-space: pre-wrap; word-break: break-word; }}
    table {{ display: block; width: 100%; max-width: 100%; overflow-x: auto; -webkit-overflow-scrolling: touch; border-collapse: collapse; margin: 0.5rem 0; }}
    th, td {{ padding: 0.45rem 0.6rem; border: 1px solid #e2e8f0; text-align: left; font-size: 0.8rem; }}
    th {{ background: #f8fafc; }}
    @media (max-width: 768px) {{
      body {{ padding: 0.65rem; }}
      .hero {{ padding: 1.1rem; }}
      .card {{ padding: 0.9rem; }}
    }}
  </style>
</head>
<body>
  <div class="wrap">
    <header class="hero">
      <div style="font-size:0.8rem;color:#93c5fd;font-weight:700;text-transform:uppercase;letter-spacing:0.06em;">Practice Test #6 &bull; 56/82 (68.3%)</div>
      <h1 style="margin:0.35rem 0 0.5rem;font-size:1.65rem;">AZ-104 Exam #6 Master Error Guide &amp; Verified Notes</h1>
      <p style="margin:0;color:#cbd5e1;font-size:0.9rem;">All 26 incorrect questions with reconstructed exhibits, fixed Udemy links &amp; domain tags, 2026 Azure updates, and Shireen explanations.</p>
      <div class="nav-row">
        <a class="btn btn-red" href="exam_simulator.html?exam=errors6&mode=practice">🎯 Launch Practice Exam #6 Errors (26Q Interactive)</a>
        <a class="btn btn-light" href="index.html">🏠 Back to Study Hub</a>
      </div>
    </header>

    <h2 style="margin:1.5rem 0 0.75rem;">📚 Exam #6 Deep-Dive Master Reference Modules</h2>
    {''.join([f'<section class="card"><h3 style="margin-top:0;font-size:1.05rem;">{html.escape(title)}</h3>{body}</section>' for title, body in deep_dive_sections])}

    <h2 style="margin:1.75rem 0 0.75rem;">🧩 All 26 Missed Questions — Full Exhibit &amp; Shireen Dissection</h2>
    {''.join(q_cards_html)}
  </div>
</body>
</html>
"""
    out_html = '/home/actual/projects/az-104/exam6_master_error_guide.html'
    with open(out_html, 'w', encoding='utf-8') as f:
        f.write(guide_html)
    print(f"Generated {out_html}")


if __name__ == '__main__':
    items = build_js_exam()
    build_master_guides(items)
