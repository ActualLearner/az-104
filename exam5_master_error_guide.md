# AZ-104 Practice Test #5 — Master Error Guide & Deep-Dive Notes (26 Missed Questions)

**Score:** 64 / 90 (71% — Target: 80%+) | **Case Study:** Bluerock Consulting (14 Questions)  
**Launch Interactive Error Exam:** Open `exam_simulator.html?exam=errors5&mode=practice`

---

## Quick Answer: Bluerock `designs` vs `teamshare` (Q47 & Q48)
- **Your Reasoning Check:** You picked `acctB only` for Q47 thinking `designs` (blob container) and `teamshare` (Azure file share) had to live in the **same storage account**.
- **Why You Missed Q47:** The case study requires provisioning both resources with **Cool access tier** support, **NOT** co-locating them inside a single storage account!
- **Result:** For `designs` (Blob container + Cool tier &mdash; Q47), **BOTH `acctB` (StorageV2) and `acctC` (BlobStorage)** work! Only `acctA` (legacy GPv1 &mdash; no tiers) and `acctD` (FileStorage &mdash; no blobs) are excluded. For `teamshare` (Azure Files + Cool tier &mdash; Q48), **`acctB` only** works.

---

## Weak-Area Master Reference Tables (Verified Against Microsoft Learn)

### 1. Custom Domain DNS Verification: App Service (`asuid` TXT) vs Microsoft Entra ID (TXT or MX)
| Service | Verification Record | Routing Record | Notes &amp; Plan Limits |
| :--- | :--- | :--- | :--- |
| **App Service (Subdomain)** e.g. `www.bluerock.com` | **TXT** `asuid.www` (or `asuid`) = Verification ID | **CNAME** `www` &rarr; `<app>.azurewebsites.net` | **MX is NEVER used for App Service.** |
| **App Service (Root/Apex)** e.g. `bluerock.com` | **TXT** `asuid` = Verification ID | **A record** `@` &rarr; Inbound IP | DNS forbids standard CNAME on root/apex. |
| **Microsoft Entra ID** Tenant Domain | **TXT** (`MS=...`) **OR** **MX** | N/A | This is why you remembered MX — it applies to Entra ID tenants only! |

- **App Service Plan Custom Domain & Autoscale Limits:** Free (**F1**) = 0 custom domains, no autoscale | Shared (**D1**) = custom domains (Windows), no autoscale | Basic (**B1–B3**) = custom domains, manual scale max **3** instances (NO autoscale) | **Standard (S1–S3)** = custom domains + autoscale rules up to **10** instances + 5 slots.

### 2. Containers: ACI `restartPolicy` & Autoscaling Support
- **ACI `restartPolicy`:** `Always` (default — restarts even on exit code 0), `OnFailure` (auto-restarts ONLY on non-zero crash; stops cleanly on exit 0), `Never` (never restarts on normal exit).
- **Container Autoscaling:** ACI has **NO built-in autoscaling**! Use **Azure Container Apps** (KEDA event/HTTP autoscaling down to 0) or **Azure App Service** (Standard S1+ autoscale rules).

### 3. Azure Monitor Alerts, Action Groups, Alert Processing Rules & Exact Number Limits
- **Core Objects:** **Alert Rule** fires (`Fired`/`Resolved`); **Action Group** notifies (Email/SMS/Voice/Push/Webhook/Runbook); **Alert Processing Rules** (formerly action rules) post-process fired alerts to **suppress** (maintenance windows) or **add** action groups by scope/severity (`Sev0`–`Sev4`).
- **User Response States (Q61):** `New` &harr; `Acknowledged` &harr; `Closed` — bidirectional! Even `Closed` can be reopened to `New` or `Acknowledged`.
- **Action Group Rate Limits (Production):**
  - **Email:** **100 emails/hour** per email address per region (1,000 actions/AG; ARM role: 10/AG, 100/hr). Wait: 1/min = 60/hr &le; 100 &rArr; **60 emails delivered** (Q8).
  - **SMS:** **1 SMS every 5 minutes (= 12/hour max)** per phone number globally across all subscriptions (10 actions/AG). Wait: 1/min &rArr; capped at **12 SMS/hr** (Q9).
  - **Voice:** **1 voice call every 5 minutes (= 12/hour max)** per phone number (10 actions/AG).
  - **Azure App Push:** 10 actions/AG. Global sub cap = **300 notifications/min/region**; per rule = **100/5 min/region**; max **5 Action Groups/rule**.
- **Subscription & Retention Limits:**
  - Active Rules/Sub: **5,000** Metric, **5,000** Log Search (max **100** at 1-min frequency), **100** Activity Log (hard limit!), **1,000** Alert Processing Rules.
  - Retention: Platform Metrics = **93 days**; Fired Alerts = **30 days**; Log Analytics default = **30 days** (`AzureActivity` = **90 days**), max interactive = **730 days**, max archive total = **12 years**; Diagnostic Settings = **5 max per Azure resource**.

