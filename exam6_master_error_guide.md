# AZ-104 Practice Test #6 — Master Error Guide & Verified Reference Notes (26 Missed Questions)

**Score:** 56 / 82 (68.3%)  
**Launch Interactive Error Exam:** Open `exam_simulator.html?exam=errors6&mode=practice`

---

## Corrections Applied vs. Raw Udemy Dump
1. **Q1 Broken Link Fixed:** Shireen linked Azure Storage Encryption Scopes instead of **Backup Multi-User Authorization (Resource Guard)** (`learn.microsoft.com/en-us/azure/backup/backup-azure-sec-mua-configure`).
2. **Q65 Third-Party Calc Link Fixed:** Replaced `ipaddressguide.com` / `calculator.net` with official Azure Container Apps VNet doc + explained **Consumption (`/23` = 512 IPs)** vs **2026 Workload Profiles (`/27` = 32 IPs)**.
3. **Udemy Domain Mislabels Fixed:** Reclassified **Q3** (Co-admin → Identity/Governance), **Q8/Q51/Q56** (File/Blob IAM → Storage), **Q20/Q22** (App Service VNet/ASE → Networking), **Q32** (Backup Firewall → Networking), **Q55** (ACR → Compute), **Q71** (Standard LB IP → Networking).
4. **12 Missing Exhibits Reconstructed cleanly:** `Q9/Q10` (`adatum22`), `Q32`, `Q41/Q42` (`contoso2024` SAS users), `Q43` (`Bastion1`), `Q44` (`App1` 15m/5m autoscale), `Q51` (`storageacct1234` RBAC), `Q53` (`Bastion1` + VNet1/2/3), `Q65/Q66` (VNet CIDR capacity), `Q67` (`Block_All_Other_443`), `Q71` (`IP1/2/3`).

---

## All 26 Missed Questions — Verdict & Explanation Index

### [Exam #6 - Q01] Multi-User Authorization (MUA) Prerequisite Resource — Resource Guard (`Domain 1: Manage Azure identities and governance`)
- **Correct Answer:** **C** — a resource guard
- **Candidate Trap:** Picking Managed Identity or Administrative Unit instead of the dedicated Resource Guard authorization proxy.
- **Golden Rule:** Backup Vault / RSV Multi-User Authorization (MUA) ALWAYS requires a Resource Guard first.
- **Shireen Breakdown:** a resource guard is correct because enabling Multi-User Authorization (MAU) in a Recovery Services vault requires creating a resource guard. A resource guard protects critical operations (such as disabling soft delete or stopping backup) by requiring additional authorization from designated approvers. The resource guard enforces MAU by ensuring operations cannot proceed without explicit approval from specified users or groups.      an Azure administrative unit is incorrect because administrative units are used for grouping Microsoft Entra ID resources and delegating administrative tasks, not for securing critical Recovery Services vault operations.  an Azure managed identity is incorrect because managed identities are used to securely authenticate services with Azure resources, not for enabling or managing MAU in a Recovery Services vault.  a custom Azure role is incorrect because, while custom roles may provide granular permissions, they are not required to enable MAU. The primary requirement for MAU is the creation of a resource guard.
- **Reference:** https://learn.microsoft.com/en-us/azure/backup/backup-azure-sec-mua-configure

