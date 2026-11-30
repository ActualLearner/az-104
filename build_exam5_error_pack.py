import json, re, html, os

with open('/home/actual/projects/az-104/parsed_exam5_questions.json', 'r', encoding='utf-8') as f:
    raw_exam5 = json.load(f)

EXAM5_MAP = {q['qnum']: q for q in raw_exam5}
MISSED_QIDS = [4, 6, 7, 8, 9, 12, 14, 17, 18, 29, 30, 36, 42, 43, 47, 51, 55, 61, 63, 68, 72, 73, 78, 81, 82, 88]

# Multi-select questions in missed list: Q7 (2), Q81 (2), Q82 (2)
MULTI_SELECT_QIDS = {7, 81, 82}

MARKERS = {
    'Correct answer',
    'Your answer is incorrect',
    'Correct selection',
    'Your selection is correct',
    'Your selection is incorrect',
}

# Verified deep-dive HTML blocks attached to questions AND reused in Master Guide
DEEP_DIVES = {
    'custom_domain_dns': """
<div style="margin:0.85rem 0;padding:0.9rem;background:#eff6ff;border:1px solid #bfdbfe;border-radius:6px;">
  <strong style="color:#1e40af;font-size:0.92rem;">📌 Verified Deep-Dive: Azure App Service vs. Microsoft Entra ID DNS Verification</strong>
  <p style="margin:0.4rem 0;font-size:0.825rem;color:#1e3a8a;">
    <strong>Why MX confused you:</strong> You remembered <em>"TXT or MX"</em> from <strong>Microsoft Entra ID</strong> custom domain verification (used so users can sign in as <code>user@company.com</code>). <strong>Azure App Service NEVER uses MX</strong> — it exclusively requires an <code>asuid</code> <strong>TXT</strong> record to prove you own the domain (preventing subdomain takeover attacks), plus a routing record (<strong>CNAME</strong> for subdomains or <strong>A</strong> for root/apex domains).
  </p>
  <table style="width:100%;border-collapse:collapse;margin-top:0.5rem;font-size:0.8rem;background:#fff;">
    <thead>
      <tr style="background:#f8fafc;border-bottom:2px solid #cbd5e1;text-align:left;">
        <th style="padding:5px 8px;">Azure Service</th>
        <th style="padding:5px 8px;">Domain Ownership Record</th>
        <th style="padding:5px 8px;">Traffic Routing Record</th>
        <th style="padding:5px 8px;">Notes &amp; Edge Cases</th>
      </tr>
    </thead>
    <tbody>
      <tr style="border-bottom:1px solid #e2e8f0;">
        <td style="padding:5px 8px;"><strong>App Service (Subdomain)</strong><br>e.g. <code>www.bluerock.com</code></td>
        <td style="padding:5px 8px;"><strong>TXT</strong> named <code>asuid.www</code> (or <code>asuid</code>) = Verification ID</td>
        <td style="padding:5px 8px;"><strong>CNAME</strong> <code>www</code> &rarr; <code>&lt;app&gt;.azurewebsites.net</code></td>
        <td style="padding:5px 8px;">TXT is checked first to verify ownership before binding.</td>
      </tr>
      <tr style="border-bottom:1px solid #e2e8f0;">
        <td style="padding:5px 8px;"><strong>App Service (Root/Apex)</strong><br>e.g. <code>bluerock.com</code></td>
        <td style="padding:5px 8px;"><strong>TXT</strong> named <code>asuid</code> = Verification ID</td>
        <td style="padding:5px 8px;"><strong>A record</strong> <code>@</code> &rarr; App Service Inbound IP</td>
        <td style="padding:5px 8px;">DNS RFC forbids CNAME on root/apex unless DNS host supports CNAME flattening/ALIAS.</td>
      </tr>
      <tr style="background:#fefce8;">
        <td style="padding:5px 8px;"><strong>Microsoft Entra ID</strong><br>(Identity Tenant Domain)</td>
        <td style="padding:5px 8px;"><strong>TXT</strong> (<code>MS=ms123...</code>) <em>OR</em> <strong>MX</strong></td>
        <td style="padding:5px 8px;">N/A (not web routing)</td>
        <td style="padding:5px 8px;">Uses TXT or MX. Never uses <code>asuid</code>. Prefer TXT so live email routing isn't disrupted.</td>
      </tr>
    </tbody>
  </table>
  <div style="margin-top:0.5rem;font-size:0.79rem;color:#1e3a8a;">
    <strong>App Service Plan Limits Check (Q78):</strong> Free (<strong>F1</strong>) = ❌ 0 custom domains, no autoscale | Shared (<strong>D1</strong>) = ✅ Custom domain (Windows), no autoscale | Basic (<strong>B1–B3</strong>) = ✅ Custom domain, manual scale max <strong>3</strong> instances, NO autoscale | <strong>Standard (S1–S3)</strong> = ✅ Custom domain + Autoscale rules max <strong>10</strong> instances (fits max 8 instances at lowest autoscale cost!).
  </div>
</div>
""",
    'aci_architecture': """
<div style="margin:0.85rem 0;padding:0.9rem;background:#f0fdf4;border:1px solid #bbf7d0;border-radius:6px;">
  <strong style="color:#166534;font-size:0.92rem;">📌 Verified Deep-Dive: Azure Container Instances (ACI) vs. Container Apps vs. App Service</strong>
  <ul style="margin-left:1.25rem;font-size:0.81rem;color:#14532d;line-height:1.45;margin-top:0.35rem;">
    <li><strong>Three ACI <code>restartPolicy</code> Values (Container Group level):</strong>
      <ul>
        <li><code>Always</code> (Default): Restarts container even if it exits cleanly (exit code <code>0</code>). Best for web servers/APIs.</li>
        <li><code>OnFailure</code>: Restarts automatically <em>only</em> when the container process crashes/fails (non-zero exit code). Stops cleanly on exit code <code>0</code>. Best for batch jobs or monitored services where clean exit should stay stopped.</li>
        <li><code>Never</code>: Never restarts automatically on normal exit. Best for run-once tasks/migrations so you can inspect final logs.</li>
      </ul>
    </li>
    <li><strong>Why ACI Fails Autoscaling Questions (Q18):</strong> Azure Container Instances is a single-pod serverless container runner — it has <strong>NO built-in horizontal autoscaling</strong> on HTTP load or CPU metrics. You must scale manually/via Logic Apps/scripts.</li>
    <li><strong>Services WITH Built-in Container Autoscaling:</strong> <strong>Azure Container Apps</strong> (built on Kubernetes + KEDA, scales on HTTP/queues/CPU even down to 0) and <strong>Azure App Service</strong> (Standard S1+ autoscale rules up to 10 instances, Premium up to 30), plus AKS.</li>
  </ul>
</div>
""",
    'monitor_alerts_limits': """
<div style="margin:0.85rem 0;padding:0.9rem;background:#fef2f2;border:1px solid #fecaca;border-radius:6px;">
  <strong style="color:#991b1b;font-size:0.92rem;">📌 Verified Deep-Dive: Azure Monitor Alerts, Action Groups &amp; Service Limits</strong>
  <p style="margin:0.35rem 0;font-size:0.82rem;color:#7f1d1d;">
    <strong>Mental Model:</strong> <strong>Alert Rule</strong> evaluates telemetry &amp; flips <em>Alert Condition</em> (<code>Fired</code> / <code>Resolved</code>). <strong>Action Group</strong> defines <em>who &amp; how</em> to notify (Email/SMS/Voice/Push/Webhook/Runbook). <strong>Alert Processing Rules</strong> (formerly action rules) intercept fired alerts afterward to <em>suppress</em> notifications (maintenance windows) or dynamically <em>add</em> action groups across scopes/severities (<code>Sev0</code> Critical &rarr; <code>Sev4</code> Verbose).
  </p>
  <table style="width:100%;border-collapse:collapse;margin-top:0.45rem;font-size:0.79rem;background:#fff;">
    <thead>
      <tr style="background:#f8fafc;border-bottom:2px solid #fca5a5;text-align:left;">
        <th style="padding:4px 7px;">Channel / Resource</th>
        <th style="padding:4px 7px;">Hard Rate Limit (Production)</th>
        <th style="padding:4px 7px;">Action Group / Subscription Cap</th>
        <th style="padding:4px 7px;">1-Alert/Min Math (Q8 &amp; Q9)</th>
      </tr>
    </thead>
    <tbody>
      <tr style="border-bottom:1px solid #f1f5f9;">
        <td style="padding:4px 7px;"><strong>Email</strong></td>
        <td style="padding:4px 7px;">Max <strong>100 emails / hour</strong> per email address per region</td>
        <td style="padding:4px 7px;">1,000 email actions / AG (ARM role: 10/AG, 100/hr)</td>
        <td style="padding:4px 7px;">60 triggers/hr &le; 100 cap &rArr; <strong>60 emails sent</strong></td>
      </tr>
      <tr style="border-bottom:1px solid #f1f5f9;background:#fffbeb;">
        <td style="padding:4px 7px;"><strong>SMS</strong></td>
        <td style="padding:4px 7px;">Max <strong>1 SMS every 5 minutes</strong> per phone number (global across all subs!)</td>
        <td style="padding:4px 7px;">10 SMS actions / AG</td>
        <td style="padding:4px 7px;">60 min &divide; 5 min = <strong>12 SMS sent max</strong></td>
      </tr>
      <tr style="border-bottom:1px solid #f1f5f9;">
        <td style="padding:4px 7px;"><strong>Voice Call</strong></td>
        <td style="padding:4px 7px;">Max <strong>1 voice call every 5 minutes</strong> per phone number</td>
        <td style="padding:4px 7px;">10 voice actions / AG</td>
        <td style="padding:4px 7px;">60 min &divide; 5 min = <strong>12 calls max</strong></td>
      </tr>
      <tr style="border-bottom:1px solid #f1f5f9;">
        <td style="padding:4px 7px;"><strong>Azure App Push / Global</strong></td>
        <td style="padding:4px 7px;">100 notifications / 5 min per alert rule per region; 300 / min per sub per region</td>
        <td style="padding:4px 7px;">10 push actions / AG; Max <strong>5 Action Groups</strong> per alert rule</td>
        <td style="padding:4px 7px;">Test AG throttles: 2 emails/min, 1 SMS/min, 1 voice/min</td>
      </tr>
      <tr>
        <td style="padding:4px 7px;"><strong>Rule &amp; Retention Numbers</strong></td>
        <td colspan="3" style="padding:4px 7px;">
          Active Rules/Sub: <strong>5,000</strong> Metric, <strong>5,000</strong> Log Search (max <strong>100</strong> at 1-min freq), <strong>100</strong> Activity Log (hard cap), <strong>1,000</strong> Alert Processing Rules.<br>
          Retention: Platform Metrics = <strong>93 days</strong> (30d chart view); Fired Alert instances = <strong>30 days</strong>; Log Analytics default = <strong>30 days</strong> (<code>AzureActivity</code> = <strong>90 days</strong>), max interactive = <strong>730 days</strong> (2 yrs), max archive = <strong>12 yrs</strong>; Diagnostic Settings = max <strong>5</strong> per resource.
        </td>
      </tr>
    </tbody>
  </table>
  <div style="margin-top:0.45rem;font-size:0.79rem;color:#7f1d1d;">
    <strong>Alert State Rule (Q61):</strong> <em>User response</em> (<code>New</code>, <code>Acknowledged</code>, <code>Closed</code>) is completely independent of <em>Alert condition</em> (<code>Fired</code> / <code>Resolved</code>) and can be changed <strong>in ANY direction at any time</strong> — even from <code>Closed</code> back to <code>New</code> or <code>Acknowledged</code>!
  </div>
</div>
""",
    'network_watcher_ecosystem': """
<div style="margin:0.85rem 0;padding:0.9rem;background:#f5f3ff;border:1px solid #ddd6fe;border-radius:6px;">
  <strong style="color:#5b21b6;font-size:0.92rem;">📌 Verified Deep-Dive: Network Watcher, Traffic Analytics &amp; Azure Observability Map</strong>
  <table style="width:100%;border-collapse:collapse;margin-top:0.5rem;font-size:0.79rem;background:#fff;">
    <thead>
      <tr style="background:#f8fafc;border-bottom:2px solid #c4b5fd;text-align:left;">
        <th style="padding:4px 7px;">Tool / Service</th>
        <th style="padding:4px 7px;">Plain-English Purpose</th>
        <th style="padding:4px 7px;">Prerequisites &amp; Exact Limits</th>
      </tr>
    </thead>
    <tbody>
      <tr style="border-bottom:1px solid #f1f5f9;">
        <td style="padding:4px 7px;"><strong>Traffic Analytics</strong></td>
        <td style="padding:4px 7px;">Visualizes &amp; audits network flows (top talkers, geo map, open ports, blocked NSG traffic).</td>
        <td style="padding:4px 7px;">Must create: (1) <strong>Storage account</strong> (stores raw NSG/VNet flow logs) + (2) <strong>Log Analytics workspace</strong> (stores processed insights). Rolls up logs every ~1 hr (or 10 min fast).</td>
      </tr>
      <tr style="border-bottom:1px solid #f1f5f9;background:#fff1f2;">
        <td style="padding:4px 7px;"><strong>Connection Monitor</strong></td>
        <td style="padding:4px 7px;">Synthetic reachability probes measuring <strong>up/down status, RTT latency, packet loss</strong> between two endpoints continuously.</td>
        <td style="padding:4px 7px;">⚠️ <strong>Does NOT capture or inspect actual network traffic content/payloads!</strong> That is why Q36 ("observe all network traffic VM1 &rarr; VM2") is <strong>No</strong>.</td>
      </tr>
      <tr style="border-bottom:1px solid #f1f5f9;">
        <td style="padding:4px 7px;"><strong>Packet Capture</strong></td>
        <td style="padding:4px 7px;">Full deep packet capture (<code>.cap</code>) via VM extension on VM1/VM2 to inspect every packet/header.</td>
        <td style="padding:4px 7px;">Standard max duration = <strong>18,000 seconds (5 hours)</strong> &amp; default max 1 GB (up to 4 GB). Fits a 3-hour capture! Continuous capture uses ring buffer up to <strong>7 days</strong>.</td>
      </tr>
      <tr style="border-bottom:1px solid #f1f5f9;">
        <td style="padding:4px 7px;"><strong>Microsoft Sentinel</strong></td>
        <td style="padding:4px 7px;">Cloud-native <strong>SIEM &amp; SOAR</strong> (Security threat detection, hunting, incidents, playbooks) built on Log Analytics.</td>
        <td style="padding:4px 7px;">Security operations tool — NOT required to run Network Watcher Traffic Analytics!</td>
      </tr>
      <tr style="border-bottom:1px solid #f1f5f9;">
        <td style="padding:4px 7px;"><strong>Azure Monitor Workbooks</strong></td>
        <td style="padding:4px 7px;">Interactive visual dashboards/reports combining KQL queries, metrics, and text.</td>
        <td style="padding:4px 7px;">Visualization canvas ONLY — does not collect or store Traffic Analytics data itself.</td>
      </tr>
      <tr>
        <td style="padding:4px 7px;"><strong>Azure Automation Runbooks / Watchers</strong></td>
        <td style="padding:4px 7px;">Executes PowerShell/Python scripts on schedules, webhooks, alerts, or Hybrid Runbook Workers (remediation/auto-tasks).</td>
        <td style="padding:4px 7px;">Process automation engine (often triggered by Action Groups or Sentinel SOAR playbooks).</td>
      </tr>
    </tbody>
  </table>
</div>
""",
    'storage_redundancy_kinds': """
<div style="margin:0.85rem 0;padding:0.9rem;background:#fff7ed;border:1px solid #fed7aa;border-radius:6px;">
  <strong style="color:#9a3412;font-size:0.92rem;">📌 Verified Deep-Dive: Storage Redundancy, GPv1 Legacy Limits &amp; Account Kinds</strong>
  <table style="width:100%;border-collapse:collapse;margin-top:0.45rem;font-size:0.79rem;background:#fff;">
    <thead>
      <tr style="background:#f8fafc;border-bottom:2px solid #fdba74;text-align:left;">
        <th style="padding:4px 6px;">Redundancy</th>
        <th style="padding:4px 6px;">Copies</th>
        <th style="padding:4px 6px;">Placement</th>
        <th style="padding:4px 6px;">Durability</th>
      </tr>
    </thead>
    <tbody>
      <tr style="border-bottom:1px solid #f1f5f9;"><td style="padding:4px 6px;"><strong>LRS</strong></td><td style="padding:4px 6px;"><strong>3 copies</strong> (sync)</td><td style="padding:4px 6px;">1 Datacenter (3 fault/update domains) in Primary Region</td><td style="padding:4px 6px;">11 nines (<code>99.999999999%</code>)</td></tr>
      <tr style="border-bottom:1px solid #f1f5f9;"><td style="padding:4px 6px;"><strong>ZRS</strong></td><td style="padding:4px 6px;"><strong>3 copies</strong> (sync)</td><td style="padding:4px 6px;">3 distinct Availability Zones in Primary Region</td><td style="padding:4px 6px;">12 nines (<code>99.9999999999%</code>)</td></tr>
      <tr style="border-bottom:1px solid #f1f5f9;"><td style="padding:4px 6px;"><strong>GRS / RA-GRS</strong></td><td style="padding:4px 6px;"><strong>6 copies</strong> (3 sync + 3 async)</td><td style="padding:4px 6px;">LRS in Primary + LRS in paired Secondary Region (&gt;300 mi away)</td><td style="padding:4px 6px;">16 nines</td></tr>
      <tr><td style="padding:4px 6px;"><strong>GZRS / RA-GZRS</strong></td><td style="padding:4px 6px;"><strong>6 copies</strong> (3 sync + 3 async)</td><td style="padding:4px 6px;">ZRS across 3 AZs in Primary + LRS in paired Secondary Region</td><td style="padding:4px 6px;">16 nines</td></tr>
    </tbody>
  </table>
  <table style="width:100%;border-collapse:collapse;margin-top:0.55rem;font-size:0.78rem;background:#fff;">
    <thead>
      <tr style="background:#f8fafc;border-bottom:2px solid #fdba74;text-align:left;">
        <th style="padding:4px 6px;">Account Kind</th>
        <th style="padding:4px 6px;">Blobs?</th>
        <th style="padding:4px 6px;">Files?</th>
        <th style="padding:4px 6px;">Access Tiers?</th>
        <th style="padding:4px 6px;">Object Replication?</th>
      </tr>
    </thead>
    <tbody>
      <tr style="border-bottom:1px solid #f1f5f9;background:#fef2f2;"><td style="padding:4px 6px;"><strong>Storage (GPv1)</strong> [Legacy]</td><td>✅ Yes</td><td>✅ Yes</td><td>❌ <strong>NO!</strong> (No Hot/Cool/Archive!)</td><td>❌ No</td></tr>
      <tr style="border-bottom:1px solid #f1f5f9;background:#f0fdf4;"><td style="padding:4px 6px;"><strong>StorageV2 (GPv2)</strong></td><td>✅ Yes</td><td>✅ Yes</td><td>✅ Hot/Cool/Cold/Archive (Blobs)<br>Hot/Cool/TxOpt (Files)</td><td>✅ <strong>Yes</strong> (+ Versioning &amp; Change Feed)</td></tr>
      <tr style="border-bottom:1px solid #f1f5f9;"><td style="padding:4px 6px;"><strong>BlobStorage</strong> [Legacy]</td><td>✅ Block/Append</td><td>❌ No</td><td>✅ Hot/Cool/Cold/Archive</td><td>❌ <strong>No!</strong> (GPv2 or BlockBlobStorage only)</td></tr>
      <tr style="border-bottom:1px solid #f1f5f9;"><td style="padding:4px 6px;"><strong>BlockBlobStorage</strong> [Prem SSD]</td><td>✅ Block/Append</td><td>❌ No</td><td>❌ No Cool/Archive</td><td>✅ Yes (Block blobs)</td></tr>
      <tr><td style="padding:4px 6px;"><strong>FileStorage</strong> [Prem SSD]</td><td>❌ No</td><td>✅ Yes</td><td>❌ Premium provisioned only (no Cool)</td><td>❌ No</td></tr>
    </tbody>
  </table>
  <div style="margin-top:0.45rem;font-size:0.78rem;color:#9a3412;">
    <strong>Q47 Answer About Your <code>designs</code> Assumption:</strong> Bluerock's case study required creating a blob container <code>designs</code> (Cool tier) and a file share <code>teamshare</code> (Cool tier) — <strong>NOT</strong> forcing both into the same storage account! So Q47 asked which accounts <em>could</em> host <code>designs</code> alone (<code>acctB</code> StorageV2 + <code>acctC</code> BlobStorage), while Q48 asked which could host <code>teamshare</code> alone (<code>acctB</code> only).
  </div>
</div>
""",
    'storage_security_azcopy': """
<div style="margin:0.85rem 0;padding:0.9rem;background:#ecfeff;border:1px solid #a5f3fc;border-radius:6px;">
  <strong style="color:#155e75;font-size:0.92rem;">📌 Verified Deep-Dive: AzCopy Auth Matrix, Encryption Scopes &amp; AD DS Files RBAC</strong>
  <ul style="margin-left:1.25rem;font-size:0.81rem;color:#164e63;line-height:1.45;margin-top:0.35rem;">
    <li><strong>AzCopy v10 Service-to-Service Auth Rules (Q29 &amp; Q30):</strong>
      <ul>
        <li><strong>Blob &harr; Blob (same Entra tenant):</strong> Supports <strong>OAuth / Entra ID</strong> (<code>azcopy login</code>) OR <strong>SAS token</strong>.</li>
        <li><strong>Blob &rarr; Azure Files (Q29/Q30):</strong> You <strong>MUST use SAS tokens on BOTH source and destination</strong>! Why? Classic/AZ-104 AzCopy rule: OAuth cannot be used for Blob-to-File service-to-service transfers, and Azure Files share-level/account-level AzCopy operations require SAS (even modern AzCopy only supports Entra OAuth on Files for specific file/directory endpoints with Privileged roles, NOT container-to-share server copy across Blob &rarr; Files).</li>
        <li><strong>Never Storage Account Access Key:</strong> AzCopy does not use raw account keys cleanly in service-to-service URL auth and violates least privilege.</li>
        <li><strong>Bonus Trap:</strong> Copying <code>StorageV2</code> blobs to legacy <code>Storage (GPv1)</code> fails unless you add <code>--s2s-preserve-access-tier=false</code> because GPv1 has no access tiers!</li>
      </ul>
    </li>
    <li><strong>Encryption Scopes (Q42):</strong> Supported for <strong>Blob Containers and individual Blobs ONLY</strong> (including ADLS Gen2). ❌ NOT supported for Azure Files, Queues, or Tables!</li>
    <li><strong>Azure Files AD DS RBAC vs Computer Accounts (Q88):</strong> Azure RBAC roles like <code>Storage File Data SMB Share Reader</code> can ONLY be assigned to Entra ID principals (<strong>Users, Groups, Service Principals, Managed Identities</strong>). On-prem AD <strong>Computer accounts</strong> do NOT sync as Entra RBAC principals — use <strong>Default Share-Level Permission</strong> + Windows NTFS ACLs for computer accounts.</li>
  </ul>
</div>
""",
    'routing_udr_gateways': """
<div style="margin:0.85rem 0;padding:0.9rem;background:#eff6ff;border:1px solid #93c5fd;border-radius:6px;">
  <strong style="color:#1e3a8a;font-size:0.92rem;">📌 Verified First-Principles Masterclass: Route Tables (UDRs), Gateways, Peering &amp; On-Prem Connectivity</strong>
  <p style="margin:0.35rem 0;font-size:0.81rem;color:#1e3a8a;">
    <strong>1. Where Route Tables Attach (Q17):</strong> Route Tables link to <strong>SUBNETS ONLY</strong> — never VNets and never NICs! Every NIC inside that subnet inherits the subnet's Route Table (1 Route Table max per subnet; 1 Route Table can attach to multiple subnets in the same region/sub).
  </p>
  <p style="margin:0.3rem 0;font-size:0.81rem;color:#1e3a8a;">
    <strong>2. How Azure Picks a Route (Priority Order):</strong>
    (a) <strong>Longest Prefix Match</strong> wins first (e.g., <code>10.1.2.0/24</code> beats <code>10.1.0.0/16</code> beats <code>0.0.0.0/0</code>).
    (b) On an <strong>exact prefix tie</strong>: <strong>UDR (User-Defined Route) &gt; BGP route &gt; System Route</strong>.
    (c) Valid Next Hop types: <code>Virtual network</code>, <code>VNet gateway</code>, <code>Virtual appliance</code> (NVA private IP — requires IP Forwarding ON at the NVA NIC!), <code>Internet</code>, <code>None</code> (drops/blackholes traffic).
  </p>
  <table style="width:100%;border-collapse:collapse;margin-top:0.45rem;font-size:0.78rem;background:#fff;">
    <thead>
      <tr style="background:#f8fafc;border-bottom:2px solid #93c5fd;text-align:left;">
        <th style="padding:4px 6px;">Component</th>
        <th style="padding:4px 6px;">Verified Number Limits &amp; Hard Constraints</th>
      </tr>
    </thead>
    <tbody>
      <tr style="border-bottom:1px solid #f1f5f9;">
        <td style="padding:4px 6px;"><strong>Route Tables (UDRs)</strong></td>
        <td style="padding:4px 6px;">Standard: <strong>400 routes/table</strong> (up to <strong>1,000</strong> via AVNM); <strong>200 route tables</strong> per region/subscription baseline.</td>
      </tr>
      <tr style="border-bottom:1px solid #f1f5f9;">
        <td style="padding:4px 6px;"><strong><code>GatewaySubnet</code></strong></td>
        <td style="padding:4px 6px;">Exact required name! <strong>/27 or larger</strong> strongly recommended (/29 legacy Basic SKU only &mdash; breaks zone-redundant/AZ &amp; ER+VPN coexistence). <strong>NO NSG allowed</strong> on GatewaySubnet! Must keep BGP route propagation enabled; no <code>0.0.0.0/0</code> UDR targeting NVA/None.</td>
      </tr>
      <tr style="border-bottom:1px solid #f1f5f9;">
        <td style="padding:4px 6px;"><strong>S2S VPN Gateway</strong></td>
        <td style="padding:4px 6px;"><code>VpnGw1–3</code>: max <strong>30 S2S tunnels</strong> | <code>VpnGw4–5</code>: max <strong>100 S2S tunnels</strong> (use Virtual WAN for 500+). Forced tunneling (send all internet traffic on-prem) via advertising <code>0.0.0.0/0</code> over BGP or setting a PowerShell Default Site.</td>
      </tr>
      <tr style="border-bottom:1px solid #f1f5f9;">
        <td style="padding:4px 6px;"><strong>ExpressRoute + VPN Coexistence</strong></td>
        <td style="padding:4px 6px;">Both must be non-Basic SKUs, <code>GatewaySubnet</code> <strong>/27+</strong> (/26 for 16 ER circuits), both use BGP, VPN Gateway ASN MUST stay default <strong><code>65515</code></strong>, no NSG on GatewaySubnet.</td>
      </tr>
      <tr style="border-bottom:1px solid #f1f5f9;">
        <td style="padding:4px 6px;"><strong>VNet Peering (Q55)</strong></td>
        <td style="padding:4px 6px;"><strong>Non-transitive!</strong> Works cross-region &amp; cross-tenant. Max <strong>500 peerings/VNet</strong> (1,000 w/ AVNM). <code>VirtualNetwork</code> NSG tag includes peered VNets! NSG Deny TCP 3389 blocks RDP only &mdash; ICMP ping still passes via <code>AllowVnetOutBound</code>.</td>
      </tr>
      <tr>
        <td style="padding:4px 6px;"><strong>Service Endpoints (Q43)</strong></td>
        <td style="padding:4px 6px;"><strong>1 endpoint</strong> (<code>Microsoft.Storage</code>) on a subnet covers <strong>ALL storage accounts in that region</strong>. <strong>Microsoft Entra ID needs ZERO service endpoints!</strong></td>
      </tr>
    </tbody>
  </table>
</div>
""",
    'governance_compute_ops': """
<div style="margin:0.85rem 0;padding:0.9rem;background:#fefce8;border:1px solid #fde047;border-radius:6px;">
  <strong style="color:#854d0e;font-size:0.92rem;">📌 Verified Deep-Dive: Backup Restore, ARM Scopes, VMSS Maintenance, SSPR &amp; ADE KEK</strong>
  <ul style="margin-left:1.25rem;font-size:0.81rem;color:#713f12;line-height:1.45;margin-top:0.35rem;">
    <li><strong>VM Restore Minimizing Downtime (Q12):</strong> Choose <strong>Create new</strong> (builds new VM side-by-side so existing VM stays online with zero cutover downtime until verified). <em>Replace existing</em> overwrites disks on the live VM = extended downtime!</li>
    <li><strong>ARM PowerShell Scopes &amp; Modes (Q63 &amp; Q72):</strong> <code>New-AzResourceGroupDeployment -ResourceGroupName RG1 -Mode Complete</code> deletes resources in RG1 omitted from the template. <code>New-AzSubscriptionDeployment -Location westus</code> sets <em>deployment metadata</em> region only — the <code>"location"</code> field inside each resource JSON controls where resources actually deploy!</li>
    <li><strong>VMSS Update Domains &amp; Placement Groups (Q73):</strong> Default Uniform VMSS uses a single placement group (<code>singlePlacementGroup=true</code>, max <strong>100 VMs</strong>; set <code>false</code> to scale to 1,000) with <strong>5 fault domains &amp; 5 update domains</strong>. With <strong>10 VMs</strong> across 5 UDs = <strong>2 VMs per UD</strong> &rArr; only 1 UD reboots at a time &rArr; max 2 down &rArr; <strong>8 always online</strong>! (Beating a 12-VM VMSS on cost and a 10-UD/1-FD AvSet which puts all VMs in a single rack/FD!).</li>
    <li><strong>SSPR Blades (Q81):</strong> Enable SSPR for All/Selected groups under <strong>Properties</strong>; require 4 security questions under <strong>Authentication methods</strong>. (<em>Registration</em> prompts users on sign-in; <em>Notifications</em> sends emails).</li>
    <li><strong>Azure Disk Encryption (ADE) with KEK (Q82):</strong> Key Vault needs <strong>Create a new Key</strong> (KEK wraps the BitLocker/DM-Crypt BEK — NOT a Secret!) + Access Policy / setting <strong>Azure Disk Encryption for volume encryption</strong> (NOT <em>ARM template deployment</em>!). Note: ADE retires Sept 15, 2028 in favor of Encryption at Host.</li>
  </ul>
</div>
"""
}