### 4. Network Watcher & Observability Ecosystem Comparison
| Tool | What It Does | Requirements / Limits |
| :--- | :--- | :--- |
| **Traffic Analytics** | Visualizes NSG/VNet flow logs (top talkers, geo map, malicious IPs). | Needs **Storage Account** + **Log Analytics Workspace** (NOT Sentinel or Workbooks!). |
| **Connection Monitor** | Continuous synthetic reachability, RTT latency &amp; packet-loss probes. | Does NOT inspect actual traffic contents (hence Q36 = **No**). |
| **Packet Capture** | Captures real packets (`.cap`) on VM NICs to inspect all traffic. | Standard max **18,000 sec (5 hours)** / 1 GB (fit for 3h window!); Continuous = max **7 days**. |
| **Microsoft Sentinel** | Cloud-native **SIEM &amp; SOAR** (security threat hunting/incidents/playbooks) on top of Log Analytics. | Security platform — not required for Traffic Analytics. |
| **Azure Monitor Workbooks** | Interactive visual report/dashboard canvas over logs &amp; metrics. | Visualization only — does not collect raw traffic flows. |
| **Azure Automation Runbooks** | Executes PowerShell/Python automation &amp; remediation scripts via schedule, webhook, or alert action group. | Automation/remediation engine. |

### 5. Azure Storage Redundancy, Account Kinds, Encryption Scopes, Object Replication & AzCopy
- **Redundancy Copies & Durability:** `LRS` = **3 copies** (1 DC, 11 nines) | `ZRS` = **3 copies** (3 AZs, 12 nines) | `GRS`/`RA-GRS` = **6 copies** (3 Primary LRS + 3 Secondary LRS, 16 nines) | `GZRS`/`RA-GZRS` = **6 copies** (3 Primary ZRS + 3 Secondary LRS, 16 nines).
- **GPv1 (`Storage`) Legacy Trap:** Supports Blobs, Files, Queues, Tables — but **NO access tiering (Hot/Cool/Cold/Archive)** and **NO Lifecycle Management**. `BlobStorage` has Cool/Archive blobs but **NO Azure Files** and **NO Object Replication**. `FileStorage` is Premium SSD files only (no blobs, no Cool tier).
- **Encryption Scopes (Q42):** **Blob containers &amp; individual blobs ONLY** — never Files, Tables, or Queues.
- **Object Replication (Q51):** Source &amp; Dest MUST both be **`StorageV2`** or **`BlockBlobStorage`** + **Blob Versioning** ON (both) + **Change Feed** ON (source) + Block blobs only.
- **AzCopy v10 Auth (Q29 &amp; Q30):** Blob-to-Blob (same tenant) supports OAuth or SAS; **Blob &rarr; Azure Files requires SAS tokens on BOTH endpoints**.
- **Azure Files AD DS RBAC (Q88):** Computer accounts (`Computer1`) CANNOT hold Azure RBAC roles (`Storage File Data SMB Share Reader`) — use Default Share-Level Permission + Windows NTFS ACLs.

### 6. On-Prem Connectivity, Route Tables (UDRs), Gateways, Peering & Service Endpoints
- **Route Tables (Q17):** Attach to **Subnets ONLY** (1 RT per subnet; never VNet or NIC). Priority on identical prefix: **UDR &gt; BGP &gt; System Route** (longest-prefix match wins first). Limits: **400 routes/table** (1,000 w/ AVNM), **200 route tables/region/sub** baseline.
- **`GatewaySubnet` Rules:** Must be named `GatewaySubnet`. **`/27` or larger** strongly recommended (`/29` Basic-only legacy trap blocks AZ SKUs &amp; ER+VPN coexistence). **NO NSGs allowed** on GatewaySubnet. Keep BGP route propagation enabled.
- **VPN Gateway & ExpressRoute Limits:** `VpnGw1–3` max **30** S2S tunnels; `VpnGw4–5` max **100** S2S tunnels (Virtual WAN for >100). Forced tunneling uses BGP `0.0.0.0/0` or PowerShell Default Site. Coexisting ER + VPN Gateway requires non-Basic SKUs, `/27+` subnet, and VPN ASN = **`65515`**.
- **VNet Peering (Q55):** **Non-transitive** (max **500 peerings/VNet**, works cross-region &amp; cross-tenant). NSG `VirtualNetwork` service tag covers peered VNets.
- **Service Endpoints (Q43):** **1** `Microsoft.Storage` endpoint covers all same-region storage accounts on a subnet. **Microsoft Entra ID requires 0 service endpoints.**

---

## All 26 Missed Questions — Verdict &amp; Shireen Explanation Index

### [Exam #5 - Q04] App Service Custom Domain Ownership Verification (asuid TXT vs MX vs A) (`Domain 4: Implement and manage virtual networking`)
- **Correct Answer:** **A** — Create a TXT record named asuid that includes the domain verification identifier.
- **Candidate Trap:** Confusing App Service custom domain verification (always asuid TXT) with A/CNAME routing records or Entra ID (TXT/MX).
- **Golden Rule:** App Service verification = asuid TXT record first. Subdomain routing = CNAME; Root/Apex routing = A record. Entra ID domain = TXT or MX.
- **Shireen Breakdown:** Create a TXT record named asuid that includes the domain verification identifier is correct because, to verify a custom domain for an Azure web app, you first need to create a TXT record with the name asuid in the DNS zone of your domain. This TXT record should contain the domain verification ID provided by Azure. This step is essential to prove ownership of the domain before configuring it to point to the Azure web app.  Create a TXT record named www.bluerock.com with a value pointing to bluerock.azurewebsites.net is incorrect because a TXT record with this configuration will not verify domain ownership. The asuid TXT record with the verification ID is required for domain verification.  Create a CNAME record named asuid that includes the domain verification identifier is incorrect because a TXT record (not a CNAME) is required for domain verification purposes.  Create A records for www.bluerock.com and asuid.bluerock.com is incorrect because A records are not used for domain verification. A TXT record with asuid is required for the initial verification step.
- **Reference:** https://learn.microsoft.com/en-us/azure/app-service/app-service-web-tutorial-custom-domain