### [Exam #6 - Q02] Azure Firewall Public IP Eligibility (Standard, IPv4, Regional, Static) (`Domain 4: Implement and manage virtual networking`)
- **Correct Answer:** **A** — IP1 only
- **Candidate Trap:** Including Global-tier Standard IPv4 (for Cross-Region LB only) or IPv6 public IPs for Azure Firewall.
- **Golden Rule:** Azure Firewall Public IP = IPv4 + Standard SKU + Regional Tier + Static.
- **Shireen Breakdown:** IP1 is correct because it is an IPv4, Standard SKU, Regional tier, Static public IP address. Azure Firewall supports Standard SKU public IP addresses, and Azure Firewall requires a static IPv4 public IP configuration.  IP2 is incorrect because, although it is an IPv4 Standard SKU address with Static assignment, it uses the Global tier. Global-tier public IP addresses are intended for the frontends of cross-region Azure Load Balancers. Azure Firewall is a regional resource and its public IP must therefore use the Regional tier.  IP3 is incorrect because it uses the Basic SKU and Dynamic assignment. Azure Firewall supports Standard SKU public IP addresses; Basic SKU public IP addresses aren't supported. Additionally, Azure Firewall uses static rather than dynamic public IPv4 addresses.  IP4 is incorrect because, although it is an IPv4 Regional address with Static assignment, it uses the Basic SKU. Azure Firewall does not support Basic SKU public IP addresses.  IP5 is incorrect because it is an IPv6 public IP address. Azure Firewall currently does not support IPv6; it operates using IPv4, even when deployed in a dual-stack virtual network.  Therefore, among the listed public IP addresses, only IP1 satisfies all the requirements for association with FW1: IPv4, Standard SKU, Regional tier, and Static assignment.
- **Reference:** https://learn.microsoft.com/en-us/azure/virtual-network/ip-services/configure-public-ip-firewall

### [Exam #6 - Q03] Classic Co-Administrator Role Assignment Scope (Subscription Only) (`Domain 1: Manage Azure identities and governance`)
- **Correct Answer:** **D** — Sub1
- **Candidate Trap:** Thinking Co-administrator behaves like modern Azure RBAC Owner and can be scoped to Management Groups or Resource Groups.
- **Golden Rule:** Co-administrator -> Subscription ONLY (never MG/RG/VM).
- **Shireen Breakdown:** Sub1 is correct because the Co-administrator role can only be assigned at the subscription level. This role grants the same access as the built-in Owner role but does not allow modifying role assignments within the subscription.
- **Reference:** https://learn.microsoft.com/en-us/azure/role-based-access-control/rbac-and-directory-admin-roles

### [Exam #6 - Q08] Assigning Storage File Data SMB Share Contributor to a Cloud Entra User (`Domain 2: Implement and manage storage`)
- **Correct Answer:** **D** — Configure Access control (IAM) for share1.
- **Candidate Trap:** Picking "Enable identity-based data access" (needed only for AD DS / Entra Kerberos / Entra DS SMB mounting) instead of IAM role assignment first.
- **Golden Rule:** Assigning Azure RBAC roles on a specific share -> Access control (IAM) on share1 first.
- **Shireen Breakdown:** Configure Access control (IAM) for share1 is correct as you can add access for a user from Access control for any type of resource in Azure. For share specific role also you need to go to IAM of the share and then add the respective Azure AD user.  Enable identity-based data access for the file shares in storage1 is incorrect because this is needed when you want a hybrid user to access the share. In that case, you enable access to Active Directory, Azure AD DS and Azure AD Kerberos. But in our case, the user is an Azure AD entity so a RBAC role assignment would be the way to go.    Update the security configuration for the file shares in storage1 is incorrect because security profile of a share has nothing to do with how a user authorizes itself against the share. It has other security features which you can configure for each of your shares.     Set the default authorization method to Microsoft Entra ID in the Azure portal for storage1 is incorrect because this option is not enough to allow user to be able to act as contributor for the share in your storage account.
- **Reference:** https://learn.microsoft.com/en-us/azure/storage/files/storage-files-active-directory-overview

### [Exam #6 - Q09] Minimizing Storage Egress Networking Costs via Routing Preference (`Domain 2: Implement and manage storage`)
- **Correct Answer:** **A** — Default routing tier
- **Candidate Trap:** Changing Performance (Standard vs Premium storage IOPS) thinking it lowers WAN networking/egress charges.
- **Golden Rule:** Lower storage egress network cost -> change Default routing tier from Microsoft network to Internet routing.
- **Shireen Breakdown:** Default routing tier is correct because by default the routing method is set to be through Microsoft global network . But this configuration sometimes increases the network costs if the data you are trying to access is in another region, and in order to reach your system it has to traverse through Microsoft global network to a great extent. In order to minimize this, you can change to Internet routing where it is passed on to the transit ISP at the earliest opportunity.  Endpoint type is incorrect as changing the endpoint type will not have any effect on the network costs of the traffic coming in or going out from the storage account.  Location is incorrect because we do not know as of now where the user, who is trying to access the file share is located. So changing the location will not help.    Network connectivity is incorrect because this defines how you connect to different services in the storage account. If you select Public endpoints then you can access them over the internet otherwise your requests should be coming in from inside the VNet provided VNet integration is already enabled.    Performance is incorrect because this chooses the tier in which your storage account runs. It basically defines the resources available to the services to handle your data and requests. Changing this may have effect on billing cost but it would not affect the networking cost.
- **Reference:** https://learn.microsoft.com/en-us/azure/storage/common/network-routing-preference