META = {
    4: {
        'title': 'App Service Custom Domain Ownership Verification (asuid TXT vs MX vs A)',
        'trap': 'Confusing App Service custom domain verification (always asuid TXT) with A/CNAME routing records or Entra ID (TXT/MX).',
        'core_rule': 'Before binding www.bluerock.com to an App Service web app, you must first prove domain ownership using an asuid TXT record containing Azure\'s Custom Domain Verification ID. Routing records (CNAME or A) map traffic AFTER or alongside ownership proof — and MX records are only for Microsoft Entra ID domains, never App Service.',
        'takeaway': 'App Service verification = asuid TXT record first. Subdomain routing = CNAME; Root/Apex routing = A record. Entra ID domain = TXT or MX.',
        'deep_dive': 'custom_domain_dns',
    },
    6: {
        'title': 'Azure Container Instances (ACI) ARM restartPolicy: OnFailure',
        'trap': 'Thinking OnFailure requires manual action or full redeployment when a container crashes.',
        'core_rule': 'In an ACI container group ARM template, restartPolicy: "OnFailure" instructs Azure to automatically restart the container whenever its main process terminates abnormally (non-zero exit code), while leaving it stopped if it exits cleanly (exit code 0).',
        'takeaway': 'ACI restartPolicy: Always = restart even on exit 0; OnFailure = auto-restart only on crash/non-zero exit; Never = run once.',
        'deep_dive': 'aci_architecture',
    },
    7: {
        'title': 'Network Watcher Traffic Analytics Prerequisites (Storage + Log Analytics)',
        'trap': 'Selecting Azure Monitor Workbooks (visualization only) or Microsoft Sentinel (SIEM) instead of the raw Storage Account + Log Analytics Workspace pipeline.',
        'core_rule': 'Traffic Analytics processes NSG/VNet Flow Logs. Therefore, it strictly requires: (1) an Azure Storage account to store the raw flow log JSON files, and (2) a Log Analytics workspace to ingest, aggregate, and query the analyzed traffic topology and security insights.',
        'takeaway': 'Traffic Analytics needs exactly 2 resources: Storage Account (stores raw flow logs) + Log Analytics Workspace (analyzes flows). Workbooks only draw charts.',
        'deep_dive': 'network_watcher_ecosystem',
    },
    8: {
        'title': 'Azure Monitor Action Group Email Rate Limit vs 1-Minute Alert Frequency',
        'trap': 'Confusing the 1 SMS per 5 minutes cap (12/hour) with Email throttling or thinking alerts suppress duplicate emails below 100/hr.',
        'core_rule': 'Alert1 evaluates and fires once every minute (60 times/hour). Azure Monitor caps production Email notifications at 100 emails per hour per email address per region. Because 60 is under the 100/hour ceiling, all 60 emails are delivered.',
        'takeaway': 'Production Email limit = 100/hour per address/region. 1 alert/min = 60/hour -> all 60 emails arrive.',
        'deep_dive': 'monitor_alerts_limits',
    },
    9: {
        'title': 'Azure Monitor Action Group SMS Rate Limit (1 SMS Every 5 Minutes = 12/Hour)',
        'trap': 'Assuming SMS notifies on every 1-minute alert trigger (60/hr) just like Email, or assuming 0.',
        'core_rule': 'Even when an alert triggers 60 times/hour, Azure Monitor enforces a hard production rate limit of 1 SMS message every 5 minutes per phone number globally across all subscriptions. 60 minutes / 5 minutes = maximum 12 SMS messages per hour.',
        'takeaway': 'SMS and Voice calls are rate-limited to 1 every 5 minutes per phone number = max 12/hour.',
        'deep_dive': 'monitor_alerts_limits',
    },
    12: {
        'title': 'Azure VM Backup Restore — Minimizing Service Downtime',
        'trap': 'Choosing Replace existing, which shuts down/overwrites the running VM disks during restoration.',
        'core_rule': 'To restore VM1 from an 8-day-old recovery point while minimizing downtime for the live static website, select Create new to spin up a parallel VM from backup, validate it, and cut over seamlessly without taking down the running instance.',
        'takeaway': 'Minimize downtime during VM restore -> Create new (not Replace existing). Notice also: instant snapshots only kept 5 days, so 8-day restore reads from vault storage.',
        'deep_dive': 'governance_compute_ops',
    },
    14: {
        'title': 'Azure Storage Locally-Redundant Storage (LRS) Minimum Copy Count',
        'trap': 'Guessing 2 copies instead of Azure\'s minimum 3 synchronous replicas.',
        'core_rule': 'Every Azure Storage account using LRS (Locally-Redundant Storage) synchronously maintains 3 copies of your data across separate storage scale units/racks inside a single datacenter in the primary region, delivering 11 nines (99.999999999%) annual durability.',
        'takeaway': 'LRS = 3 copies (1 DC, 11 9s); ZRS = 3 copies (3 AZs, 12 9s); GRS & GZRS = 6 copies total (16 9s).',
        'deep_dive': 'storage_redundancy_kinds',
    },
    17: {
        'title': 'Azure User-Defined Route Table (RT1) Attachment Scope',
        'trap': 'Thinking Route Tables can attach to VNets or individual NICs (like NSGs attach to Subnets OR NICs).',
        'core_rule': 'Unlike NSGs (which attach to subnets or NICs), Azure Route Tables (UDRs) can ONLY be associated with Subnets — never directly to a Virtual Network or a Network Interface (NIC). All VMs/NICs inside that subnet use the subnet route table.',
        'takeaway': 'Route Tables attach to SUBNETS ONLY (1 RT per subnet). NSGs attach to Subnets OR NICs.',
        'deep_dive': 'routing_udr_gateways',
    },
    18: {
        'title': 'Container Services Supporting Built-In Demand-Based Autoscaling',
        'trap': 'Assuming Azure Container Instances (ACI) has native autoscale rules like Kubernetes or App Service.',
        'core_rule': 'Azure Container Instances (ACI) runs standalone container groups with NO built-in horizontal autoscaling based on traffic/CPU. Both Azure Container Apps (ACA, powered by KEDA) and Azure App Service (Standard S1+) natively support automatic scaling based on demand.',
        'takeaway': 'Built-in container autoscaling = Container Apps & App Service (and AKS), NEVER raw Azure Container Instances.',
        'deep_dive': 'aci_architecture',
    },
    29: {
        'title': 'AzCopy Blob-to-File-Share Source Authentication (SAS Required)',
        'trap': 'Selecting OAuth/Entra ID because storage1 has Microsoft Entra auth enabled and hosts blobs.',
        'core_rule': 'Although OAuth works for Blob-to-Blob service-to-service copies, AzCopy requires a Shared Access Signature (SAS) token on the source Blob URL when copying directly from an Azure Blob container to an Azure Files share (and anonymous access is disabled).',
        'takeaway': 'AzCopy Blob -> File Share server-side transfer: use SAS tokens on BOTH source blob container and destination file share.',
        'deep_dive': 'storage_security_azcopy',
    },
    30: {
        'title': 'AzCopy Azure File Share Destination Authentication (SAS Required)',
        'trap': 'Picking Anonymous or thinking Entra ID covers share-to-blob/blob-to-share AzCopy operations.',
        'core_rule': 'For AzCopy transfers involving Azure File shares (especially Blob-to-File or share-level targets), SAS tokens are required for authentication rather than Anonymous access or Account Keys (violates least privilege) or OAuth cross-service copies.',
        'takeaway': 'Azure Files in AZ-104 AzCopy scenarios -> SAS token (never Anonymous, never Account Key, OAuth only works Blob<->Blob).',
        'deep_dive': 'storage_security_azcopy',
    },
    36: {
        'title': 'Network Watcher Connection Monitor vs Packet Capture',
        'trap': 'Seeing "continuous 3-hour window" and picking Connection Monitor because "continuous" sounds right.',
        'core_rule': 'Connection Monitor continuously measures synthetic reachability, RTT latency, and packet loss — it NEVER captures or lets you inspect all actual network traffic flowing between VM1 and VM2. To observe/analyze all actual packets for 3 hours, you use Network Watcher Packet Capture (standard max = 5 hours / 18,000 seconds!).',
        'takeaway': 'Inspect actual network traffic -> Packet Capture (up to 5 hrs standard / 7 days continuous) or NSG/VNet Flow Logs + Traffic Analytics; Latency/up-down probes -> Connection Monitor.',
        'deep_dive': 'network_watcher_ecosystem',
    },
    42: {
        'title': 'Azure Storage Encryption Scopes — Supported Services',
        'trap': 'Assuming Encryption Scopes apply account-wide to File shares, Tables, and Queues.',
        'core_rule': 'Encryption scopes let you isolate customer-managed or Microsoft-managed keys at a granular boundary inside a storage account, and Microsoft supports them ONLY for Azure Blob Storage containers and individual blobs (including ADLS Gen2) — NOT Files, Tables, or Queues.',
        'takeaway': 'Encryption Scopes = Containers & Blobs ONLY. Azure Files, Tables, Queues use account-level encryption only.',
        'deep_dive': 'storage_security_azcopy',
    },
    43: {
        'title': 'Minimum Service Endpoints for VNet Peering + Same-Region Storage + Entra ID',
        'trap': 'Counting 1 endpoint for storage1, 1 for storage2, or adding one for Microsoft Entra ID.',
        'core_rule': 'Two crucial rules combine here: (1) Enabling ONE Microsoft.Storage Service Endpoint on a subnet covers ALL same-region storage accounts (both storage1 and storage2); (2) Microsoft Entra ID authentication operates at the identity control plane and does NOT require a VNet Service Endpoint (and VNet2 comms uses peering, not service endpoints). Total = 1.',
        'takeaway': '1 Service Endpoint (Microsoft.Storage) covers all same-region storage accounts on that subnet; Entra ID needs 0 Service Endpoints.',
        'deep_dive': 'routing_udr_gateways',
    },
    47: {
        'title': 'Bluerock Case Study — Accounts Supporting "designs" (Cool Tier Blob Container)',
        'trap': 'Thinking Bluerock required designs (blob container) and teamshare (file share) inside the SAME storage account.',
        'core_rule': 'The Bluerock requirements specify creating two separate resources with Cool tier support: designs (blob container) and teamshare (Azure file share) — they do NOT need the same storage account! For designs alone: acctB (StorageV2) and acctC (BlobStorage) both support blobs + Cool tier. acctA (GPv1 Storage) lacks access tiers; acctD (FileStorage) cannot hold blobs.',
        'takeaway': 'designs (Blob + Cool) = acctB (StorageV2) & acctC (BlobStorage). GPv1 (acctA) has NO tiers; FileStorage (acctD) has NO blobs.',
        'deep_dive': 'storage_redundancy_kinds',
    },
    51: {
        'title': 'Bluerock Case Study — Object Replication Destination Storage Account for acctE',
        'trap': 'Picking acctC (BlobStorage) because the feature replicates blobs.',
        'core_rule': 'Blob Object Replication requires BOTH source and destination storage accounts to be General-purpose v2 (StorageV2) or Premium BlockBlobStorage with Blob Versioning and Change Feed enabled. Legacy BlobStorage (acctC), GPv1 (acctA), and FileStorage (acctD) cannot participate in Object Replication — leaving acctB (StorageV2) as the only valid destination.',
        'takeaway': 'Object Replication requires GPv2 (StorageV2) or BlockBlobStorage on BOTH ends (+ Versioning on both + Change Feed on source). Legacy BlobStorage does NOT support it!',
        'deep_dive': 'storage_redundancy_kinds',
    },
    55: {
        'title': 'Bluerock Case Study — Peered VNet ICMP Connectivity Through NSG Rules',
        'trap': 'Thinking BackendNSG blocks all traffic to HubVNet or only permits ICMP to 10.20.1.0/24.',
        'core_rule': 'AppVM2 (10.20.2.4, CorpVNet/BackendSubnet) -> AppVM3 (HubVNet/MainSubnet): CorpVNet and HubVNet are directly peered. BackendNSG rule 200 denies ONLY TCP 3389 (RDP), not ICMP. Rule 400 explicitly allows ICMP to 10.20.1.0/24 but does not deny ICMP elsewhere, so default AllowVnetOutBound (Priority 65000, VirtualNetwork tag includes peered VNets!) allows ICMP ping to pass.',
        'takeaway': 'Unless a custom Deny rule matches the protocol/port, default AllowVnetOutBound permits traffic across peered VNets (VirtualNetwork service tag).',
        'deep_dive': 'routing_udr_gateways',
    },
    61: {
        'title': 'Azure Monitor Alert User Response Transitions (Bidirectional Lifecycle)',
        'trap': 'Assuming Closed is a permanent/terminal alert state that cannot be reopened.',
        'core_rule': 'Azure Monitor separates Alert Condition (system-set: Fired/Resolved) from User Response (human-set: New, Acknowledged, Closed). Even when an alert\'s User Response is set to Closed, responders can transition it back to either New or Acknowledged at any time.',
        'takeaway': 'Alert User Response (New <-> Acknowledged <-> Closed) moves freely in ANY direction, even after Closed.',
        'deep_dive': 'monitor_alerts_limits',
    },
    63: {
        'title': 'PowerShell ARM Deployment Parameter for Target Resource Group',
        'trap': 'Confusing -Name (deployment history job name) with -ResourceGroupName (target resource group).',
        'core_rule': 'When invoking New-AzResourceGroupDeployment to deploy template1.json into RG1 (especially with -Mode Complete), the target resource group parameter is strictly -ResourceGroupName RG1. (-Name specifies a label for the deployment entry itself).',
        'takeaway': 'New-AzResourceGroupDeployment -ResourceGroupName <RG> -TemplateFile <file> -Mode Complete.',
        'deep_dive': 'governance_compute_ops',
    },
    68: {
        'title': 'ARM Storage Template Reading — Standard_LRS Location & Replication',
        'trap': 'Seeing backup/protection properties (point-in-time restore, change feed, versioning) and missing that sku = Standard_LRS.',
        'core_rule': 'The ARM template sets location: "East US" and sku.name: "Standard_LRS". Locally Redundant Storage (LRS) always replicates data across 3 synchronous copies within East US — point-in-time restore/versioning do not change the 3-copy regional LRS behavior.',
        'takeaway': 'Read the sku.name and location fields first in storage ARM templates: Standard_LRS = 3 copies inside that single region.',
        'deep_dive': 'storage_redundancy_kinds',
    },
    72: {
        'title': 'Subscription-Level ARM Deployment -Location vs Template Resource Location',
        'trap': 'Thinking New-AzSubscriptionDeployment -Location westus forces deployed resource groups into West US.',
        'core_rule': 'For New-AzSubscriptionDeployment, the -Location westus CLI flag ONLY controls where Azure stores the deployment history metadata record. Inside deploy.json, the Microsoft.Resources/resourceGroups resource explicitly declares "location": "eastus" — so RG0..RG3 are all created in East US (making "RG3 in West US" False).',
        'takeaway': 'Subscription/MG deployment -Location flag = deployment metadata region only! Actual resource region comes from "location" inside the template.',
        'deep_dive': 'governance_compute_ops',
    },
    73: {
        'title': 'High Availability During Planned Maintenance — 9 Needed, >= 8 Always Up',
        'trap': 'Choosing a 10-UD / 1-Fault-Domain Availability Set over a 10-instance VMSS (5 FDs & 5 UDs by default).',
        'core_rule': 'A VMSS placement group defaults to 5 update domains and 5 fault domains. Deploying 10 VMs across 5 UDs places 2 VMs per UD. During planned maintenance (1 UD rebooted at a time), at most 2 VMs go offline, leaving >= 8 VMs running at all times — with better scalability and hardware fault resilience than a 1-FD availability set.',
        'takeaway': 'VMSS default = 5 Update Domains (updated 1 at a time) & 5 Fault Domains. 10 VMs / 5 UDs = max 2 down during updates -> 8 always live!',
        'deep_dive': 'governance_compute_ops',
    },
    78: {
        'title': 'Azure App Service Custom Domain DNS Verification Record Type (Subdomain)',
        'trap': 'Picking A (IPv4 routing record) instead of TXT (domain ownership verification record).',
        'core_rule': 'To validate ownership of app.bluerock.com on WebApp1 (on a Standard plan to support autoscaling up to 8 instances), Azure requires adding a TXT record containing the verification identifier (e.g., asuid.app). An A record routes IPv4 traffic for root domains; it never verifies domain ownership.',
        'takeaway': 'Domain ownership validation in App Service = TXT (asuid). Routing = CNAME (subdomain) or A (root).',
        'deep_dive': 'custom_domain_dns',
    },
    81: {
        'title': 'Entra ID SSPR Portal Settings — Enabling Scope & Minimum Security Questions',
        'trap': 'Picking Registration (controls prompt-on-sign-in toggle) instead of Properties (controls Who is enabled).',
        'core_rule': 'In Microsoft Entra ID Self-Service Password Reset (SSPR): (1) Use Properties to turn SSPR ON for Selected groups or All users; (2) Use Authentication methods to pick allowed reset methods and configure Security questions (number required to register = 4, number required to reset).',
        'takeaway': 'SSPR Properties = All/Selected/None enablement; Authentication methods = # of methods & # of security questions; Registration = prompt users at sign-in.',
        'deep_dive': 'governance_compute_ops',
    },
    82: {
        'title': 'Preparing Azure Key Vault for Azure Disk Encryption (ADE) with KEK',
        'trap': 'Picking Azure Virtual machines for deployment (ARM template secret fetching) instead of Azure Disk Encryption for volume encryption.',
        'core_rule': 'Preparing Vault1 for ADE with a Key Encryption Key (KEK) requires two exact steps: (1) Create a Key (RSA key wraps the BEK; Secrets alone aren\'t KEKs), and (2) Enable the "Azure Disk Encryption for volume encryption" access policy/setting on Vault1.',
        'takeaway': 'ADE Key Vault prep: Create a KEY (for KEK) + check "Azure Disk Encryption for volume encryption" (NOT "ARM template deployment").',
        'deep_dive': 'governance_compute_ops',
    },
    88: {
        'title': 'Azure Files AD DS Authentication — Computer Accounts Cannot Receive Azure RBAC Roles',
        'trap': 'Seeing Active Directory integration (directoryServiceOptions: "AD") and assuming AD computer objects work in Azure RBAC.',
        'core_rule': 'Azure RBAC share-level roles like Storage File Data SMB Share Reader require a Microsoft Entra ID identity (User, Group, Service Principal, or Managed Identity). On-premises AD DS Computer accounts (Computer1) have no Entra ID RBAC principal and cannot be assigned Azure RBAC roles — grant machine access via Default share-level permission + Windows NTFS ACLs.',
        'takeaway': 'AD Computer accounts CANNOT hold Azure RBAC roles! Use Default Share-Level Permission + Windows ACLs for AD computer access to Azure Files.',
        'deep_dive': 'storage_security_azcopy',
    },
}