### [Exam #5 - Q06] Azure Container Instances (ACI) ARM restartPolicy: OnFailure (`Domain 3: Deploy and manage Azure compute resources`)
- **Correct Answer:** **A** — the container instance will restart automatically
- **Candidate Trap:** Thinking OnFailure requires manual action or full redeployment when a container crashes.
- **Golden Rule:** ACI restartPolicy: Always = restart even on exit 0; OnFailure = auto-restart only on crash/non-zero exit; Never = run once.
- **Shireen Breakdown:** the container instance will restart automatically is correct because the template specifies a restart policy of "OnFailure", which means that if the application within the container (in this case, Internet Information Services or IIS) fails, the container instance will automatically restart.  the container instance will restart only through a manual action is incorrect because the "OnFailure" restart policy ensures that the container restarts automatically upon a failure.  the container instance must be redeployed is incorrect because the container does not need to be redeployed; it will automatically restart based on the defined restart policy.
- **Reference:** https://learn.microsoft.com/en-us/azure/container-instances/container-instances-restart-policy

### [Exam #5 - Q07] Network Watcher Traffic Analytics Prerequisites (Storage + Log Analytics) (`Domain 5: Monitor and maintain Azure resources`)
- **Correct Answer:** **A, C** — a storage account ; a Log Analytics workspace
- **Candidate Trap:** Selecting Azure Monitor Workbooks (visualization only) or Microsoft Sentinel (SIEM) instead of the raw Storage Account + Log Analytics Workspace pipeline.
- **Golden Rule:** Traffic Analytics needs exactly 2 resources: Storage Account (stores raw flow logs) + Log Analytics Workspace (analyzes flows). Workbooks only draw charts.
- **Shireen Breakdown:** a storage account is correct because Traffic Analytics in Azure Network Watcher requires a storage account to store NSG flow logs. These logs capture information about the traffic to and from virtual machines, which Traffic Analytics uses for analysis.  a Log Analytics workspace is correct because Traffic Analytics processes the data collected from NSG flow logs and stores it in a Log Analytics workspace. This workspace allows you to query and analyze the traffic data collected by Traffic Analytics.  a Microsoft Sentinel workspace is incorrect because while Microsoft Sentinel can integrate with Log Analytics for security purposes, it is not required specifically for Traffic Analytics in Azure Network Watcher.  a Data Collection Rule (DCR) in Azure Monitor is incorrect because DCRs are used for configuring data collection in Azure Monitor but are not required for setting up Traffic Analytics.  an Azure Monitor workbook is incorrect because an Azure Monitor workbook provides visualization for data already collected in Azure Monitor or Log Analytics but is not a requirement for enabling Traffic Analytics.
- **Reference:** https://learn.microsoft.com/en-us/azure/network-watcher/traffic-analytics

### [Exam #5 - Q08] Azure Monitor Action Group Email Rate Limit vs 1-Minute Alert Frequency (`Domain 5: Monitor and maintain Azure resources`)
- **Correct Answer:** **E** — 60
- **Candidate Trap:** Confusing the 1 SMS per 5 minutes cap (12/hour) with Email throttling or thinking alerts suppress duplicate emails below 100/hr.
- **Golden Rule:** Production Email limit = 100/hour per address/region. 1 alert/min = 60/hour -> all 60 emails arrive.
- **Shireen Breakdown:** 60 is correct because the alert rule Alert1 is set to trigger every minute. Since there are 60 minutes in an hour, Alert1 will trigger 60 times in one hour. Each time the alert is triggered, it sends an email based on the configured action group.
- **Reference:** https://learn.microsoft.com/en-us/azure/azure-monitor/alerts/action-groups

### [Exam #5 - Q09] Azure Monitor Action Group SMS Rate Limit (1 SMS Every 5 Minutes = 12/Hour) (`Domain 5: Monitor and maintain Azure resources`)
- **Correct Answer:** **D** — 12
- **Candidate Trap:** Assuming SMS notifies on every 1-minute alert trigger (60/hr) just like Email, or assuming 0.
- **Golden Rule:** SMS and Voice calls are rate-limited to 1 every 5 minutes per phone number = max 12/hour.
- **Shireen Breakdown:** 12 is correct because, although Alert1 is configured to trigger every minute (which would normally result in 60 alerts per hour), Azure imposes a limit of one SMS notification every 5 minutes. Due to this restriction, only 12 SMS messages will be sent per hour (one SMS every 5 minutes).
- **Reference:** https://learn.microsoft.com/en-us/azure/azure-monitor/alerts/action-groups