### [Exam #6 - Q10] Storage Account Settings Modifiable After Creation (Encryption Type) (`Domain 2: Implement and manage storage`)
- **Correct Answer:** **C** — Encryption type
- **Candidate Trap:** Assuming Infrastructure Encryption (2x encryption) can be toggled on after provisioning.
- **Golden Rule:** Infrastructure encryption = creation-only! Encryption type (MMK <-> CMK) = changeable post-creation.
- **Shireen Breakdown:** Encryption Type is correct as we can change this setting even after creation of the storage account. It can be changed to customer-managed keys from Microsoft managed keys or vice-versa.  Enable infrastructure encryption is incorrect because we can only configure this option during the creation of the storage account.  Enable support for customer-managed keys is incorrect because this setting is final once configured during the creation. It cannot be changed later.  Premium account type is incorrect because we can only decide what type of account service we need during its creation. It cannot be extended later to include other services which were excluded before.
- **Reference:** https://learn.microsoft.com/en-us/azure/storage/common/storage-service-encryption

### [Exam #6 - Q20] Multitenant App Service Regional VNet Integration Outbound Across Peering (`Domain 4: Implement and manage virtual networking`)
- **Correct Answer:** **A** — True
- **Candidate Trap:** Thinking VNet Integration cannot reach VMs inside a peered VNet (VNet2).
- **Golden Rule:** App Service VNet Integration allows outbound calls to its host VNet AND same-region peered VNets.
- **Shireen Breakdown:** True is correct because WebApp1 uses the Premium pricing tier and has virtual network integration enabled with VNet1. This integration allows WebApp1 to initiate outbound connections to resources within VNet1 and virtual networks peered with it.  Since VNet1 is peered with VNet2, WebApp1 can communicate with VM2, which is connected to Subnet2 in VNet2. Azure virtual network peering enables private communication between resources across the connected virtual networks.  The communication is supported provided that the applicable network security group rules and routing configurations permit the traffic. In particular, NSG2, which is associated with Subnet2, can control inbound traffic reaching VM2.
- **Reference:** https://learn.microsoft.com/en-us/azure/app-service/configure-vnet-integration-enable

### [Exam #6 - Q22] App Service Environment (ASE / Isolated Tier) Communication Across Peered VNet (`Domain 4: Implement and manage virtual networking`)
- **Correct Answer:** **A** — True
- **Candidate Trap:** Thinking an ASE in VNet2 Subnet3 is isolated from peered VNet1 resources.
- **Golden Rule:** ASE lives inside the VNet natively -> communicates across VNet peering in both directions (subject to NSGs).
- **Shireen Breakdown:** True is correct because WebApp2 uses the Isolated pricing tier and is hosted in an App Service Environment deployed to Subnet3 in VNet2.  An App Service Environment provides direct integration with the virtual network in which it is deployed. This allows applications hosted in the environment to initiate connections to resources within the same virtual network and other networks connected through virtual network peering.  Since VNet2 is peered with VNet1, WebApp2 can communicate with VM1, which is connected to Subnet1 in VNet1. The traffic can travel privately between the two virtual networks through the peering connection.  This communication is supported provided that the applicable network security group rules, routing configurations, and other network controls allow the traffic. NSG1, which is associated with Subnet1, can control inbound traffic reaching VM1.
- **Reference:** https://learn.microsoft.com/en-us/azure/app-service/configure-vnet-integration-enable