CUSTOM_DISTRACTORS = {
    8: {
        'A': '0 emails only happens if the Alert Rule or Action Group is disabled (here Enabled: True).',
        'B': '4 emails has no basis; email notifications are not capped at 4/hr.',
        'C': '6 emails would correspond to a 10-minute interval, whereas Alert1 fires every minute.',
        'D': '12 emails per hour is the cap for SMS (1 every 5 minutes), NOT Email (100/hour).',
    },
    9: {
        'A': '0 SMS only happens if SmsReceivers is empty or the Action Group is disabled.',
        'B': '4 SMS corresponds to once every 15 minutes, not Azure\'s 5-minute SMS rate limit.',
        'C': '6 SMS corresponds to once every 10 minutes, not Azure\'s 5-minute SMS rate limit.',
        'E': '60 SMS violates Azure Monitor\'s hard production throttle of 1 SMS every 5 minutes per phone number.',
    },
    14: {
        'A': '1 copy provides no redundancy; Azure LRS always maintains 3 synchronous replicas.',
        'B': '2 copies is lower than Azure Storage\'s minimum LRS replication factor of 3 copies.',
        'D': '4 copies is not an Azure Storage redundancy count (LRS/ZRS = 3; GRS/GZRS = 6).',
    },
    17: {
        'A': 'Route tables cannot be associated directly with a Virtual Network (VNet1).',
        'C': 'Neither VNet1 nor NIC1 can be attached to a route table; route tables attach strictly at the subnet level.',
        'D': 'Network interfaces (NIC1) cannot be directly attached to a route table (unlike NSGs).',
        'E': 'Only Subnet1 supports route table association; VNet1 and NIC1 do not.',
    },
    18: {
        'A': 'Azure Container Apps supports demand-based autoscaling, but Azure App Service ALSO supports built-in container autoscaling — so "Container Apps only" is incomplete.',
        'B': 'Azure Container Instances does not support built-in horizontal autoscaling on demand.',
        'D': 'Azure Container Instances lacks built-in autoscaling, while Azure Container Apps is wrongly excluded.',
        'E': 'Azure Container Instances does not support built-in autoscaling.',
    },
    51: {
        'A': 'acctA is a legacy GPv1 (Storage) account and does not support Blob Object Replication (requires StorageV2 or BlockBlobStorage).',
        'C': 'acctC is a legacy BlobStorage account and does not support Blob Object Replication (requires StorageV2 or BlockBlobStorage).',
        'D': 'acctD is a FileStorage account supporting Azure Files only, not Blob Object Replication.',
    },
    30: {
        'A': 'OAuth cannot be used when targeting an Azure Files share for Blob-to-File service-to-service AzCopy transfers.',
        'B': 'Anonymous access is not supported on private Azure Files shares.',
        'C': 'Storage account access keys grant unrestricted account-wide control, violate least privilege, and are not the AzCopy URL auth method here.',
    },
    42: {
        'A': 'Encryption scopes do not support Azure File shares.',
        'C': 'Encryption scopes support Blob containers/blobs only, not Azure File shares.',
        'D': 'Azure Table Storage does not support encryption scopes.',
        'E': 'File shares and tables do not support encryption scopes.',
        'F': 'File shares, tables, and queues do not support encryption scopes — Blob Storage containers/blobs only.',
    },
    43: {
        'B': 'Both storage1 and storage2 reside in the same Azure region, so 1 Microsoft.Storage service endpoint on VNet1 covers both accounts.',
        'C': 'Neither a second storage endpoint nor an Entra ID service endpoint is needed (Entra auth does not require a VNet service endpoint).',
        'D': 'Service endpoints are per service-and-region per subnet (not per VM or per storage account), so 5 is unnecessary.',
    },
    47: {
        'A': 'acctB works, but acctC (BlobStorage) ALSO supports blob containers and the Cool access tier, so "acctB only" is incomplete.',
        'C': 'acctA is a legacy GPv1 (Storage) account and does not support the required Cool access tier.',
        'D': 'acctD is a FileStorage account and cannot host blob containers.',
        'E': 'acctA lacks access tiering and acctD lacks blob containers.',
    },
    61: {
        'A': 'User response states (New, Acknowledged, Closed) are never permanently locked and can be changed anytime.',
        'B': 'Closed alerts can transition back to either New or Acknowledged, not only New.',
        'C': 'Closed alerts can transition back to either New or Acknowledged, not only Acknowledged.',
    },
}