### [Exam #5 - Q12] Azure VM Backup Restore — Minimizing Service Downtime (`Domain 5: Monitor and maintain Azure resources`)
- **Correct Answer:** **B** — Restore VM1 by using the Create new restore configuration option.
- **Candidate Trap:** Choosing Replace existing, which shuts down/overwrites the running VM disks during restoration.
- **Golden Rule:** Minimize downtime during VM restore -> Create new (not Replace existing). Notice also: instant snapshots only kept 5 days, so 8-day restore reads from vault storage.
- **Shireen Breakdown:** Restore VM1 by using the Create new restore configuration option is correct because it allows you to recover VM1 to a previous state from eight days ago without affecting the existing VM. This approach minimizes downtime as it creates a new VM instance based on the backup from eight days ago, enabling you to test and verify the restored version separately before making it live if needed.  Delete VM1 is incorrect because deleting VM1 would not be required to perform the restore operation and would lead to unnecessary downtime and data loss.  Deallocate VM1 is incorrect because deallocating VM1 is unnecessary for restoring from a backup. This option does not achieve the goal of recovering to a specific point in time.  Restore VM1 by using the Replace existing restore configuration option is incorrect because using the replace option would overwrite the current VM, causing downtime while the restore is performed. This does not align with the goal of minimizing downtime.
- **Reference:** https://learn.microsoft.com/en-us/azure/backup/backup-azure-arm-restore-vms

### [Exam #5 - Q14] Azure Storage Locally-Redundant Storage (LRS) Minimum Copy Count (`Domain 2: Implement and manage storage`)
- **Correct Answer:** **C** — 3
- **Candidate Trap:** Guessing 2 copies instead of Azure's minimum 3 synchronous replicas.
- **Golden Rule:** LRS = 3 copies (1 DC, 11 9s); ZRS = 3 copies (3 AZs, 12 9s); GRS & GZRS = 6 copies total (16 9s).
- **Shireen Breakdown:** 3 is correct because the storage account is using Locally-redundant storage (LRS), which replicates data three times within a single data center in the selected region. This ensures that there are three copies of the data, providing local redundancy in case of hardware failures.
- **Reference:** https://learn.microsoft.com/en-us/azure/storage/common/storage-redundancy

### [Exam #5 - Q17] Azure User-Defined Route Table (RT1) Attachment Scope (`Domain 4: Implement and manage virtual networking`)
- **Correct Answer:** **B** — Subnet1 only
- **Candidate Trap:** Thinking Route Tables can attach to VNets or individual NICs (like NSGs attach to Subnets OR NICs).
- **Golden Rule:** Route Tables attach to SUBNETS ONLY (1 RT per subnet). NSGs attach to Subnets OR NICs.
- **Shireen Breakdown:** Subnet1 only is the correct answer because in Azure, route tables (like RT1) can only be associated with subnets, not with virtual networks (VNet1) or network interfaces (NIC1). When you associate a route table with a subnet, all resources (like virtual machines) within that subnet use the custom routes defined in the route table.  VNet1 cannot be directly associated with a route table. Instead, route tables are applied at the subnet level within a virtual network.  NIC1 (network interface) cannot be associated with a route table either.
- **Reference:** https://learn.microsoft.com/en-us/azure/virtual-network/virtual-networks-udr-overview

### [Exam #5 - Q18] Container Services Supporting Built-In Demand-Based Autoscaling (`Domain 3: Deploy and manage Azure compute resources`)
- **Correct Answer:** **C** — Azure Container Apps or Azure App Service only
- **Candidate Trap:** Assuming Azure Container Instances (ACI) has native autoscale rules like Kubernetes or App Service.
- **Golden Rule:** Built-in container autoscaling = Container Apps & App Service (and AKS), NEVER raw Azure Container Instances.
- **Shireen Breakdown:** Azure Container Apps or Azure App Service only is the correct answer here. Both Azure Container Apps and Azure App Service provide built-in autoscaling capabilities for containers based on demand, such as HTTP requests or CPU usage. These services can automatically scale out or in depending on the workload.  Azure Container Instances only is incorrect because it does not have built-in autoscaling. It allows you to run containers but requires manual scaling.  Azure Container Apps, Azure Container Instances, or Azure App Service is incorrect because Azure Container Instances does not support automatic scaling.
- **Reference:** https://learn.microsoft.com/en-us/azure/container-apps/scale-app?pivots=azure-cli

### [Exam #5 - Q29] AzCopy Blob-to-File-Share Source Authentication (SAS Required) (`Domain 2: Implement and manage storage`)
- **Correct Answer:** **D** — A shared access signature (SAS) token
- **Candidate Trap:** Selecting OAuth/Entra ID because storage1 has Microsoft Entra auth enabled and hosts blobs.
- **Golden Rule:** AzCopy Blob -> File Share server-side transfer: use SAS tokens on BOTH source blob container and destination file share.
- **Shireen Breakdown:** A Shared Access Signature (SAS) token is correct because in this scenario, AzCopy requires a SAS token for copying a blob from a container that has "No public access" set. The SAS token provides limited, scoped permissions, allowing access only to the specific blob container and file share, ensuring secure data transfer between storage resources. This approach adheres to the principle of least privilege by not exposing full access to the storage account.  OAuth is incorrect because OAuth cannot be used as the source URL for copying from a blob container to a file share. OAuth is suitable for blob-to-blob copies but not when file shares are involved.  Anonymous is incorrect because public access is disabled on the container, so a SAS token or other authentication method is required.  A Storage Account Access key is incorrect because it grants broader permissions than necessary, covering the entire storage account, which goes against the principle of least privilege and poses a security risk for this specific transfer.
- **Reference:** https://docs.microsoft.com/en-us/azure/storage/common/storage-use-azcopy-v10