### [Exam #6 - Q27] Activity Log Administrative Alerts — RG Scope + VM Scope Triggered Together (`Domain 5: Monitor and maintain Azure resources`)
- **Correct Answer:** **D** — Alert1 and Alert2 are triggered
- **Candidate Trap:** Thinking attaching a virtual disk only triggers the VM alert (Alert2) or neither.
- **Golden Rule:** ARM Create/Update/Delete inside an RG fires alerts scoped to the Resource Group AND alerts scoped to the specific resource.
- **Shireen Breakdown:** Alert1 and Alert2 are triggered is correct because these operations are administrative actions. Basically any create/update/delete operation is logged as an admin action in the Activity log which will then trigger these alerts. And the activity by User1 has create operation in RG1 and update operation in VM1.
- **Reference:** https://learn.microsoft.com/en-us/azure/azure-monitor/essentials/activity-log-schema#administrative-category

### [Exam #6 - Q32] Azure Backup of Unmanaged VM Disks Behind Storage Account Firewall (`Domain 4: Implement and manage virtual networking`)
- **Correct Answer:** **C** — never
- **Candidate Trap:** Assuming Azure Backup automatically works during scheduled backups or VNet endpoint rules allow Microsoft.RecoveryServices by default.
- **Golden Rule:** Storage Firewall Enabled + Unmanaged Disk Backup fails ("never") unless Trusted Azure Services bypass is checked!
- **Shireen Breakdown:** Never is the correct answer because if you enable Virtual network in the firewall setting, you need to select the option at the bottom - Allow Azure services on the trusted services list to access this storage account and enable it. Otherwise the access will be limited to the resources in the VNet only.
- **Reference:** https://learn.microsoft.com/en-us/azure/

### [Exam #6 - Q38] Global Administrator Role vs Azure Files Data-Plane Access (`Domain 2: Implement and manage storage`)
- **Correct Answer:** **B** — False
- **Candidate Trap:** Assuming Microsoft Entra ID Global Administrator automatically grants data-plane permissions to all Azure File shares.
- **Golden Rule:** Global Admin != Azure Storage data access! Explicit data-plane RBAC roles are always required.
- **Shireen Breakdown:** False is correct because we do not know if the user has been added to the storage account IAM for data access. Simply having the role of Global Admin does not allow the user access to file share data.
- **Reference:** https://learn.microsoft.com/en-us/azure/storage/blobs/access-tiers-overview

### [Exam #6 - Q39] Entra ID Default User Role Permissions — Block App Registration & Admin Portal UI (`Domain 1: Manage Azure identities and governance`)
- **Correct Answer:** **A, E** — 1 ; 5
- **Candidate Trap:** Picking Setting 3 (Users can create security groups) instead of Setting 1 (App registration creates service principals).
- **Golden Rule:** Service Principal creation = "Users can register applications"; UI block keeping PS/Graph = "Restrict access to Microsoft Entra admin center".
- **Shireen Breakdown:** 1 is correct because this setting enables the users to register an application in Microsoft Entra from which a service principal can be created. So in order to prevent this, this setting needs to be turned off.  5 is correct because this setting, if turned on, will not allow non-admin users to access Microsoft Entra admin portal, and hence not allow them to manage their resources from it. So the only way those users can manage their resources are via Powershell, CLI or Microsoft graph API (for Microsoft Entra objects).
- **Reference:** https://learn.microsoft.com/en-us/azure/active-directory/fundamentals/users-default-permissions

### [Exam #6 - Q41] Service SAS Invalidation When Storage Account Key Access Is Disabled (`Domain 2: Implement and manage storage`)
- **Correct Answer:** **B** — False
- **Candidate Trap:** Thinking a Service SAS with full permissions still works when Allow storage account key access is Disabled.
- **Golden Rule:** Storage Key Access = Disabled breaks Service SAS & Account SAS! Only User Delegation SAS (Entra ID) still works.
- **Shireen Breakdown:** False is correct. User2 cannot access content in cont1 because the storage account contoso2024 has "Allow storage account key access" set to Disabled. This setting prevents any requests that rely on shared key authorization, including those using Service SAS tokens.  Although User2 has a Service SAS token with maximum available permissions, Service SAS tokens are signed using the storage account key. When shared key access is disabled, these SAS tokens become invalid, regardless of their permissions.
- **Reference:** https://learn.microsoft.com/en-us/azure/storage/common/shared-key-authorization-prevent?tabs=portal#understand-how-disallowing-shared-key-affects-sas-tokens