def get_domain_info(domain_str, qnum=None):
    if qnum == 47:
        return 'Domain 2: Implement and manage storage', 2
    d = domain_str.lower()
    if 'identities' in d or 'governance' in d:
        return 'Domain 1: Manage Azure identities and governance', 1
    if 'storage' in d:
        return 'Domain 2: Implement and manage storage', 2
    if 'compute' in d:
        return 'Domain 3: Deploy and manage Azure compute resources', 3
    if 'network' in d:
        return 'Domain 4: Implement and manage virtual networking', 4
    if 'monitor' in d:
        return 'Domain 5: Monitor and maintain Azure resources', 5
    return 'Domain 1: Manage Azure identities and governance', 1


def parse_clean_question(qnum):
    q = EXAM5_MAP[qnum]
    lines = q['raw_body'].splitlines()
    
    # Separate scenario lines from option blocks using markers & trailing blank-separated option list
    # Walk backwards or detect first marker line to find where options start
    first_marker_idx = None
    for idx, line in enumerate(lines):
        if line.strip() in MARKERS:
            first_marker_idx = idx
            break
    assert first_marker_idx is not None, f"No marker found in Q{qnum}"

    # Determine where the options block actually begins:
    # Usually after the question stem ending with '?', ':', or '.”' / '"' / 'options:' etc.
    # Let's scan backwards from first_marker_idx to find the last scenario line ending in ?, :, ”, or "
    # Actually let's look at the exact structure: between scenario end and first option there is a blank line,
    # and every option is a single non-empty line separated by blank lines (or preceded by a marker).
    # Let's find the question prompt boundary cleanly:
    prompt_end_idx = None
    for idx in range(first_marker_idx - 1, -1, -1):
        s = lines[idx].strip()
        if not s:
            continue
        # If line looks like the question prompt (ends with ?, ”, ", or A/C/D wouldn't? Careful with Q63 "Which value should you choose for Code Segment A")
        if (s.endswith('?') or s.endswith('”') or s.endswith('"') or s.endswith(':') or 'Code Segment A' in s or s == 'True or False:'):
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
            is_wrong_pick = pending_marker in ('Your answer is incorrect', 'Your selection is incorrect')
            options_raw.append({
                'text': s,
                'is_correct': is_correct,
                'is_wrong_pick': is_wrong_pick,
            })
            pending_marker = None

    assert len(options_raw) >= 2, f"Too few options in Q{qnum}: {options_raw}"
    letters = ['A', 'B', 'C', 'D', 'E', 'F', 'G']
    options = []
    correct_ids = []
    for i, o in enumerate(options_raw):
        oid = letters[i]
        options.append({'id': oid, 'text': o['text']})
        if o['is_correct']:
            correct_ids.append(oid)

    if qnum in MULTI_SELECT_QIDS:
        assert len(correct_ids) == 2, f"Expected 2 correct answers in Q{qnum}, got {correct_ids}"
        q_type = 'multiple'
        correct_ans = correct_ids
    else:
        assert len(correct_ids) == 1, f"Expected 1 correct answer in Q{qnum}, got {correct_ids}"
        q_type = 'single'
        correct_ans = correct_ids[0]

    return scenario, options, correct_ans, q_type