### [Exam #5 - Q30] AzCopy Azure File Share Destination Authentication (SAS Required) (`Domain 2: Implement and manage storage`)
- **Correct Answer:** **D** — A shared access signature (SAS) token
- **Candidate Trap:** Picking Anonymous or thinking Entra ID covers share-to-blob/blob-to-share AzCopy operations.
- **Golden Rule:** Azure Files in AZ-104 AzCopy scenarios -> SAS token (never Anonymous, never Account Key, OAuth only works Blob<->Blob).
- **Shireen Breakdown:** A shared access signature (SAS) token is correct because Azure File shares only support SAS as an authentication method for all operations when using AzCopy. This ensures secure access and aligns with the access control requirements for file shares in AzCopy operations.  OAuth, Anonymous, and A storage account access key are incorrect because Azure File shares exclusively support SAS for all types of operations with AzCopy. Therefore, these methods cannot be used in this scenario.
- **Reference:** https://docs.microsoft.com/en-us/azure/storage/common/storage-use-azcopy-v10

### [Exam #5 - Q36] Network Watcher Connection Monitor vs Packet Capture (`Domain 5: Monitor and maintain Azure resources`)
- **Correct Answer:** **B** — No
- **Candidate Trap:** Seeing "continuous 3-hour window" and picking Connection Monitor because "continuous" sounds right.
- **Golden Rule:** Inspect actual network traffic -> Packet Capture (up to 5 hrs standard / 7 days continuous) or NSG/VNet Flow Logs + Traffic Analytics; Latency/up-down probes -> Connection Monitor.
- **Shireen Breakdown:** No is correct because Connection Monitor in Azure Network Watcher is primarily used to monitor connectivity status and latency between two endpoints rather than to inspect the content of network traffic. It provides insights into the connection quality, including packet loss and response time, but it does not capture or analyze all network traffic between VM1 and VM2. For inspecting all network traffic, you would need to use Packet Capture in Azure Network Watcher, which allows you to capture network traffic for deeper inspection.
- **Reference:** https://docs.microsoft.com/en-us/azure/network-watcher/connection-monitor

### [Exam #5 - Q42] Azure Storage Encryption Scopes — Supported Services (`Domain 2: Implement and manage storage`)
- **Correct Answer:** **B** — containers only
- **Candidate Trap:** Assuming Encryption Scopes apply account-wide to File shares, Tables, and Queues.
- **Golden Rule:** Encryption Scopes = Containers & Blobs ONLY. Azure Files, Tables, Queues use account-level encryption only.
- **Shireen Breakdown:** containers only is correct because encryption scopes in Azure Storage are applicable to Azure Blob Storage and Data Lake Gen2 storage accounts. Since blobs are stored within containers, encryption scopes can be used to encrypt containers, but not other storage types such as file shares, tables, or queues.
- **Reference:** https://learn.microsoft.com/en-us/azure/storage/blobs/encryption-scope-manage?tabs=portal

### [Exam #5 - Q43] Minimum Service Endpoints for VNet Peering + Same-Region Storage + Entra ID (`Domain 4: Implement and manage virtual networking`)
- **Correct Answer:** **A** — 1
- **Candidate Trap:** Counting 1 endpoint for storage1, 1 for storage2, or adding one for Microsoft Entra ID.
- **Golden Rule:** 1 Service Endpoint (Microsoft.Storage) covers all same-region storage accounts on that subnet; Entra ID needs 0 Service Endpoints.
- **Shireen Breakdown:** 1 is correct because we can use 1 service endpoint for all storage accounts deployed in the same region. Apart from this, the service endpoint is not needed for Microsoft Entra, because VMs accessing Microsoft Entra users (e.g., for user management, authentication, or authorization purposes) relies on Microsoft Entra's authentication and authorization mechanisms, and it doesn't require a service endpoint. Microsoft Entra is a cloud-based identity and access management service that operates independently of a VNet's service endpoints.  Setting up a service endpoint for Microsoft Entra can be advantageous in specific situations, like when VMs require secure access to Microsoft Entra-related APIs. However, it's not mandatory for VMs to connect with Microsoft Entra users or entities.  While it's possible to use two service endpoints for two separate storage accounts, the question asks for the least number of endpoints necessary.
- **Reference:** https://docs.microsoft.com/en-us/azure/virtual-network/virtual-network-service-endpoints-overview