### [Exam #6 - Q42] Account SAS Invalidation When Storage Account Key Access Is Disabled (`Domain 2: Implement and manage storage`)
- **Correct Answer:** **B** — False
- **Candidate Trap:** Thinking Account SAS applies to share1 independently of storage account key status.
- **Golden Rule:** Account SAS relies on the Storage Account Key -> Blocked whenever Shared Key access is Disabled.
- **Shireen Breakdown:** False is correct because because Key access on the storage account is disabled for this storage account. Hence no matter if the user has account-level SAS key, it cannot access the content.
- **Reference:** https://learn.microsoft.com/en-us/rest/api/storageservices/create-user-delegation-sas

### [Exam #6 - Q43] Azure Bastion Concurrent SSH Scaling — Basic vs Standard SKU (`Domain 4: Implement and manage virtual networking`)
- **Correct Answer:** **B** — Upgrade Bastion1 to the standard SKU.
- **Candidate Trap:** Trying to resize AzureBastionSubnet first instead of upgrading from Basic SKU (fixed 2 instances, no host scaling).
- **Golden Rule:** Host scaling on Bastion (>2 instances / 100 SSH sessions) requires upgrading Basic -> Standard SKU first.
- **Shireen Breakdown:** Upgrade Bastion1 to the standard SKU is correct because with Basic SKU, only 2 instances can be created. And each instance supports upto 40 SSH concurrent users. Hence in order to support 10 sessions, we need to upgrade the SKU of the Bastion service to Standard which allows to define the number of instances you need. We need at least 3 instances in this case.   Configure scaling for the Bastion host is incorrect because this is only supported in Standard SKU of the Bastion service. Since the service is of type Basic, we first need to upgrade it to Standard.  Create and associate a network security group (NSG) is incorrect because an NSG only has rules for Inbound and Outbound traffic. It cannot help in configuring concurrent SSH sessions for Bastion service. For that you need to have multiple instances of the service running parallely,  Resize the subnet of Bastion1 is incorrect because the size of the subnet does not matter here. For concurrent sessions, users can use the same machine to connect to backend VMs, so subnet does not need to have 100 IP addresses available.
- **Reference:** https://learn.microsoft.com/en-us/azure/bastion/configuration-settings

### [Exam #6 - Q44] App Service Autoscale Sliding Window + Cooldown Timeline Math (Max 5 Instances) (`Domain 3: Deploy and manage Azure compute resources`)
- **Correct Answer:** **D** — 5
- **Candidate Trap:** Thinking the 15-minute duration resets from zero after every 5-minute cooldown (yielding 3 or 4 instances instead of 5).
- **Golden Rule:** Cooldown does NOT wipe metric history! After cooldown expires, sustained high sliding-window average triggers immediately every cooldown cycle.
- **Shireen Breakdown:** 5 is correct because it starts with 2 instances. After the first 15 min, it increases the count by 1 instance. The new count is 3 after 15 minutes. 5 minutes is the cool down period in which no scaling happens. After these 5 minutes, at 20 minutes past the starting point, the scaling happens again since the Memory percentage is still more than 70%. Similarly after 25 min, there will be one more increase in the instance count. Total count at this point is 5. So after the next 5 minutes (making it 30 minutes), it cannot increase the count anymore because the max instance count is set to 5. So the final count will remain 5 after 30 minutes.
- **Reference:** https://learn.microsoft.com/en-us/azure/azure-monitor/autoscale/autoscale-get-started#cool-down-period-effects