def format_json_in_scenario(scenario):
    # Find JSON starting with '{' or '"kind":' on its own line and ending with '}'
    lines = scenario.splitlines()
    start_i = None
    end_i = None
    for i, l in enumerate(lines):
        s = l.strip()
        if (s.startswith('{') or s.startswith('"kind":')) and start_i is None:
            start_i = i
        if start_i is not None and s == '}':
            end_i = i
    if start_i is not None and end_i is not None and end_i > start_i:
        json_block = '\n'.join(lines[start_i:end_i + 1])
        return '\n'.join(lines[:start_i]) + f"\n\n```json\n{json_block}\n```\n\n" + '\n'.join(lines[end_i + 1:])
    return scenario


def enrich_scenario(qnum, scenario):
    # JSON formatting for Q6, Q68, Q72, Q88
    if qnum in (6, 68, 72, 88):
        scenario = format_json_in_scenario(scenario)

    # PowerShell formatting for Q8 & Q9
    if qnum in (8, 9):
        lines = scenario.splitlines()
        ps_start = next((i for i, l in enumerate(lines) if l.strip().startswith('ResourceGroupName')), None)
        ps_end = next((i for i, l in enumerate(lines) if l.strip().startswith('Tags')), None)
        if ps_start is not None and ps_end is not None:
            ps_block = html.escape('\n'.join(lines[ps_start:ps_end + 1]))
            wrapped = f'<div style="margin:0.75rem 0;"><pre style="background:#0f172a;color:#e2e8f0;padding:0.85rem;border-radius:6px;overflow-x:auto;font-size:0.8rem;margin:0;"><code>{ps_block}</code></pre></div>'
            scenario = '\n'.join(lines[:ps_start]) + f"\n\n{wrapped}\n\n" + '\n'.join(lines[ps_end + 1:])

    # Reconstruct Missing Exhibit for Q14
    if qnum == 14:
        exhibit = (
            "<table><thead><tr><th>Storage Account Exhibit Setting</th><th>Configured Value</th></tr></thead><tbody>"
            "<tr><td><strong>Performance</strong></td><td>Standard</td></tr>"
            "<tr><td><strong>Account kind</strong></td><td>StorageV2 (general-purpose v2)</td></tr>"
            "<tr><td><strong>Replication</strong></td><td><strong>Locally-redundant storage (LRS)</strong></td></tr>"
            "<tr><td><strong>Access tier (default)</strong></td><td>Hot</td></tr>"
            "</tbody></table>"
        )
        scenario = scenario.replace(
            "following exhibit.",
            f"following exhibit:\n{exhibit}"
        )

    # Reconstruct Missing Exhibit Table for Q43
    elif qnum == 43:
        exhibit = (
            "<table><thead><tr><th>Resource</th><th>Type</th><th>Region</th></tr></thead><tbody>"
            "<tr><td><strong>VNet1</strong></td><td>Virtual Network (contains VMs)</td><td>Same Region (e.g., West US)</td></tr>"
            "<tr><td><strong>VNet2</strong></td><td>Virtual Network (contains VMs)</td><td>Same Region (peered with VNet1)</td></tr>"
            "<tr><td><strong>storage1</strong></td><td>Azure Storage Account</td><td>Same Region as VNet1</td></tr>"
            "<tr><td><strong>storage2</strong></td><td>Azure Storage Account</td><td>Same Region as VNet1</td></tr>"
            "</tbody></table>"
        )
        scenario = scenario.replace(
            "following resources:",
            f"following resources:\n{exhibit}"
        )

    # Embed verified Bluerock Case Study Summary for Q47 & Q51 (Storage accounts)
    elif qnum in (47, 51):
        bluerock_storage_table = (
            "<table><thead><tr><th>Bluerock Account / Requirement</th><th>Account Kind &amp; Capabilities (From Case Study)</th></tr></thead><tbody>"
            "<tr><td><strong>acctA</strong></td><td><code>Storage</code> (General-purpose v1) &mdash; supports blobs/files/queues/tables, <strong>NO access tiering</strong>, NO Object Replication</td></tr>"
            "<tr><td><strong>acctB</strong></td><td><code>StorageV2</code> (General-purpose v2) &mdash; supports blobs &amp; files + <strong>Cool access tier</strong> + Versioning/Change Feed + <strong>Object Replication</strong></td></tr>"
            "<tr><td><strong>acctC</strong></td><td><code>BlobStorage</code> &mdash; supports blob containers + <strong>Cool access tier</strong>, NO Azure Files, NO Object Replication</td></tr>"
            "<tr><td><strong>acctD</strong></td><td><code>FileStorage</code> (Premium) &mdash; supports Azure file shares ONLY, <strong>NO blob containers</strong>, NO Cool tier</td></tr>"
            "<tr><td><strong>Requirements</strong></td><td><code>designs</code> = Blob container (Cool tier required) &bull; <code>teamshare</code> = File share (Cool tier required) &bull; <code>acctE</code> = New StorageV2 for Blob Object Replication</td></tr>"
            "</tbody></table>"
        )
        scenario = re.sub(
            r"(https://docs\.google\.com/[^\s]+)",
            lambda m: f"{m.group(1)}\n\n**Bluerock Case Study — Storage Reference (Embedded):**\n{bluerock_storage_table}",
            scenario
        )

    # Embed verified Bluerock Case Study Summary for Q55 (Networking & BackendNSG)
    elif qnum == 55:
        bluerock_net_table = (
            "<table><thead><tr><th>Bluerock Network Element</th><th>Verified Configuration (From Case Study)</th></tr></thead><tbody>"
            "<tr><td><strong>Peering Topology</strong></td><td><code>HubVNet</code> &harr; <code>CorpVNet</code> (<code>10.20.0.0/16</code>) directly peered; <code>HubVNet</code> &harr; <code>DataVNet</code> directly peered</td></tr>"
            "<tr><td><strong>AppVM2 &amp; AppVM3</strong></td><td><code>AppVM2</code> (<code>10.20.2.4</code>) in <code>CorpVNet/BackendSubnet</code> &bull; <code>AppVM3</code> in <code>HubVNet/MainSubnet</code></td></tr>"
            "<tr><td><strong>BackendNSG (on BackendSubnet)</strong></td><td>Outbound Priority 200: <strong>Deny TCP Port 3389</strong> (<code>10.20.0.0/16</code> &rarr; <code>VirtualNetwork</code>)<br>Outbound Priority 400: <strong>Allow ICMP</strong> (<code>10.20.2.0/24</code> &rarr; <code>10.20.1.0/24</code>)<br>Default Priority 65000: <code>AllowVnetOutBound</code> (Any protocol &rarr; <code>VirtualNetwork</code>)</td></tr>"
            "</tbody></table>"
        )
        scenario = re.sub(
            r"(https://docs\.google\.com/[^\s]+)",
            lambda m: f"{m.group(1)}\n\n**Bluerock Case Study — Networking &amp; NSG Reference (Embedded):**\n{bluerock_net_table}",
            scenario
        )

    # Reconstruct Missing PowerShell Exhibit for Q63
    elif qnum == 63:
        ps_text = html.escape("New-AzResourceGroupDeployment <Code Segment A> RG1 -TemplateFile template1.json -Mode <Code Segment B>")
        ps_exhibit = f'<div style="margin:0.75rem 0;"><pre style="background:#0f172a;color:#e2e8f0;padding:0.85rem;border-radius:6px;overflow-x:auto;font-size:0.8rem;margin:0;"><code>{ps_text}</code></pre></div>'
        scenario = scenario.replace(
            "currently incomplete:",
            f"currently incomplete:\n\n{ps_exhibit}"
        )

    return scenario.strip()