### [Exam #5 - Q47] Bluerock Case Study — Accounts Supporting "designs" (Cool Tier Blob Container) (`Domain 2: Implement and manage storage`)
- **Correct Answer:** **B** — acctB and acctC only
- **Candidate Trap:** Thinking Bluerock required designs (blob container) and teamshare (file share) inside the SAME storage account.
- **Golden Rule:** designs (Blob + Cool) = acctB (StorageV2) & acctC (BlobStorage). GPv1 (acctA) has NO tiers; FileStorage (acctD) has NO blobs.
- **Shireen Breakdown:** acctB and acctC only is the correct answer. acctB is a StorageV2 (general purpose v2) account, and acctC is a BlobStorage account. Both storage account types support blob containers and access tiering, including the Cool access tier required for the designs container.  acctA is a Storage (general purpose v1) account. Although it supports blob containers, it does not support blob access tiering. Because the planned configuration requires the designs container to use the Cool access tier, acctA cannot be used to meet the requirement.  acctD is a FileStorage account. FileStorage accounts are designed for Azure file shares and do not support blob containers. Therefore, acctD cannot be used to create designs.
- **Reference:** https://docs.microsoft.com/en-us/azure/storage/blobs/storage-blob-storage-tiers

### [Exam #5 - Q51] Bluerock Case Study — Object Replication Destination Storage Account for acctE (`Domain 2: Implement and manage storage`)
- **Correct Answer:** **B** — acctB
- **Candidate Trap:** Picking acctC (BlobStorage) because the feature replicates blobs.
- **Golden Rule:** Object Replication requires GPv2 (StorageV2) or BlockBlobStorage on BOTH ends (+ Versioning on both + Change Feed on source). Legacy BlobStorage does NOT support it!
- **Shireen Breakdown:** acctB is the correct answer because the planned change refers to configuring storage replication for the Blob service, which means enabling object replication between two storage accounts. Object replication requires both the source and destination accounts to be of the same type (either General-purpose v2 (StorageV2) or Premium BlockBlobStorage) and to have Blob versioning and change feed enabled. Since acctB meets these prerequisites, it can serve as the destination storage account for acctE.  acctA and acctC are incorrect because their configurations or account types do not align with the Blob service replication requirements, even if they provide access to multiple services.  acctD is incorrect because it is a FileStorage account that supports only the Azure Files service and cannot participate in Blob object replication.
- **Reference:** https://docs.microsoft.com/en-us/azure/storage/blobs/object-replication-overview

### [Exam #5 - Q55] Bluerock Case Study — Peered VNet ICMP Connectivity Through NSG Rules (`Domain 4: Implement and manage virtual networking`)
- **Correct Answer:** **A** — True
- **Candidate Trap:** Thinking BackendNSG blocks all traffic to HubVNet or only permits ICMP to 10.20.1.0/24.
- **Golden Rule:** Unless a custom Deny rule matches the protocol/port, default AllowVnetOutBound permits traffic across peered VNets (VirtualNetwork service tag).
- **Shireen Breakdown:** True is correct. AppVM2 is connected to CorpVNet/BackendSubnet, and AppVM3 is connected to HubVNet/MainSubnet. CorpVNet and HubVNet are directly peered, which provides network connectivity between resources in the two virtual networks.  Although BackendNSG is associated with BackendSubnet, its priority 200 rule denies only TCP port 3389 traffic. It does not deny ICMP traffic.  The priority 400 rule explicitly allows ICMP traffic from 10.20.2.0/24 to 10.20.1.0/24, but this rule does not block ICMP traffic to other destinations. Since there is no custom rule denying ICMP traffic from AppVM2 to AppVM3, the default AllowVnetOutBound rule permits traffic to the VirtualNetwork service tag, which includes peered virtual networks.  Therefore, ICMP traffic from AppVM2 to AppVM3 is allowed, and AppVM2 can ping AppVM3.
- **Reference:** https://docs.microsoft.com/en-us/azure/virtual-network/network-security-group-how-it-works

### [Exam #5 - Q61] Azure Monitor Alert User Response Transitions (Bidirectional Lifecycle) (`Domain 5: Monitor and maintain Azure resources`)
- **Correct Answer:** **D** — can be updated to either New or Acknowledged
- **Candidate Trap:** Assuming Closed is a permanent/terminal alert state that cannot be reopened.
- **Golden Rule:** Alert User Response (New <-> Acknowledged <-> Closed) moves freely in ANY direction, even after Closed.
- **Shireen Breakdown:** can be updated to either New or Acknowledged is the correct option because in Azure Monitor, an alert's status can be changed between New, Acknowledged, and Closed at any point based on the current state or requirement. Even if an alert is marked as Closed, it can be reopened and transitioned back to New or Acknowledged. This flexibility allows teams to revisit alerts and reassess their status as conditions change.
- **Reference:** https://learn.microsoft.com/en-us/azure/azure-monitor/alerts/alerts-overview

### [Exam #5 - Q63] PowerShell ARM Deployment Parameter for Target Resource Group (`Domain 1: Manage Azure identities and governance`)
- **Correct Answer:** **C** — -ResourceGroupName
- **Candidate Trap:** Confusing -Name (deployment history job name) with -ResourceGroupName (target resource group).
- **Golden Rule:** New-AzResourceGroupDeployment -ResourceGroupName <RG> -TemplateFile <file> -Mode Complete.
- **Shireen Breakdown:** -ResourceGroupName is the correct option because when deploying an Azure Resource Manager (ARM) template to a specific resource group using the New-AzResourceGroupDeployment command, the -ResourceGroupName parameter is used to specify the target resource group where resources will be deployed.       -Name is incorrect because this parameter is used to provide a deployment name, not a resource group name.    -QueryString is incorrect because it is not a valid parameter for specifying the target resource group in the context of New-AzResourceGroupDeployment.    -Tag is incorrect because it is used to assign metadata tags to resources, not to specify the resource group.
- **Reference:** https://learn.microsoft.com/en-us/powershell/module/az.resources/new-azresourcegroupdeployment