### [Exam #6 - Q46] ARM Template Deployment Region: [resourceGroup().location] vs Default Parameter (`Domain 3: Deploy and manage Azure compute resources`)
- **Correct Answer:** **B** — False
- **Candidate Trap:** Seeing "defaultValue": "westus" in parameters.location and assuming storage accounts deploy to West US.
- **Golden Rule:** Always check each resource's actual "location" expression: [resourceGroup().location] overrides unused template parameters.
- **Shireen Breakdown:** False is correct because the storage accounts are created in the location of the resource group which is Central US.    NOTE: If the location value in the template uses:  [parameters('location')]: the resource gets deployed to the location provided in the parameter (westus in this case).  [resourceGroup().location]: the resource inherits the region from the resource group, regardless of the parameter.
- **Reference:** https://learn.microsoft.com/en-us/azure/azure-resource-manager/management/overview

### [Exam #6 - Q51] Storage Account RBAC: Reader (Management) + Storage Blob Data Contributor (Data) (`Domain 2: Implement and manage storage`)
- **Correct Answer:** **B, D** — Upload blob data to storageacct1234. ; View blob data in storageacct1234.
- **Candidate Trap:** Thinking Reader + Blob Data Contributor lets User1 view Azure File shares or edit storage firewall.
- **Golden Rule:** Storage Blob Data Contributor = Blobs ONLY (no File shares, no Firewalls, no RBAC role assignments).
- **Shireen Breakdown:** Upload blob data to storageacct1234 is correct because the Storage Blob Data Contributor role is a data-plane role that allows read, write, and delete operations on blob containers and blobs within the storage account.    View blob data in storageacct1234 is correct because the ability to read blob content is granted by the Storage Blob Data Contributor role. The Reader role alone does not provide data access, but it allows viewing the storage account resource itself in the Azure portal.  Assign roles to User2 for storageacct1234 is incorrect because assigning RBAC roles requires Owner or User Access Administrator permissions. Neither the Reader role nor the Storage Blob Data Contributor role includes authorization to assign roles.  Modify the firewall of storageacct1234 is incorrect because changing networking or firewall settings is a management-plane operation that requires Contributor, Owner, or specific networking permissions. The Reader role is read-only, and the Storage Blob Data Contributor role applies only to blob data access.  View file shares in storageacct1234 is incorrect because Azure Files access is controlled by separate data-plane roles such as Storage File Data SMB Share Reader or Storage File Data SMB Share Contributor. The Storage Blob Data Contributor role applies only to blob storage and does not grant access to file shares.
- **Reference:** https://learn.microsoft.com/en-us/azure/role-based-access-control/built-in-roles#storage-blob-data-contributor

### [Exam #6 - Q53] Azure Bastion Basic SKU Supporting Portal Browser SSH Across Peered VNets (`Domain 4: Implement and manage virtual networking`)
- **Correct Answer:** **A** — True
- **Candidate Trap:** Confusing Basic SKU's lack of Native Client support (ssh.exe / mstsc.exe) with browser-based Azure Portal SSH.
- **Golden Rule:** Bastion Basic SKU = Portal browser RDP & SSH YES (across direct peering too!); Native Client (mstsc/CLI) NO.
- **Shireen Breakdown:** True is correct because Bastion1 is deployed in VNet1 using the Basic SKU, which supports RDP for Windows VMs and SSH for Linux VMs through the Azure portal’s browser-based session. VM2 is a Linux VM located in VNet2, and since VNet2 is directly peered with VNet1, Bastion1 can be used to establish an SSH session from the portal. The Basic SKU limitation only applies to native client support (mstsc.exe or ssh.exe), which requires the Standard SKU. Since the question specifically states “Azure portal”, SSH through the portal is fully supported.
- **Reference:** https://learn.microsoft.com/en-us/azure/bastion/native-client#deploy-bastion-with-the-native-client-feature

### [Exam #6 - Q55] Azure Container Registry (ACR) Admin User Sign-In Username (`Domain 3: Deploy and manage Azure compute resources`)
- **Correct Answer:** **D** — ShireenReg1
- **Candidate Trap:** Guessing Linux/generic usernames like root, admin, or administrator.
- **Golden Rule:** ACR Admin User login username = EXACT Registry Name (e.g., ShireenReg1).
- **Shireen Breakdown:** ShireenReg1 is correct because when you enable the admin user for an Azure container registry, Azure provides the registry name itself as the username. This means you can use the container registry's name (in this case, "ShireenReg1") as the username, along with the admin user access key as the password, to log in.
- **Reference:** https://learn.microsoft.com/en-us/azure/container-registry/container-registry-authentication?tabs=azure-cli