def extract_ms_learn_url(qnum):
    refs = EXAM5_MAP[qnum]['references']
    for r in refs:
        if 'learn.microsoft.com' in r or 'docs.microsoft.com' in r:
            return r
    return refs[0] if refs else 'https://learn.microsoft.com/en-us/azure/'


def clean_shireen_exp(qnum):
    exp = EXAM5_MAP[qnum]['raw_explanation']
    exp = re.sub(r'\n*Reference\(s\.?\):.*', '', exp, flags=re.S).strip()
    return exp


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
            if text in ('True', 'False', 'Yes', 'No'):
                matched = f"Incorrect because the architectural platform behavior contradicts '{text}' — review Shireen's explanation above."
            else:
                raise ValueError(f"Missing distractor explanation for Q{qnum} option {oid}: {text}")
        distractors[oid] = matched
    return distractors


def build_js_exam():
    items = []
    for idx, qnum in enumerate(MISSED_QIDS):
        qid = f"e5err-{idx+1:02d}"
        scenario, options, correct_ans, q_type = parse_clean_question(qnum)
        scenario = enrich_scenario(qnum, scenario)
        meta = META[qnum]
        shireen_exp = clean_shireen_exp(qnum)
        distractors = build_distractors(qnum, options, correct_ans, q_type, shireen_exp)
        ms_url = extract_ms_learn_url(qnum)
        domain_name, domain_code = get_domain_info(EXAM5_MAP[qnum]['domain'], qnum)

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
            'examNumber': 5,
            'originalExam': 5,
            'originalQid': qnum,
            'domain': domain_name,
            'domainCode': domain_code,
            'topic': f"[Exam #5 - Q{qnum:02d}] {meta['title']}",
            'scenario': scenario,
            'questionType': q_type,
            'options': options,
            'correctAnswer': correct_ans,
            'explanation': {
                'verdict': verdict,
                'triggerConstraints': f"Practice Test #5 - Q{qnum:02d} | {domain_name}",
                'flawedMentalModel': meta['trap'],
                'coreMechanic': core_mechanic_html,
                'distractors': distractors,
                'heuristic': meta['takeaway'],
                'msLearnUrl': ms_url,
            }
        })

    out_js = '/home/actual/projects/az-104/exam_questions_errors_5.js'
    with open(out_js, 'w', encoding='utf-8') as f:
        f.write("// AZ-104 Master Error Gauntlet — Practice Test #5 (26 Missed Questions, Bluerock Case Study)\n")
        f.write("// Includes reconstructed exhibits, verified Microsoft Learn deep-dives, limits, and Shireen explanations.\n\n")
        f.write("window.AZ104_EXAM_ERRORS_5 = ")
        json.dump(items, f, indent=2, ensure_ascii=False)
        f.write(";\n")
    print(f"Generated {out_js} ({len(items)} questions, {os.path.getsize(out_js)/1024:.1f} KB)")
    return items