### [Exam #5 - Q68] ARM Storage Template Reading — Standard_LRS Location & Replication (`Domain 2: Implement and manage storage`)
- **Correct Answer:** **A** — True
- **Candidate Trap:** Seeing backup/protection properties (point-in-time restore, change feed, versioning) and missing that sku = Standard_LRS.
- **Golden Rule:** Read the sku.name and location fields first in storage ARM templates: Standard_LRS = 3 copies inside that single region.
- **Shireen Breakdown:** True is the correct answer because the sku property in the ARM template specifies:  "name": "Standard_LRS"  LRS (Locally Redundant Storage) ensures that three copies of the data are maintained within a single Azure region (East US in this case). These copies are stored synchronously across multiple fault domains and update domains within the same region to provide redundancy against hardware failures.      If regional redundancy was intended (e.g., data being replicated to another region), a different SKU like Geo-Redundant Storage (GRS) or Zone-Redundant Storage (ZRS) would have been specified instead of Standard_LRS.
- **Reference:** https://learn.microsoft.com/en-us/azure/storage/common/storage-redundancy

### [Exam #5 - Q72] Subscription-Level ARM Deployment -Location vs Template Resource Location (`Domain 3: Deploy and manage Azure compute resources`)
- **Correct Answer:** **B** — False
- **Candidate Trap:** Thinking New-AzSubscriptionDeployment -Location westus forces deployed resource groups into West US.
- **Golden Rule:** Subscription/MG deployment -Location flag = deployment metadata region only! Actual resource region comes from "location" inside the template.
- **Shireen Breakdown:** False is the correct answer here. The ARM template defines the creation of resource groups using the Microsoft.Resources/resourceGroups type and specifies the "location": "eastus" inside the resource definition. This means all resource groups created by the template, including RG3, are created in the East US region.   While the deployment is executed using the command:  New-AzSubscriptionDeployment -Location westus -TemplateFile deploy.json  the -Location westus argument only defines the deployment metadata region, not the region of the resources being deployed. The actual resource group location is explicitly defined in the template as "eastus".
- **Reference:** https://learn.microsoft.com/en-us/azure/

### [Exam #5 - Q73] High Availability During Planned Maintenance — 9 Needed, >= 8 Always Up (`Domain 3: Deploy and manage Azure compute resources`)
- **Correct Answer:** **B** — Create a single virtual machine scale set configured with 10 VM instances.
- **Candidate Trap:** Choosing a 10-UD / 1-Fault-Domain Availability Set over a 10-instance VMSS (5 FDs & 5 UDs by default).
- **Golden Rule:** VMSS default = 5 Update Domains (updated 1 at a time) & 5 Fault Domains. 10 VMs / 5 UDs = max 2 down during updates -> 8 always live!
- **Shireen Breakdown:** Create a single virtual machine scale set configured with 10 VM instances is the correct answer here. Azure Virtual Machine Scale Sets (VMSS) automatically distribute VM instances across fault and update domains to provide high availability. By default, VMSS placement groups are configured with 5 fault domains and 5 update domains, and update domains are updated one at a time during planned Azure maintenance.  With 10 instances spread across 5 update domains, each update domain will host 2 VMs. During a planned update, only one update domain is affected at a time, meaning at most 2 out of 10 VMs are impacted, and at least 8 VMs remain running, which satisfies the requirement.    Create a single virtual machine scale set configured with 12 VM instances is incorrect because it exceeds the requirement unnecessarily. While it would also ensure 8 VMs are running during maintenance, it's not optimal in terms of cost and resource efficiency.    Create one availability set configured with three fault domains and one update domain is incorrect because a single update domain means all VMs in the set could be impacted at once during planned maintenance, violating the requirement of keeping at least 8 VMs up.    Create one availability set configured with 10 update domains and one fault domain is incorrect because, although Azure can support this availability set configuration, it is not the best solution for this scenario. The requirement is to keep at least eight virtual machines operational during planned Azure platform maintenance for an application that runs across nine virtual machines. A single virtual machine scale set with 10 VM instances provides a more suitable and scalable design because Azure distributes the instances across update domains and updates one update domain at a time during planned maintenance. This ensures that at most two VMs are affected at a time and at least eight VMs remain operational.
- **Reference:** https://learn.microsoft.com/en-us/azure/