### [Exam #6 - Q56] Control-Plane Reader + Storage Account Level Public Access Flag vs Container Public Read (`Domain 2: Implement and manage storage`)
- **Correct Answer:** **B** — False
- **Candidate Trap:** Seeing "Allow Blob public access: Enabled" + Reader role and thinking User1 can read File1.
- **Golden Rule:** Account Reader != Data Read, and Account Public Access Enabled != Anonymous Container Access enabled by default.
- **Shireen Breakdown:** False is correct because Reader role gives you access to read the metadata and configuration of the storage account (on the service-level). It does not give you read access to the content of blob storage. Hence User1 cannot read File1.    Note: While "Allow Blob public access" is enabled at the storage account level, this only means that public access is permitted if the individual container is configured to allow it (such as "container" or "blob" level anonymous access). However, unless the container is explicitly set to public access (which is not indicated in the question), anonymous users cannot access the blob data. In this scenario, User1 has only the Reader role (control plane access) and no data plane permissions, and we have no information that public access is configured on the container. Therefore, User1 cannot read File1.
- **Reference:** https://learn.microsoft.com/en-us/azure/role-based-access-control/built-in-roles

### [Exam #6 - Q65] Container Apps Environment VNet Placement (Min /23 Subnet Exhaustion Check) (`Domain 3: Deploy and manage Azure compute resources`)
- **Correct Answer:** **C** — VNet3 only
- **Candidate Trap:** Thinking VNet1 (/23 with a /24 subnet already used) or VNet2 (/16 with two /17 subnets) still has room for a /23 subnet.
- **Golden Rule:** Always subtract existing subnet CIDRs from total VNet address space! Two /17s = 100% of a /16; one /24 eats half a /23.
- **Shireen Breakdown:** VNet3 only is correct because the requirement specifies that the container app environment (env1) must use its own (and new) subnet and must connect to the smallest possible subnet. Additionally, the subnet must be able to accommodate a minimum /23 CIDR range, which requires at least 512 IP addresses.  VNet1 has an IP address space of /23 (512 IP addresses in total). Subnet1 already occupies /24, which uses 256 addresses, leaving insufficient IP addresses to create a new /23 subnet.  VNet2 has an IP address space of /16 (65,536 IP addresses). However, it already contains two subnets, each with /17 ranges (32,768 IP addresses each). This allocation exhausts the available IP space, leaving no room for an additional /23 subnet.  VNet3 also has an IP address space of /16 (65,536 IP addresses). Subnet3, which occupies /24, only consumes 256 addresses, leaving sufficient IP space to create a new /23 subnet.
- **Reference:** https://learn.microsoft.com/en-us/azure/container-apps/vnet-custom?tabs=bash&pivots=azure-portal#restrictions

### [Exam #6 - Q66] Container Apps Environment Minimum Dedicated Subnet Mask (/23 Legacy Consumption) (`Domain 3: Deploy and manage Azure compute resources`)
- **Correct Answer:** **B** — /23
- **Candidate Trap:** Picking /26 or /24 instead of AZ-104's tested /23 Consumption-only requirement.
- **Golden Rule:** AZ-104 Container Apps VNet Consumption subnet minimum = /23 (512 IPs); modern Workload Profiles = /27 (32 IPs).
- **Shireen Breakdown:** /23 is correct because, as per Microsoft's official recommendation, a container app environment requires a dedicated subnet with a minimum address space of /23 when connecting to a virtual network. This allocation ensures sufficient IP addresses (512) for both current and future scaling needs of the container app environment. Additionally, the requirement specifies selecting the smallest possible subnet that meets these prerequisites, and /23 is the optimal choice in this scenario.  Therefore, /23 satisfies both the minimum requirement and the smallest possible subnet criteria for deploying a container app environment in an Azure virtual network.
- **Reference:** https://learn.microsoft.com/en-us/azure/container-apps/vnet-custom?tabs=bash&pivots=azure-portal#restrictions