def build_master_guides(items):
    # Markdown Guide
    md_lines = [
        "# AZ-104 Practice Test #5 — Master Error Guide & Deep-Dive Notes (26 Missed Questions)",
        "",
        "**Score:** 64 / 90 (71% — Target: 80%+) | **Case Study:** Bluerock Consulting (14 Questions)  ",
        "**Launch Interactive Error Exam:** Open `exam_simulator.html?exam=errors5&mode=practice`",
        "",
        "---",
        "",
        "## Quick Answer: Bluerock `designs` vs `teamshare` (Q47 & Q48)",
        "- **Your Reasoning Check:** You picked `acctB only` for Q47 thinking `designs` (blob container) and `teamshare` (Azure file share) had to live in the **same storage account**.",
        "- **Why You Missed Q47:** The case study requires provisioning both resources with **Cool access tier** support, **NOT** co-locating them inside a single storage account!",
        "- **Result:** For `designs` (Blob container + Cool tier &mdash; Q47), **BOTH `acctB` (StorageV2) and `acctC` (BlobStorage)** work! Only `acctA` (legacy GPv1 &mdash; no tiers) and `acctD` (FileStorage &mdash; no blobs) are excluded. For `teamshare` (Azure Files + Cool tier &mdash; Q48), **`acctB` only** works.",
        "",
        "---",
        "",
        "## Weak-Area Master Reference Tables (Verified Against Microsoft Learn)",
        "",
        "### 1. Custom Domain DNS Verification: App Service (`asuid` TXT) vs Microsoft Entra ID (TXT or MX)",
        "| Service | Verification Record | Routing Record | Notes &amp; Plan Limits |",
        "| :--- | :--- | :--- | :--- |",
        "| **App Service (Subdomain)** e.g. `www.bluerock.com` | **TXT** `asuid.www` (or `asuid`) = Verification ID | **CNAME** `www` &rarr; `<app>.azurewebsites.net` | **MX is NEVER used for App Service.** |",
        "| **App Service (Root/Apex)** e.g. `bluerock.com` | **TXT** `asuid` = Verification ID | **A record** `@` &rarr; Inbound IP | DNS forbids standard CNAME on root/apex. |",
        "| **Microsoft Entra ID** Tenant Domain | **TXT** (`MS=...`) **OR** **MX** | N/A | This is why you remembered MX — it applies to Entra ID tenants only! |",
        "",
        "- **App Service Plan Custom Domain & Autoscale Limits:** Free (**F1**) = 0 custom domains, no autoscale | Shared (**D1**) = custom domains (Windows), no autoscale | Basic (**B1–B3**) = custom domains, manual scale max **3** instances (NO autoscale) | **Standard (S1–S3)** = custom domains + autoscale rules up to **10** instances + 5 slots.",
        "",
        "### 2. Containers: ACI `restartPolicy` & Autoscaling Support",
        "- **ACI `restartPolicy`:** `Always` (default — restarts even on exit code 0), `OnFailure` (auto-restarts ONLY on non-zero crash; stops cleanly on exit 0), `Never` (never restarts on normal exit).",
        "- **Container Autoscaling:** ACI has **NO built-in autoscaling**! Use **Azure Container Apps** (KEDA event/HTTP autoscaling down to 0) or **Azure App Service** (Standard S1+ autoscale rules).",
        "",
        "### 3. Azure Monitor Alerts, Action Groups, Alert Processing Rules & Exact Number Limits",
        "- **Core Objects:** **Alert Rule** fires (`Fired`/`Resolved`); **Action Group** notifies (Email/SMS/Voice/Push/Webhook/Runbook); **Alert Processing Rules** (formerly action rules) post-process fired alerts to **suppress** (maintenance windows) or **add** action groups by scope/severity (`Sev0`–`Sev4`).",
        "- **User Response States (Q61):** `New` &harr; `Acknowledged` &harr; `Closed` — bidirectional! Even `Closed` can be reopened to `New` or `Acknowledged`.",
        "- **Action Group Rate Limits (Production):**",
        "  - **Email:** **100 emails/hour** per email address per region (1,000 actions/AG; ARM role: 10/AG, 100/hr). Wait: 1/min = 60/hr &le; 100 &rArr; **60 emails delivered** (Q8).",
        "  - **SMS:** **1 SMS every 5 minutes (= 12/hour max)** per phone number globally across all subscriptions (10 actions/AG). Wait: 1/min &rArr; capped at **12 SMS/hr** (Q9).",
        "  - **Voice:** **1 voice call every 5 minutes (= 12/hour max)** per phone number (10 actions/AG).",
        "  - **Azure App Push:** 10 actions/AG. Global sub cap = **300 notifications/min/region**; per rule = **100/5 min/region**; max **5 Action Groups/rule**.",
        "- **Subscription & Retention Limits:**",
        "  - Active Rules/Sub: **5,000** Metric, **5,000** Log Search (max **100** at 1-min frequency), **100** Activity Log (hard limit!), **1,000** Alert Processing Rules.",
        "  - Retention: Platform Metrics = **93 days**; Fired Alerts = **30 days**; Log Analytics default = **30 days** (`AzureActivity` = **90 days**), max interactive = **730 days**, max archive total = **12 years**; Diagnostic Settings = **5 max per Azure resource**.",
        "",
        "### 4. Network Watcher & Observability Ecosystem Comparison",
        "| Tool | What It Does | Requirements / Limits |",
        "| :--- | :--- | :--- |",
        "| **Traffic Analytics** | Visualizes NSG/VNet flow logs (top talkers, geo map, malicious IPs). | Needs **Storage Account** + **Log Analytics Workspace** (NOT Sentinel or Workbooks!). |",
        "| **Connection Monitor** | Continuous synthetic reachability, RTT latency &amp; packet-loss probes. | Does NOT inspect actual traffic contents (hence Q36 = **No**). |",
        "| **Packet Capture** | Captures real packets (`.cap`) on VM NICs to inspect all traffic. | Standard max **18,000 sec (5 hours)** / 1 GB (fit for 3h window!); Continuous = max **7 days**. |",
        "| **Microsoft Sentinel** | Cloud-native **SIEM &amp; SOAR** (security threat hunting/incidents/playbooks) on top of Log Analytics. | Security platform — not required for Traffic Analytics. |",
        "| **Azure Monitor Workbooks** | Interactive visual report/dashboard canvas over logs &amp; metrics. | Visualization only — does not collect raw traffic flows. |",
        "| **Azure Automation Runbooks** | Executes PowerShell/Python automation &amp; remediation scripts via schedule, webhook, or alert action group. | Automation/remediation engine. |",
        "",
        "### 5. Azure Storage Redundancy, Account Kinds, Encryption Scopes, Object Replication & AzCopy",
        "- **Redundancy Copies & Durability:** `LRS` = **3 copies** (1 DC, 11 nines) | `ZRS` = **3 copies** (3 AZs, 12 nines) | `GRS`/`RA-GRS` = **6 copies** (3 Primary LRS + 3 Secondary LRS, 16 nines) | `GZRS`/`RA-GZRS` = **6 copies** (3 Primary ZRS + 3 Secondary LRS, 16 nines).",
        "- **GPv1 (`Storage`) Legacy Trap:** Supports Blobs, Files, Queues, Tables — but **NO access tiering (Hot/Cool/Cold/Archive)** and **NO Lifecycle Management**. `BlobStorage` has Cool/Archive blobs but **NO Azure Files** and **NO Object Replication**. `FileStorage` is Premium SSD files only (no blobs, no Cool tier).",
        "- **Encryption Scopes (Q42):** **Blob containers &amp; individual blobs ONLY** — never Files, Tables, or Queues.",
        "- **Object Replication (Q51):** Source &amp; Dest MUST both be **`StorageV2`** or **`BlockBlobStorage`** + **Blob Versioning** ON (both) + **Change Feed** ON (source) + Block blobs only.",
        "- **AzCopy v10 Auth (Q29 &amp; Q30):** Blob-to-Blob (same tenant) supports OAuth or SAS; **Blob &rarr; Azure Files requires SAS tokens on BOTH endpoints**.",
        "- **Azure Files AD DS RBAC (Q88):** Computer accounts (`Computer1`) CANNOT hold Azure RBAC roles (`Storage File Data SMB Share Reader`) — use Default Share-Level Permission + Windows NTFS ACLs.",
        "",
        "### 6. On-Prem Connectivity, Route Tables (UDRs), Gateways, Peering & Service Endpoints",
        "- **Route Tables (Q17):** Attach to **Subnets ONLY** (1 RT per subnet; never VNet or NIC). Priority on identical prefix: **UDR &gt; BGP &gt; System Route** (longest-prefix match wins first). Limits: **400 routes/table** (1,000 w/ AVNM), **200 route tables/region/sub** baseline.",
        "- **`GatewaySubnet` Rules:** Must be named `GatewaySubnet`. **`/27` or larger** strongly recommended (`/29` Basic-only legacy trap blocks AZ SKUs &amp; ER+VPN coexistence). **NO NSGs allowed** on GatewaySubnet. Keep BGP route propagation enabled.",
        "- **VPN Gateway & ExpressRoute Limits:** `VpnGw1–3` max **30** S2S tunnels; `VpnGw4–5` max **100** S2S tunnels (Virtual WAN for >100). Forced tunneling uses BGP `0.0.0.0/0` or PowerShell Default Site. Coexisting ER + VPN Gateway requires non-Basic SKUs, `/27+` subnet, and VPN ASN = **`65515`**.",
        "- **VNet Peering (Q55):** **Non-transitive** (max **500 peerings/VNet**, works cross-region &amp; cross-tenant). NSG `VirtualNetwork` service tag covers peered VNets.",
        "- **Service Endpoints (Q43):** **1** `Microsoft.Storage` endpoint covers all same-region storage accounts on a subnet. **Microsoft Entra ID requires 0 service endpoints.**",
        "",
        "---",
        "",
        "## All 26 Missed Questions — Verdict &amp; Shireen Explanation Index",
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

    out_md = '/home/actual/projects/az-104/exam5_master_error_guide.md'
    with open(out_md, 'w', encoding='utf-8') as f:
        f.write('\n'.join(md_lines))
    print(f"Generated {out_md}")

    # Rich HTML Guide
    deep_dive_sections = [
        ("1. App Service Custom Domains vs Entra ID DNS (`asuid` TXT vs MX)", DEEP_DIVES['custom_domain_dns']),
        ("2. Azure Container Instances vs Container Apps & App Service Scaling", DEEP_DIVES['aci_architecture']),
        ("3. Azure Monitor Alerts, Action Groups, Processing Rules & All Rate/Number Limits", DEEP_DIVES['monitor_alerts_limits']),
        ("4. Network Watcher (Traffic Analytics vs Connection Monitor vs Packet Capture vs Sentinel)", DEEP_DIVES['network_watcher_ecosystem']),
        ("5. Storage Redundancy, GPv1 Legacy Limits, Encryption Scopes, AzCopy & Bluerock designs/teamshare", DEEP_DIVES['storage_redundancy_kinds'] + DEEP_DIVES['storage_security_azcopy']),
        ("6. Route Tables (UDRs), GatewaySubnet, VPN/ExpressRoute, Peering & Service Endpoints", DEEP_DIVES['routing_udr_gateways']),
        ("7. Governance, Backup Restore, ARM Deployment Scopes, VMSS Maintenance, SSPR & ADE KEK", DEEP_DIVES['governance_compute_ops']),
    ]

    q_cards_html = []
    def render_guide_scenario(s):
        s = re.sub(
            r'```(?:json|powershell)?\n([\s\S]*?)```',
            lambda m: f'<pre style="background:#0f172a;color:#e2e8f0;padding:0.85rem;border-radius:6px;overflow-x:auto;font-size:0.78rem;margin:0.5rem 0;"><code>{html.escape(m.group(1).strip())}</code></pre>',
            s
        )
        s = re.sub(r'\*\*([^*]+)\*\*', r'<strong>\1</strong>', s)
        return s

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
            <summary style="cursor:pointer;font-weight:700;color:#4f46e5;">🔍 View Shireen Khan Explanation &amp; MS Learn Link</summary>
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
  <title>AZ-104 Exam #5 Master Error Guide (26 Missed + Verified Limits)</title>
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
      <div style="font-size:0.8rem;color:#93c5fd;font-weight:700;text-transform:uppercase;letter-spacing:0.06em;">Practice Test #5 &bull; Bluerock Consulting Case Study &bull; 64/90 (71%)</div>
      <h1 style="margin:0.35rem 0 0.5rem;font-size:1.65rem;">AZ-104 Exam #5 Master Error Guide &amp; Verified Reference Notes</h1>
      <p style="margin:0;color:#cbd5e1;font-size:0.9rem;">All 26 incorrect questions with reconstructed exhibits, Microsoft Learn verified number limits, edge cases, and Shireen explanations.</p>
      <div class="nav-row">
        <a class="btn btn-red" href="exam_simulator.html?exam=errors5&mode=practice">🚨 Launch Practice Exam #5 Errors (26Q Interactive)</a>
        <a class="btn btn-light" href="index.html">🏠 Back to Study Hub</a>
      </div>
    </header>

    <section class="card" style="border-left:4px solid #0284c7;background:#f0f9ff;">
      <h2 style="margin-top:0;font-size:1.1rem;color:#0369a1;">📌 Your Q47 Question Answered: Why <code>designs</code> &amp; <code>teamshare</code> Did NOT Need the Same Account</h2>
      <p style="margin-bottom:0;font-size:0.88rem;color:#0c4a6e;">
        You chose <code>acctB only</code> for <strong>Q47 (<code>designs</code>)</strong> thinking the Bluerock case study forced <code>designs</code> (blob container) and <code>teamshare</code> (file share) into the same storage account.
        <strong>In reality:</strong> the technical requirements simply require <em>both</em> to support the <strong>Cool access tier</strong> &mdash; NOT live in the same storage account.
        So Q47 evaluates <code>designs</code> alone (<code>acctB</code> StorageV2 + <code>acctC</code> BlobStorage), while Q48 evaluates <code>teamshare</code> alone (<code>acctB</code> only, since <code>acctC</code> has no Files and <code>acctD</code>/<code>acctA</code> have no Cool tier).
      </p>
    </section>

    <h2 style="margin:1.5rem 0 0.75rem;">📚 Weak-Area Deep-Dive Master Reference Modules</h2>
    {''.join([f'<section class="card"><h3 style="margin-top:0;font-size:1.05rem;">{html.escape(title)}</h3>{body}</section>' for title, body in deep_dive_sections])}

    <h2 style="margin:1.75rem 0 0.75rem;">🧩 All 26 Missed Questions — Full Exhibit &amp; Shireen Dissection</h2>
    {''.join(q_cards_html)}
  </div>
</body>
</html>
"""
    out_html = '/home/actual/projects/az-104/exam5_master_error_guide.html'
    with open(out_html, 'w', encoding='utf-8') as f:
        f.write(guide_html)
    print(f"Generated {out_html}")


if __name__ == '__main__':
    items = build_js_exam()
    build_master_guides(items)