### [Exam #5 - Q78] Azure App Service Custom Domain DNS Verification Record Type (Subdomain) (`Domain 3: Deploy and manage Azure compute resources`)
- **Correct Answer:** **D** — TXT
- **Candidate Trap:** Picking A (IPv4 routing record) instead of TXT (domain ownership verification record).
- **Golden Rule:** Domain ownership validation in App Service = TXT (asuid). Routing = CNAME (subdomain) or A (root).
- **Shireen Breakdown:** TXT is the correct answer here. To verify a custom domain name like app.bluerock.com for an Azure App Service app (such as WebApp1), Azure requires the domain owner to prove ownership by adding a TXT record to the domain’s DNS zone. This record contains a unique verification string provided by Azure and is the standard method for verifying custom domains in App Service. It enables the service to confirm that you have administrative control over the domain before allowing it to be associated with the app.    A is incorrect because while it maps a domain name to an IPv4 address, it is not used for domain verification. It is generally used for pointing domain names to web servers or hosting environments.    AAAA is incorrect because it maps a domain to an IPv6 address and, like the A record, is used for routing rather than ownership verification.    PTR is incorrect because it is used for reverse DNS lookups (resolving IP addresses to domain names), which is unrelated to domain ownership verification for web apps.
- **Reference:** https://learn.microsoft.com/en-us/azure/

### [Exam #5 - Q81] Entra ID SSPR Portal Settings — Enabling Scope & Minimum Security Questions (`Domain 1: Manage Azure identities and governance`)
- **Correct Answer:** **A, B** — Properties ; Authentication methods
- **Candidate Trap:** Picking Registration (controls prompt-on-sign-in toggle) instead of Properties (controls Who is enabled).
- **Golden Rule:** SSPR Properties = All/Selected/None enablement; Authentication methods = # of methods & # of security questions; Registration = prompt users at sign-in.
- **Shireen Breakdown:** Properties is the correct answer because this setting allows you to enable Self-Service Password Reset (SSPR) for either a specific group or for all users in the tenant. This directly meets the requirement of enabling SSPR for all users.   Authentication methods is the correct answer because this setting is used to configure how many and which authentication methods users must provide to reset their passwords. It specifically allows you to require users to answer a minimum number of security questions, which fulfills the requirement to answer four questions during registration.      Registration is incorrect because this setting controls whether users are prompted to register their authentication methods for SSPR and MFA, but it does not allow you to enable SSPR itself or configure how many questions must be answered.  Notifications is incorrect because this setting only manages whether users and administrators receive email notifications for password reset events; it does not configure SSPR eligibility or authentication question settings.  Customization is incorrect because this setting is used for UI branding and does not affect SSPR registration or authentication method configuration.  On-premises integration is incorrect because it is used to configure integration with on-premises Active Directory for password writeback, not to manage SSPR enablement or question requirements.
- **Reference:** https://learn.microsoft.com/en-us/azure/

### [Exam #5 - Q82] Preparing Azure Key Vault for Azure Disk Encryption (ADE) with KEK (`Domain 1: Manage Azure identities and governance`)
- **Correct Answer:** **A, C** — Create a new key. ; Select Azure Disk Encryption for volume encryption.
- **Candidate Trap:** Picking Azure Virtual machines for deployment (ARM template secret fetching) instead of Azure Disk Encryption for volume encryption.
- **Golden Rule:** ADE Key Vault prep: Create a KEY (for KEK) + check "Azure Disk Encryption for volume encryption" (NOT "ARM template deployment").
- **Shireen Breakdown:** Create a new key is correct because Azure Disk Encryption with a key encryption key (KEK) requires a key vault key (not a secret) to wrap the encryption key used to encrypt the VM disks.    Select Azure Disk Encryption for volume encryption is correct because the key vault must have the “Azure Disk Encryption for volume encryption” permission enabled. This allows the disk encryption process to access the key vault during encryption and decryption operations.    Select Azure Virtual machines for deployment is incorrect because this setting is related to deployment credentials for virtual machines, not required for enabling encryption.    Configure a key rotation policy is incorrect because although key rotation is good practice for long-term security, it's not required to prepare the key vault for Azure Disk Encryption.    Create a new secret is incorrect because secrets are not used in KEK-based encryption. The process uses a key, not a secret, to wrap the encryption key.
- **Reference:** https://learn.microsoft.com/en-us/azure/virtual-machines/windows/disk-encryption-overview

### [Exam #5 - Q88] Azure Files AD DS Authentication — Computer Accounts Cannot Receive Azure RBAC Roles (`Domain 1: Manage Azure identities and governance`)
- **Correct Answer:** **B** — False
- **Candidate Trap:** Seeing Active Directory integration (directoryServiceOptions: "AD") and assuming AD computer objects work in Azure RBAC.
- **Golden Rule:** AD Computer accounts CANNOT hold Azure RBAC roles! Use Default Share-Level Permission + Windows ACLs for AD computer access to Azure Files.
- **Shireen Breakdown:** False is the correct answer because Computer1 is a computer account from the on-premises Active Directory. Azure role-based access control (Azure RBAC), including roles like Storage File Data SMB Share Reader, can only be assigned to users, groups, service principals, and managed identities in Microsoft Entra ID. Computer accounts are not valid principals for Azure RBAC role assignments.  While the storage account is configured for Active Directory authentication (directoryServiceOptions: "AD"), role assignments using Azure RBAC require an Entra ID identity, and Computer1, being a traditional AD computer object, is not eligible.
- **Reference:** https://learn.microsoft.com/en-us/azure/storage/files/storage-files-identity-assign-share-level-permissions?tabs=azure-portal