### [Exam #6 - Q67] Standard Load Balancer Outage Caused by NSG Blocking Health Probe (AllowAzureLoadBalancerInBound) (`Domain 4: Implement and manage virtual networking`)
- **Correct Answer:** **A** — Yes
- **Candidate Trap:** Thinking Priority 100 Allow 131.107.100.50 TCP 443 guarantees client access even when Priority 200 blocks TCP 443.
- **Golden Rule:** Custom NSG Deny TCP 443/80/Any below 65001 kills Azure Load Balancer Health Probes -> Backend VM marked Unhealthy!
- **Shireen Breakdown:** Yes is correct because the inbound security rule Block_All_Other_443 (priority 200) denies all TCP 443 traffic from any source to any destination. This rule inadvertently blocks the Azure Load Balancer’s health probe traffic, which also uses TCP 443. Since health probes are required to mark backend VMs as healthy, VM2 is excluded from the load balancer rotation, causing all client traffic (even from 131.107.100.50, which is explicitly allowed by rule 100) to fail. By deleting the overly broad deny rule, the health probe is allowed through via the built-in AllowAzureLoadBalancerInBound rule (priority 65001), restoring VM2’s healthy state. Once the probe succeeds, the client IP 131.107.100.50 can connect successfully because its explicit allow rule (priority 100) is already in place.
- **Reference:** https://learn.microsoft.com/en-us/azure/load-balancer/manage-rules-how-to

### [Exam #6 - Q71] Public Standard Load Balancer Compatible Public IP Addresses (IPv6 Standard Static OK!) (`Domain 4: Implement and manage virtual networking`)
- **Correct Answer:** **B** — IP3 only
- **Candidate Trap:** Eliminating IP3 because it is IPv6 (confusing Azure Firewall's IPv4 requirement with Azure Standard Load Balancer!).
- **Golden Rule:** Standard Load Balancer = Standard + Static (IPv4 OR IPv6 both work!). Azure Firewall = IPv4 Standard Static.
- **Shireen Breakdown:** IP3 only is the correct answer here. Azure Standard Load Balancers require a Standard SKU public IP address with a Static assignment. From the table:  IP3 has IP version IPv6, SKU Standard, Static assignment, and is zone-redundant. All these characteristics make it eligible to be associated with a Standard Load Balancer.  IP1 is incorrect because it uses the Basic SKU, which is not compatible with Standard Load Balancers.  IP2 is incorrect because it also uses the Basic SKU and is dynamically assigned, both of which disqualify it for use with a Standard Load Balancer.   Azure Load Balancers follow strict compatibility rules:  Standard Load Balancers support only Standard SKU public IPs with Static assignments.  Basic Load Balancers support only Basic SKU public IPs and allow Dynamic assignment, especially for IPv6, but cannot be used with Standard Load Balancers.
- **Reference:** https://learn.microsoft.com/en-us/azure/load-balancer/skus#sku-comparison

### [Exam #6 - Q82] Azure Monitor Alert Target for VM Windows System Event Logs (`Domain 5: Monitor and maintain Azure resources`)
- **Correct Answer:** **D** — Azure Log Analytics workspace
- **Candidate Trap:** Selecting the VM or "metric alert" when alerting on Windows OS Event Logs.
- **Golden Rule:** Alerting on OS Event Logs / Syslog / KQL queries -> Target resource = Log Analytics Workspace (Log Search alert).
- **Shireen Breakdown:** Azure Log Analytics workspace is the correct answer because when you want to create an alert based on event logs (such as System event log) collected from a virtual machine, those logs are first sent to a Log Analytics workspace via the Azure Monitor agent or Log Analytics agent.  Once the logs are in the workspace, you can query them using Kusto Query Language (KQL) and create log alert rules based on the results — such as triggering an alert when an error is logged in the System event log of VM1.    virtual machine is incorrect because you can only use metric-based alerts directly on VMs, not event log-based queries.    virtual machine extension is incorrect because extensions are agents that help collect data but are not targets for alerts.    metric alert is incorrect because event logs are not metrics. You need a log-based alert, not a metric-based one.
- **Reference:** https://learn.microsoft.com/en-us/azure/azure-monitor/alerts/alerts-overview
