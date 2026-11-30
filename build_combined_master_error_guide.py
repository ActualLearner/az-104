import json, re, html, os

# Load parsed questions from both exams
with open('/home/actual/projects/az-104/parsed_exam3_questions.json', 'r') as f:
    e3 = json.load(f)
with open('/home/actual/projects/az-104/parsed_exam4_questions.json', 'r') as f:
    e4 = json.load(f)

# Pillars definition
pillars = [
    {
        'id': 'pillar1',
        'title': 'Pillar 1: Microsoft Entra ID Governance, RBAC & Administrative SSPR',
        'desc': 'Deep-dive into Mail-Enabled Security Groups, Entra Administrative Roles, SSPR Multi-Method & Security Question restrictions, Scope Inheritance, Custom RBAC syntax, and ARM Governance.',
        'items': [
            {'exam': 3, 'qid': 16, 'title': 'SSPR Configuration Administrative Roles', 'tag': 'Admin Roles'},
            {'exam': 3, 'qid': 17, 'title': 'SSPR Target Group Support Boundaries', 'tag': 'Group Types'},
            {'exam': 3, 'qid': 48, 'title': 'Azure Policy Effect append on Resource Group Tags', 'tag': 'Policy & Tags'},
            {'exam': 3, 'qid': 53, 'title': 'Custom RBAC Static Private IP Assignment on NIC', 'tag': 'Custom RBAC'},
            {'exam': 3, 'qid': 57, 'title': 'Azure Policy Exclusions Scope Hierarchy', 'tag': 'Policy Scopes'},
            {'exam': 3, 'qid': 71, 'title': 'Custom RBAC Role assignableScopes Syntax', 'tag': 'Custom RBAC'},
            {'exam': 4, 'qid': 15, 'title': 'Enforcing Custom NSG Security Rules via Azure Policy', 'tag': 'Policy'},
            {'exam': 4, 'qid': 20, 'title': 'Viewing ARM Deployment History and Templates', 'tag': 'ARM Templates'},
            {'exam': 4, 'qid': 27, 'title': 'SSPR Multi-Method Authentication Requirement', 'tag': 'SSPR Methods'},
            {'exam': 4, 'qid': 29, 'title': 'User Administrator Role Boundaries for SSPR Methods', 'tag': 'Admin Roles'},
            {'exam': 4, 'qid': 31, 'title': 'Resource Lock Eligible Scopes Hierarchy', 'tag': 'Resource Locks'},
            {'exam': 4, 'qid': 32, 'title': 'Azure Tags Eligible Scopes Hierarchy', 'tag': 'Tags'},
            {'exam': 4, 'qid': 33, 'title': 'RBAC Scope Inheritance — Subscription Owner Inherits VM', 'tag': 'RBAC Hierarchy'}
        ]
    },
    {
        'id': 'pillar2',
        'title': 'Pillar 2: Virtual Networking Architecture, Peering & Routing',
        'desc': 'Service Endpoint addressing reality, NSG Internet-only deny rules, VNet Peering Disconnected state, cross-tenant VPN gateways, GatewaySubnet CIDR exhaustion, Azure Firewall placement, and Azure Reserved IPs.',
        'items': [
            {'exam': 3, 'qid': 8, 'title': 'Azure Bastion Native Client Connection Workflow', 'tag': 'Azure Bastion'},
            {'exam': 3, 'qid': 35, 'title': 'ARM Template Multi-Zone Deployment VNet Connectivity', 'tag': 'Multi-Zone VNet'},
            {'exam': 4, 'qid': 7, 'title': 'Microsoft Entra ID Service Endpoint Addressing Reality', 'tag': 'Service Endpoints'},
            {'exam': 4, 'qid': 9, 'title': 'NSG Rule Scope: Internet Deny vs Intra-VNet Traffic', 'tag': 'NSG Flow'},
            {'exam': 4, 'qid': 22, 'title': 'Azure Firewall Placement — Region & Resource Group Colocation', 'tag': 'Azure Firewall'},
            {'exam': 4, 'qid': 37, 'title': 'Remediating Disconnected VNet Peering State', 'tag': 'VNet Peering'},
            {'exam': 4, 'qid': 43, 'title': 'Cross-Tenant Virtual Network Connectivity via VPN Gateways', 'tag': 'VPN Gateways'},
            {'exam': 4, 'qid': 54, 'title': 'Migrating Domain Controllers to Azure — Reserved IP Addresses', 'tag': 'Reserved IPs'},
            {'exam': 4, 'qid': 61, 'title': 'UDR Address Prefix for GatewaySubnet Ingress Routing', 'tag': 'UDR Routing'},
            {'exam': 4, 'qid': 75, 'title': 'Site-to-Site VPN Subnet Capacity Constraint (GatewaySubnet Exhaustion)', 'tag': 'VPN Sizing'},
            {'exam': 4, 'qid': 77, 'title': 'VNet Peering CIDR Overlap Verification (10.10.10.0/24 vs 10.10.128.0/17)', 'tag': 'CIDR Math'}
        ]
    },
    {
        'id': 'pillar3',
        'title': 'Pillar 3: Azure Load Balancers (Basic vs Standard SKU)',
        'desc': 'Standard Load Balancer backend pool Public IP alignment, Standard LB default-closed security model (mandatory NSG), and Basic Load Balancer single Availability Set backend constraint.',
        'items': [
            {'exam': 4, 'qid': 12, 'title': 'Standard Load Balancer Backend Pool Public IP Alignment', 'tag': 'Standard LB'},
            {'exam': 4, 'qid': 38, 'title': 'Basic Load Balancer Backend Pool Single Availability Set Constraint', 'tag': 'Basic LB'},
            {'exam': 4, 'qid': 79, 'title': 'Standard Load Balancer Default-Closed Security Model (Mandatory NSG)', 'tag': 'Standard LB'}
        ]
    },
    {
        'id': 'pillar4',
        'title': 'Pillar 4: Storage Architecture, Access Tiers & Protocol Limits',
        'desc': 'SMB 3.0 SAS token incompatibility, storage lifecycle management accounts, Archive tier redundancy restrictions, AzCopy v10 data types, container-level SAS scope, host caching data loss, and Cool tier early deletion fees.',
        'items': [
            {'exam': 3, 'qid': 24, 'title': 'SMB Protocol net use SAS Incompatibility (Azure Files)', 'tag': 'Azure Files'},
            {'exam': 3, 'qid': 61, 'title': 'Storage Lifecycle Management Supported Account Types', 'tag': 'Lifecycle'},
            {'exam': 3, 'qid': 62, 'title': 'Storage Accounts Supporting the Archive Access Tier', 'tag': 'Archive Tier'},
            {'exam': 3, 'qid': 63, 'title': 'AzCopy v10 Supported Storage Services', 'tag': 'AzCopy'},
            {'exam': 4, 'qid': 48, 'title': 'SAS Token Signed Resource Scope: Container vs Object for Enumeration', 'tag': 'SAS Tokens'},
            {'exam': 4, 'qid': 57, 'title': 'Host Caching Configuration to Prevent Data Loss on Host Crash', 'tag': 'Disks'},
            {'exam': 4, 'qid': 73, 'title': 'Storage Access Tier Early Deletion Penalty: Cool Tier (30 Days)', 'tag': 'Early Deletion'}
        ]
    },
    {
        'id': 'pillar5',
        'title': 'Pillar 5: Compute, Containers, App Service & Infrastructure as Code',
        'desc': 'ACR Content Trust, App Service backup storage account requirement, App Service _backup.filter syntax, ACI persistent Azure Files mounts, VMSS DSC extensions, App Service Zone Redundancy, App Service 0-day retention, slot isolation, and subscription-level ARM deployment.',
        'items': [
            {'exam': 3, 'qid': 18, 'title': 'Azure Container Registry (ACR) Cryptographic Signing & Content Trust', 'tag': 'ACR'},
            {'exam': 3, 'qid': 29, 'title': 'App Service Native Backup Storage Architecture', 'tag': 'App Service'},
            {'exam': 3, 'qid': 30, 'title': 'App Service Backup Directory Exclusion via _backup.filter', 'tag': 'App Service'},
            {'exam': 3, 'qid': 34, 'title': 'Persistent File Storage for Azure Container Instances (ACI)', 'tag': 'ACI'},
            {'exam': 3, 'qid': 68, 'title': 'VMSS Software Bootstrapping via ARM Template & DSC', 'tag': 'VMSS'},
            {'exam': 3, 'qid': 77, 'title': 'App Service Plan Zone Redundancy Tier Requirements', 'tag': 'App Service'},
            {'exam': 4, 'qid': 86, 'title': 'App Service Backup Retention 0 Days = Indefinite Retention', 'tag': 'App Service'},
            {'exam': 4, 'qid': 87, 'title': 'App Service Backup Slot Isolation (Staging vs Production)', 'tag': 'App Service'},
            {'exam': 4, 'qid': 89, 'title': 'PowerShell Cmdlet for Subscription-Level ARM Deployments', 'tag': 'ARM / Bicep'}
        ]
    },
    {
        'id': 'pillar6',
        'title': 'Pillar 6: Monitoring, Diagnostics & Business Continuity (BCDR)',
        'desc': 'Azure Monitor Network Insights for ExpressRoute topology, IIS log collection with AMA, Cost Management Budgets non-enforcing nature, Azure Site Recovery alphabetical subnet fallback, and Alert Rules vs Action Groups calculation.',
        'items': [
            {'exam': 3, 'qid': 45, 'title': 'Azure Monitor Network Insights vs Network Watcher', 'tag': 'Network Insights'},
            {'exam': 3, 'qid': 67, 'title': 'IIS Log Collection via Azure Monitor Agent (AMA)', 'tag': 'AMA / Logs'},
            {'exam': 3, 'qid': 74, 'title': 'Azure Cost Management Budgets Enforcement Reality', 'tag': 'Cost Budgets'},
            {'exam': 3, 'qid': 88, 'title': 'Azure Site Recovery (ASR) Test Failover Subnet Fallback Logic', 'tag': 'ASR / BCDR'},
            {'exam': 4, 'qid': 84, 'title': 'Azure Monitor Alert Rules Calculation', 'tag': 'Alert Rules'}
        ]
    }
]

# Complete dictionary of all 48 question metadata
q_meta = {
    # Exam 3
    '3_8': {
        'title': 'Azure Bastion Native Client CLI Workflow',
        'domain': 'Implement and manage virtual networking',
        'core_rule': 'To connect to an Azure VM from a Windows 11 PC using native RDP (mstsc.exe) via Azure Bastion:\n1. Upgrade Bastion to the **Standard SKU** (Native Client is unsupported on Basic SKU).\n2. Under Bastion Configuration, check **Native Client Support**.\n3. From the local command line, run: `az network bastion rdp --name Bastion1 --resource-group RG1 --target-resource-id <VM-ID>`.\nYou do NOT run `mstsc.exe` directly; the CLI authenticates to Azure, creates an encrypted HTTPS tunnel through Bastion, and spawns the local RDP client with a loopback port.',
        'trap': 'Launching `mstsc.exe` directly and typing Bastion\'s public IP. Native client connections MUST be initiated via the Azure CLI or PowerShell tunnel.',
        'takeaway': 'Bastion Native Client: Standard SKU -> Enable Native Client -> CLI `az network bastion rdp`.'
    },
    '3_16': {
        'title': 'Tenant SSPR Configuration Administrative Roles',
        'domain': 'Manage Azure identities and governance',
        'core_rule': 'Configuring tenant-wide Self-Service Password Reset (SSPR) requires at least **Global Administrator** or **Authentication Policy Administrator**. Other roles (Authentication Administrator, Privileged Authentication Administrator, Security Administrator) can reset passwords for certain users, but CANNOT configure tenant-wide SSPR properties.',
        'trap': 'Assuming Authentication Administrator can configure SSPR. Auth Admin can reset non-admin passwords, but lacks rights to toggle or configure tenant SSPR policies.',
        'takeaway': 'Tenant SSPR Configuration = Global Admin OR Authentication Policy Admin ONLY.'
    },
    '3_17': {
        'title': 'SSPR Target Group Support Boundaries (Mail-Enabled Security Exclusion)',
        'domain': 'Manage Azure identities and governance',
        'core_rule': 'When scoping Self-Service Password Reset (SSPR) to a subset of users, it can be assigned to **Security groups** and **Microsoft 365 groups** (where `securityEnabled=true`). **Mail-enabled security groups are strictly NOT supported for SSPR!**',
        'trap': 'Group-based licensing supports mail-enabled security groups, but SSPR explicitly excludes them! Do not confuse the two matrices.',
        'takeaway': 'SSPR Group Scoping: Security Groups & M365 Groups YES. Mail-Enabled Security Groups NO.'
    },
    '3_18': {
        'title': 'Azure Container Registry (ACR) Cryptographic Signing via Content Trust',
        'domain': 'Deploy and manage Azure compute resources',
        'core_rule': 'To ensure container images pushed to and pulled from an Azure Container Registry are cryptographically signed and verified for provenance, you must **Enable Content Trust** (powered by the Docker Notary framework).',
        'trap': 'Selecting Customer-Managed Keys (CMK) or Connected Registry. CMK encrypts data at rest; Content Trust signs and verifies image tags.',
        'takeaway': 'Cryptographic image signing in ACR is achieved by enabling **Content Trust**.'
    },
    '3_24': {
        'title': 'SMB Protocol net use SAS Incompatibility (Azure Files)',
        'domain': 'Implement and manage storage',
        'core_rule': 'The SMB 3.0 protocol used to mount Azure File shares (`net use` on Windows, `mount -t cifs` on Linux) **DOES NOT SUPPORT SAS TOKENS**! SMB authentication **ONLY supports Storage Account Access Keys (Key1/Key2)** or Active Directory Domain Services (Kerberos). Attempting to mount an SMB share via `net use` with a SAS token fails completely with invalid credentials (**will have no access**).',
        'trap': 'Because SAS tokens work seamlessly with Azure Files REST API, Storage Explorer, and AzCopy, candidates falsely assume they work with SMB `net use`. They DO NOT! SMB requires the Storage Account Key.',
        'takeaway': 'SMB `net use` / `mount` CANNOT use SAS tokens! It ONLY accepts Storage Account Keys or AD DS Kerberos.'
    },
    '3_29': {
        'title': 'App Service Native Backup Storage Architecture',
        'domain': 'Implement and manage storage',
        'core_rule': 'Azure App Service native backup requires an **Azure Storage account** (General-Purpose v2) with a blob container and SAS URL to store backup archives. It does NOT use a Recovery Services Vault or Azure Backup Vault.',
        'trap': 'Instinctively selecting Recovery Services Vault or Backup Vault. App Service backups write `.zip` snapshots directly to an Azure Storage blob container.',
        'takeaway': 'App Service native backups require an **Azure Storage account**, NOT a backup vault.'
    },
    '3_30': {
        'title': 'App Service Backup Directory Exclusion via _backup.filter',
        'domain': 'Implement and manage storage',
        'core_rule': 'To exclude specific directories or files (e.g. `TempFolder`) from an Azure App Service native backup, create a **`_backup.filter`** text file placed in the web app root directory (`D:\\home\\site\\wwwroot\\`). Each line in this file specifies a path to skip during backup.',
        'trap': 'Attempting to configure exclusions in the Azure portal backup GUI (no such GUI option exists) or application settings.',
        'takeaway': 'Exclude directories from App Service backups by creating a **`_backup.filter`** file in the web app root.'
    },
    '3_34': {
        'title': 'Persistent File Storage for Azure Container Instances (ACI)',
        'domain': 'Implement and manage storage',
        'core_rule': 'Azure Container Instances (ACI) supports mounting persistent external volumes exclusively via **Azure Files (SMB/NFS)**. ACI cannot mount Azure Blob, Table, or Queue storage as a native POSIX/Windows directory volume.',
        'trap': 'Selecting Azure Blob Storage because it is common for unstructured data. ACI does NOT support mounting blob containers as filesystem volumes natively.',
        'takeaway': 'ACI mounts persistent volumes using **Azure Files** (SMB).'
    },
    '3_35': {
        'title': 'ARM Template Multi-Zone Deployment VNet Connectivity',
        'domain': 'Implement and manage virtual networking',
        'core_rule': 'In Azure, **Virtual Networks are regional constructs** that span all Availability Zones within that region. In an ARM template where VM1 has `"zones": "1"` and VM2 has `"zones": "2"`, both VMs can attach their network interfaces to the same subnet in `VNet1` in East US 2. Statement: "VM1 and VM2 can connect to VNet1" is **True**.',
        'trap': 'Assuming Availability Zones require isolated VNets or that cross-zone NIC attachment to a single VNet is invalid. Subnets and VNets natively span all 3 zones in a region.',
        'takeaway': 'Virtual Networks span all availability zones in a region; multi-zone VMs connect to the same VNet seamlessly.'
    },
    '3_45': {
        'title': 'Azure Monitor Network Insights vs Network Watcher',
        'domain': 'Manage Azure identities and governance',
        'core_rule': 'To create a centralized dashboard providing in-depth performance metrics and a comprehensive graphical network topology across ExpressRoute circuits, virtual WANs, and virtual networks, use **Azure Monitor Network Insights**.',
        'trap': 'Selecting Network Watcher. Network Watcher provides tactical troubleshooting tools (IP Flow Verify, Next Hop, Packet Capture), but Azure Monitor Network Insights provides enterprise topology dashboards and ExpressRoute circuit telemetry.',
        'takeaway': 'Use **Azure Monitor Network Insights** for topology maps and ExpressRoute circuit metrics.'
    },
    '3_48': {
        'title': 'Azure Policy Effect append on Resource Group Tags',
        'domain': 'Manage Azure identities and governance',
        'core_rule': 'A policy definition with effect `append` configured with `"Append a tag and its value to resources"` applies strictly to **resource objects** (`Microsoft.Resources/tags` on individual resources). It does NOT apply to the Resource Group container (`Microsoft.Resources/subscriptions/resourceGroups`). Therefore, existing RG1 with `tag1:value1` retains `"tag1":"value1"` ONLY.',
        'trap': 'Candidates assume assigning a policy at the subscription level automatically modifies the tags of existing resource groups. It does not! Resource policies target resource instances, not RG metadata.',
        'takeaway': 'Resource-scoped append tag policies do NOT add tags to Resource Groups.'
    },
    '3_53': {
        'title': 'Custom RBAC Static Private IP Assignment on NIC',
        'domain': 'Manage Azure identities and governance',
        'core_rule': 'Configuring a static private IP address on an existing Azure virtual machine modifies the Network Interface IP configuration (`Microsoft.Network/networkInterfaces/ipConfigurations/write`). Because the custom role contains `Microsoft.Network/networkInterfaces/*`, the user has full rights to change the private IP allocation method from Dynamic to Static.',
        'trap': 'Candidates think assigning a static IP requires Virtual Network permissions (`Microsoft.Network/virtualNetworks/*`). When the NIC already belongs to the subnet, modifying its private IP setting is strictly an operation on the network interface!',
        'takeaway': 'Static Private IP allocation on an existing NIC is governed by `Microsoft.Network/networkInterfaces/*`.'
    },
    '3_57': {
        'title': 'Azure Policy Exclusions Scope Hierarchy',
        'domain': 'Manage Azure identities and governance',
        'core_rule': 'When a policy is assigned at a scope (e.g., `ManagementGroup1`), policy **exclusions can only be specified for that scope or child/descendant scopes** beneath it (e.g., child Management Groups, Subscription1, RG1, VM1). Ancestor scopes (such as the Tenant Root Group) CANNOT be excluded because they sit above the assignment boundary.',
        'trap': 'Candidates include Tenant Root Group in exclusions. You cannot exclude a parent scope from a policy assigned to a child scope!',
        'takeaway': 'Exclusions MUST be at or below the assignment scope. Tenant Root Group cannot be excluded from a child Management Group policy.'
    },
    '3_61': {
        'title': 'Storage Lifecycle Management Supported Account Types',
        'domain': 'Implement and manage storage',
        'core_rule': 'Azure Blob Lifecycle Management rules are supported across **General-purpose v2 (`StorageV2`), legacy Blob storage (`BlobStorage`), and Premium Block Blob (`BlockBlobStorage`)** accounts. All three support automated tiering and deletion policies.',
        'trap': 'Candidates falsely believe that Premium BlockBlobStorage accounts or legacy BlobStorage accounts do not support lifecycle policies. They all support lifecycle rules (note: Premium block blobs support delete/snapshot rules, though not tiering to cool/archive).',
        'takeaway': 'Lifecycle management is supported on **StorageV2, BlobStorage, and BlockBlobStorage** (all three!).'
    },
    '3_62': {
        'title': 'Storage Accounts Supporting the Archive Access Tier',
        'domain': 'Implement and manage storage',
        'core_rule': 'The **Archive access tier is supported ONLY on storage accounts configured with LRS, GRS, or RA-GRS**!\n\n**CRITICAL PLATFORM BOUNDARY:**\n- **Zone-redundant storage (ZRS) and Geo-zone-redundant storage (GZRS) DO NOT SUPPORT THE ARCHIVE TIER!**\n- `storage1` is GZRS -> CANNOT use Archive tier!\n- `storage3` is BlockBlobStorage with ZRS -> CANNOT use Archive tier!\n- `storage2` is BlobStorage with RA-GRS -> **CAN use Archive tier!**',
        'trap': 'Candidates think ZRS or GZRS can tier to Archive. Microsoft Azure Storage does NOT support Archive tier in any ZRS or GZRS configuration! Only LRS, GRS, and RA-GRS can use Archive.',
        'takeaway': 'Archive tier is ONLY supported on **LRS, GRS, and RA-GRS**. ZRS and GZRS do NOT support Archive!'
    },
    '3_63': {
        'title': 'AzCopy v10 Supported Storage Services',
        'domain': 'Implement and manage storage',
        'core_rule': 'AzCopy v10 supports transferring data to and from **Blob storage** (block, page, append) and **File storage** (Azure Files shares). AzCopy v10 **DOES NOT SUPPORT Table storage or Queue storage**!',
        'trap': 'Assuming AzCopy is a universal tool for all 4 storage services. Tables and Queues are structured messaging/NoSQL data and cannot be transferred with AzCopy.',
        'takeaway': 'AzCopy v10 supports **Blob storage and File storage only**.'
    },
    '3_67': {
        'title': 'IIS Log Collection via Azure Monitor Agent (AMA)',
        'domain': 'Monitor and maintain Azure resources',
        'core_rule': 'To collect IIS log files from Windows Server VMs running the Azure Monitor Agent (AMA) into a Log Analytics workspace, configure **Diagnostic settings** / **Data Collection Rules (DCR)** specifying IIS Logs as a data source.',
        'trap': 'Looking for the legacy Microsoft Monitoring Agent (MMA) or Log Analytics VM extension. Modern log collection uses Diagnostic Settings / DCR with AMA.',
        'takeaway': 'Collect IIS logs with Azure Monitor Agent via **Diagnostic settings / Data Collection Rules**.'
    },
    '3_68': {
        'title': 'VMSS Software Bootstrapping via ARM Template & DSC',
        'domain': 'Deploy and manage Azure compute resources',
        'core_rule': 'To ensure NGINX is automatically installed on all Windows Server 2022 VMs in a Virtual Machine Scale Set post-ARM deployment, configure a **Desired State Configuration (DSC) extension** and upload/publish the configuration package using PowerShell cmdlet **`Publish-AzVMDscConfiguration`**.',
        'trap': 'Confusing DSC with Custom Script Extensions or guessing non-existent packaging cmdlets. `Publish-AzVMDscConfiguration` packages DSC scripts into `.zip`, uploads to storage, and generates the SAS URL for VMSS deployment.',
        'takeaway': 'Publish DSC configuration packages to Azure Storage using **`Publish-AzVMDscConfiguration`**.'
    },
    '3_71': {
        'title': 'Custom RBAC Role assignableScopes Syntax',
        'domain': 'Monitor and maintain Azure resources',
        'core_rule': 'In an Azure custom role definition JSON, `assignableScopes` specifies the boundaries where the role can be assigned. To allow the role to be assigned to any resource group within a subscription, the scope must be declared at the subscription level: `"/subscriptions/8f3a1c92-5d47-4b6e-a2f9-71c3d8e5ab40"`.',
        'trap': 'Candidates guess `"/subscriptions/<id>/resourceGroups"` (or with wildcards). In Azure ARM REST API, `"/subscriptions/<id>/resourceGroups"` is an invalid, non-existent scope URI and throws a schema parsing error!',
        'takeaway': 'To allow assignment across resource groups in Sub1, `assignableScopes` MUST be `"/subscriptions/<Sub-ID>"`. There is no `/resourceGroups` wildcard syntax.'
    },
    '3_74': {
        'title': 'Azure Cost Management Budgets Enforcement Reality',
        'domain': 'Monitor and maintain Azure resources',
        'core_rule': 'Azure Budgets are **monitoring, reporting, and alerting tools ONLY**! Reaching or exceeding 100% of a budget limit sends notifications via Action Groups; **it NEVER automatically stops, deallocates, or restricts Azure virtual machines**! VM1 and VM2 continue running.',
        'trap': 'Believing budgets enforce spending caps by shutting down resources. Unless you configure an explicit Automation Runbook in the Action Group, Azure will NEVER shut down your VMs when a budget is exceeded!',
        'takeaway': 'Azure Budgets **ALERT only**; they do NOT stop or deallocate resources.'
    },
    '3_77': {
        'title': 'App Service Plan Zone Redundancy Tier Requirements',
        'domain': 'Deploy and manage Azure compute resources',
        'core_rule': 'Azure App Service Zone Redundancy is supported **ONLY on Premium v2 and Premium v3 pricing tiers** (and requires a minimum instance count of 3). Basic (B1) and Standard (S1) tiers DO NOT support zone redundancy. In the exam question, ASP4 (Premium v3 Windows) is the valid eligible choice.',
        'trap': 'Assuming Standard S1 supports zone redundancy. Standard S1 supports multi-instance scale-out, but NOT Availability Zone redundancy!',
        'takeaway': 'App Service Zone Redundancy is restricted to **Premium v2 and Premium v3** (min 3 instances).'
    },
    '3_88': {
        'title': 'Azure Site Recovery (ASR) Test Failover Subnet Fallback Logic',
        'domain': 'Implement and manage storage',
        'core_rule': 'During an Azure Site Recovery (ASR) test failover, ASR attempts to connect the test virtual machine to a subnet in the target VNet (`VNET2`) with the **exact same name** as the source subnet (`Subnet2`).\n\n**THE GOLDEN FALLBACK RULE:**\nIf no matching subnet name exists in the target VNet, **ASR automatically connects the test VM to the FIRST SUBNET IN ALPHABETICAL ORDER**!\n- Target VNet subnets: `DemoSubnet1`, `RecoverySubnetB`, `SubnetA`.\n- Alphabetical order: `DemoSubnet1` (D) comes before `RecoverySubnetB` (R) and `SubnetA` (S).\n- Result: The test VM connects to **`DemoSubnet1`**!',
        'trap': 'Candidates guess `SubnetA` (thinking "Subnet" is closest to "Subnet2") or `RecoverySubnetB` (thinking "Recovery" is a reserved name). ASR uses strict **alphabetical sorting** on target subnet names!',
        'takeaway': 'ASR Test Failover Subnet Fallback = **First subnet in alphabetical order**.'
    },

    # Exam 4
    '4_7': {
        'title': 'Microsoft Entra ID Service Endpoint Addressing Reality',
        'domain': 'Implement and manage virtual networking',
        'core_rule': 'Microsoft Entra ID is a multi-tenant global cloud service that **is accessible ONLY via public IP addresses**! Enabling the `Microsoft.AzureActiveDirectory` service endpoint allows Entra ID to identify the originating VNet/subnet, but **VM2 DOES NOT USE A PRIVATE IP ADDRESS to access Entra ID**.',
        'trap': 'Assuming that enabling any Service Endpoint provides a private IP address. Private IPs are provided by Azure Private Endpoints (Private Link), NOT service endpoints!',
        'takeaway': 'Service Endpoints do NOT assign private IPs to PaaS services; Microsoft Entra ID is always accessed via public IPs.'
    },
    '4_9': {
        'title': 'NSG Rule Scope: Internet Deny vs Intra-VNet Traffic',
        'domain': 'Implement and manage virtual networking',
        'core_rule': 'The `HTTPS_VM1_Deny` rule (priority 110) blocks inbound TCP 443 traffic where **Source: Internet**. VM2 is located on Subnet2 inside `VNET1` (`10.4.0.16`). Because VM2 is within the virtual network, the default rule `AllowVnetInBound` (priority 65000) permits HTTPS traffic from VM2 to VM1! Result: **True**.',
        'trap': 'Skimming and seeing only "Deny HTTPS on VM1" without checking the Source! The rule blocks the Internet, NOT internal VNet traffic!',
        'takeaway': 'An NSG deny rule with `Source: Internet` does NOT block intra-VNet traffic between subnets.'
    },
    '4_12': {
        'title': 'Standard Load Balancer Backend Pool Public IP Alignment',
        'domain': 'Implement and manage virtual networking',
        'core_rule': 'Assigning a **Standard SKU public IP** to both VM1 and VM2 satisfies the backend pool requirements of the Standard SKU Load Balancer (`LB1`). Both VMs can now be added to the backend pool.',
        'trap': 'Assuming VMs behind a load balancer cannot have public IPs. They can, provided their public IPs match the Standard SKU.',
        'takeaway': 'VMs in a Standard Load Balancer backend pool can have Standard SKU public IPs.'
    },
    '4_15': {
        'title': 'Enforcing Custom NSG Security Rules via Azure Policy',
        'domain': 'Manage Azure identities and governance',
        'core_rule': 'Built-in Azure policies focus on general security baselines (e.g. audit open internet ports). Automatically blocking a specific, arbitrary TCP port (such as 8080) across all newly created NSGs requires a **Custom Azure Policy definition**, not a built-in policy.',
        'trap': 'Assuming Microsoft provides built-in policies for every conceivable port number. Custom requirements mandate Custom Policies.',
        'takeaway': 'Blocking specific custom ports across newly created NSGs requires a **Custom Azure Policy**.'
    },
    '4_20': {
        'title': 'Viewing ARM Deployment History and Templates',
        'domain': 'Manage Azure identities and governance',
        'core_rule': 'To review the ARM template used to deploy resources (such as VM1 and storage2), you must navigate to the **Resource Group blade (`RG1`)** and select **Deployments**. The deployment history, input parameters, and original template are tracked at the Resource Group scope.',
        'trap': 'Looking at the `VM1` blade. The VM blade offers "Export template" (which reverse-engineers current state), but historical deployment records live on the Resource Group.',
        'takeaway': 'View ARM deployment history and original templates in the **Resource Group blade** (`RG1`).'
    },
    '4_22': {
        'title': 'Azure Firewall VNet Placement — Region and Resource Group Colocation',
        'domain': 'Implement and manage virtual networking',
        'core_rule': 'An Azure Firewall (AF1) **MUST be deployed in the same region AND the same Resource Group as the Virtual Network** it attaches to! AF1 is in `RG1` in West US. Although `VNET4` is in West US, it belongs to `RG2`. Therefore, `VNET1` (West US, RG1) is the **ONLY** valid target virtual network!',
        'trap': 'Selecting `VNET1 and VNET4 only` based purely on region matching. Azure Firewall strictly mandates being in the SAME Resource Group as its parent VNet!',
        'takeaway': 'Azure Firewall must reside in the **same region AND same Resource Group** as its virtual network.'
    },
    '4_27': {
        'title': 'SSPR Multi-Method Authentication Requirement',
        'domain': 'Manage Azure identities and governance',
        'core_rule': 'When SSPR requires **2 authentication methods**, answering security questions satisfies only ONE method. Answering 3 security questions correctly does NOT allow immediate password reset; the user must still provide a second distinct method (such as mobile phone verification).',
        'trap': 'Skimming past "Number of methods required to reset: 2" and seeing only "Number of security questions required: 3". Questions are 1 method category.',
        'takeaway': 'Security questions count as a single authentication method; multi-method SSPR requires a second distinct method.'
    },
    '4_29': {
        'title': 'User Administrator Administrative Boundaries (SSPR Methods)',
        'domain': 'Manage Azure identities and governance',
        'core_rule': 'The **User Administrator** directory role allows creating users and resetting passwords for non-administrators, but CANNOT configure tenant-wide authentication methods or SSPR security questions. Only **Global Administrator** or **Authentication Administrator** (or Auth Policy Admin) can modify SSPR security questions.',
        'trap': 'Assuming User Administrator has full control over all password reset configurations.',
        'takeaway': 'Configuring tenant-wide SSPR security questions requires **Global Admin** or **Authentication Admin**; User Admin cannot.'
    },
    '4_31': {
        'title': 'Resource Lock Eligible Scopes Hierarchy',
        'domain': 'Manage Azure identities and governance',
        'core_rule': 'Azure Resource Locks can be applied ONLY to: (1) **Subscriptions**, (2) **Resource Groups**, and (3) **Individual Resources**. Resource locks **CANNOT be applied to Management Groups or the Tenant Root Group**! Result: `Sub1, RG1, and VM1 only`.',
        'trap': 'Assuming Management Groups can be locked. ARM resource locks operate exclusively at Subscription level and below.',
        'takeaway': 'Resource Locks can only be applied to **Subscriptions, Resource Groups, and Resources** (never Management Groups).'
    },
    '4_32': {
        'title': 'Azure Tags Eligible Scopes Hierarchy',
        'domain': 'Manage Azure identities and governance',
        'core_rule': 'Azure Tags can be applied to: (1) **Subscriptions**, (2) **Resource Groups**, and (3) **Individual Resources**. Tags **CANNOT be applied to Management Groups or the Tenant Root Group**! Result: `Sub1, RG1, and VM1 only`.',
        'trap': 'Assuming Management Groups support Azure tagging. Resource tagging is an ARM feature for Subscriptions, RGs, and resources.',
        'takeaway': 'Tags can only be applied to **Subscriptions, Resource Groups, and Resources** (never Management Groups).'
    },
    '4_33': {
        'title': 'RBAC Scope Inheritance — Subscription Owner Inherits VM',
        'domain': 'Manage Azure identities and governance',
        'core_rule': 'User3 is explicitly assigned Owner at `VM1`. User1 is assigned Owner at the parent `Subscription`. Because RBAC roles inherit downward through the container hierarchy, User1 is ALSO an Owner of VM1. Result: **User1 and User3 are assigned the Owner role for VM1**.',
        'trap': 'Looking only at the exact line matching VM1 and forgetting that Subscription Owner inherits full ownership over all child resources.',
        'takeaway': 'Subscription Owners automatically inherit Owner permissions on all VMs within the subscription.'
    },
    '4_37': {
        'title': 'Remediating Disconnected VNet Peering State',
        'domain': 'Implement and manage virtual networking',
        'core_rule': 'When an Azure VNet peering enters the **Disconnected** state (typically because the reciprocal peering on the remote VNet was deleted), it cannot be reconnected in-place. You must **delete the disconnected peering (`Peering1`)** and recreate the bidirectional peering relationship.',
        'trap': 'Attempting to modify address space or add service endpoints. A disconnected peering must be deleted and recreated.',
        'takeaway': 'To restore connectivity for a Disconnected peering, you must **delete the peering and recreate it**.'
    },
    '4_38': {
        'title': 'Basic Load Balancer Backend Pool Single Availability Set Constraint',
        'domain': 'Deploy and manage Azure compute resources',
        'core_rule': 'A **Basic SKU Load Balancer** strictly mandates that all virtual machines in its backend pool must belong to a **single Availability Set** (or a single VM scale set). They cannot be standalone VMs across different availability sets. Statement: "VM1 is in the same availability set as VM2" is **True**.',
        'trap': 'Assuming Basic LB has the multi-availability set flexibility of Standard LB. Basic LB is strictly locked to one Availability Set!',
        'takeaway': 'VMs in a Basic Load Balancer backend pool MUST reside in the **same Availability Set**.'
    },
    '4_43': {
        'title': 'Cross-Tenant Virtual Network Connectivity via VPN Gateways',
        'domain': 'Implement and manage virtual networking',
        'core_rule': 'Connecting VNet1 in Subscription1 (Tenant 1) to VNet2 in Subscription2 (Tenant 2) across different Microsoft Entra tenants requires provisioning **Virtual Network Gateways** in each VNet and establishing a VNet-to-VNet VPN connection.',
        'trap': 'Attempting to change IP addresses or move VMs between tenants. VNet-to-VNet VPN is the standard mechanism for cross-tenant networking.',
        'takeaway': 'Cross-tenant VNet connectivity is achieved by creating **Virtual Network Gateways** for VNet-to-VNet VPN.'
    },
    '4_48': {
        'title': 'SAS Token Signed Resource Scope: Container vs Object for Enumeration',
        'domain': 'Implement and manage virtual networking',
        'core_rule': 'To allow a Shared Access Signature (SAS) to **enumerate (list) and download** blobs stored in `cont1`, the SAS signed resource must be set to **Container**, with permissions **Read** (download) and **List** (enumerate). Setting the scope to Object allows downloading a specific known blob, but forbids listing container contents.',
        'trap': 'Selecting `Object`. An Object-level SAS cannot enumerate or list blobs within a container!',
        'takeaway': 'Enumerating blobs in a container requires a **Container-scoped** SAS with **Read and List** permissions.'
    },
    '4_54': {
        'title': 'Migrating Domain Controllers to Azure — Reserved IP Addresses',
        'domain': 'Implement and manage virtual networking',
        'core_rule': 'Azure **reserves the first four IP addresses and the last IP address** in every subnet. In `10.0.1.0/24`, reserved IPs are: `.0` (network), `.1` (default gateway), `.2` & `.3` (Azure DNS mapping), and `.255` (broadcast). The first usable IP is `.4`!\nTherefore, `10.0.1.3` is an invalid, reserved IP and cannot be assigned! The only feasible option is to **Obtain an IP address automatically** (and configure a static private IP allocation via Azure DHCP reservation on the NIC).',
        'trap': 'Selecting `10.0.1.3`. Candidates forget that Azure reserves `.0` through `.3` in all subnets!',
        'takeaway': 'Azure reserves `.0`, `.1`, `.2`, `.3`, and `.255`. `10.0.1.3` cannot be assigned; use automatic assignment.'
    },
    '4_57': {
        'title': 'Host Caching Configuration to Prevent Data Loss on Host Crash',
        'domain': 'Implement and manage storage',
        'core_rule': 'Write caching (`Read/Write`) stores write data in volatile host RAM before flushing to persistent disk. If the physical hypervisor host crashes, unflushed write data in the cache is permanently lost! To prevent any data loss on host failure while optimizing read speed, recommend **Read-only** host caching (or None).',
        'trap': 'Recommending `Read/Write` caching. Read/Write caching introduces severe data loss risk during unexpected host hardware failures!',
        'takeaway': 'To prevent data loss on host crash, avoid Read/Write caching; use **Read-only** caching.'
    },
    '4_61': {
        'title': 'UDR Address Prefix for GatewaySubnet Ingress Routing',
        'domain': 'Implement and manage virtual networking',
        'core_rule': 'To force all incoming traffic from a VPN Gateway destined for VNet1 to route through NVA `VM1`, the route table applied to `GatewaySubnet` must specify the destination address prefix as the **entire VNet address space (`10.0.0.0/16`)** with next hop `Virtual appliance`.',
        'trap': 'Specifying `10.0.254.0/24` (the GatewaySubnet itself) or a single subnet. The route must cover the entire VNet destination range.',
        'takeaway': 'Route table on GatewaySubnet routing ingress traffic to an NVA must specify the **VNet CIDR (`10.0.0.0/16`)**.'
    },
    '4_73': {
        'title': 'Storage Access Tier Early Deletion Penalty: Cool Tier (30 Days)',
        'domain': 'Implement and manage storage',
        'core_rule': 'The **Cool access tier has a 30-day minimum retention period**. If a blob is deleted, overwritten, or moved to another tier before 30 days, Azure charges a prorated early deletion fee for the remaining days. `File2` was moved to Archive after 14 days; an early deletion penalty for the remaining 16 days (30 - 14) is charged! Result: **True**.',
        'trap': 'Assuming moving a blob to Archive is free of early deletion charges. Tier transitions before 30 days trigger early deletion fees!',
        'takeaway': 'Moving a blob out of the **Cool tier before 30 days** triggers a prorated early deletion charge.'
    },
    '4_75': {
        'title': 'Site-to-Site VPN Subnet Capacity Constraint (GatewaySubnet Exhaustion)',
        'domain': 'Implement and manage virtual networking',
        'core_rule': 'Deploying a VPN Gateway for Site-to-Site VPN strictly requires a dedicated subnet named **`GatewaySubnet`**. `VNET1` has address space `10.10.10.0/24`, and `Subnet11` consumes the entire `10.10.10.0/24` range. Because there is zero unallocated IP space left in VNET1 to create `GatewaySubnet`, a VPN Gateway cannot be created. Result: **False**.',
        'trap': 'Checking only that the address spaces of VNET1 and VNET2 do not overlap, while missing that VNET1 has exhausted all its IP space and cannot fit a GatewaySubnet!',
        'takeaway': 'A Site-to-Site VPN cannot be established if a VNet has no address space left for `GatewaySubnet`.'
    },
    '4_77': {
        'title': 'VNet Peering CIDR Overlap Verification (10.10.10.0/24 vs 10.10.128.0/17)',
        'domain': 'Implement and manage virtual networking',
        'core_rule': '`VNET1` has address space `10.10.10.0/24` (IPs `10.10.10.0` – `10.10.10.255`). `VNETA` has address space `10.10.128.0/17` (IPs `10.10.128.0` – `10.10.255.255`). These address spaces **DO NOT OVERLAP**! Therefore, VNET1 and VNETA can be peered without conflict. Result: **True**.',
        'trap': 'Seeing `10.10.` in both networks and assuming they overlap! Calculating CIDR boundaries proves there is zero overlap.',
        'takeaway': '`10.10.10.0/24` and `10.10.128.0/17` do not overlap; peering succeeds.'
    },
    '4_79': {
        'title': 'Standard Load Balancer Default-Closed Security Model (Mandatory NSG)',
        'domain': 'Implement and manage virtual networking',
        'core_rule': 'Standard Load Balancers are **secure by default** (all inbound flows are closed). To allow internet traffic to reach backend virtual machines through `slb1`, you **MUST create and configure a Network Security Group (NSG)** with an allow inbound rule for the application port.',
        'trap': 'Assuming traffic flows through a Standard Load Balancer without an NSG (confusing it with Basic LB, which is open by default). Standard LB drops all traffic unless an NSG explicitly permits it!',
        'takeaway': 'Standard Load Balancers are closed by default; you MUST **create and configure an NSG** to allow traffic.'
    },
    '4_84': {
        'title': 'Azure Monitor Alert Rules Calculation',
        'domain': 'Monitor and maintain Azure resources',
        'core_rule': 'Alert rules are defined by unique combinations of signal type (Metric vs Activity Log) and condition criteria. Monitoring 4 distinct signals (Ingress, Egress, Delete storage account, Restore blob ranges) strictly requires **4 Alert rules**.',
        'trap': 'Confusing the number of alert rules with the number of action groups. Even if rules share action groups, each distinct monitoring signal requires its own alert rule.',
        'takeaway': 'Each distinct monitoring signal and condition requires its own **Alert rule** (4 signals = 4 rules).'
    },
    '4_86': {
        'title': 'App Service Backup Retention 0 Days = Indefinite Retention',
        'domain': 'Monitor and maintain Azure resources',
        'core_rule': 'In Azure App Service backups, setting **Retention period: 0 days** DOES NOT mean zero backups are kept! In Azure App Service, a retention period of **0 days means backups are retained INDEFINITELY** (never automatically deleted). With daily backups starting January 6, on January 15 App1 will have multiple backups stored. Statement: "App1 will have only one backup" is **False**.',
        'trap': 'Interpreting "0 days retention" as "delete immediately after 0 days". In Azure App Service, 0 = unlimited/indefinite retention!',
        'takeaway': 'App Service backup retention of **0 days means backups are retained indefinitely**.'
    },
    '4_87': {
        'title': 'App Service Backup Slot Isolation (Staging vs Production)',
        'domain': 'Monitor and maintain Azure resources',
        'core_rule': 'Azure App Service backups configured on the production slot **DO NOT back up deployment slots (test/staging slots)**! Backup configurations are per-slot. If no backup was explicitly configured on the `App2-test` slot, no backup exists for it. Statement: "You can access the backup of App2 test slot" is **False**.',
        'trap': 'Assuming that backing up an App Service backs up all its deployment slots. Slots are isolated; backups apply only to the configured slot.',
        'takeaway': 'App Service backups apply strictly to the specific slot where configured; deployment slots are NOT backed up automatically.'
    },
    '4_89': {
        'title': 'PowerShell Cmdlet for Subscription-Level ARM Deployments',
        'domain': 'Deploy and manage Azure compute resources',
        'core_rule': 'When an ARM template creates a new Resource Group (`Microsoft.Resources/resourceGroups`) and nests resources inside it, the deployment is scoped to the **Subscription level**. You must use **`New-AzDeployment`** (or `New-AzSubscriptionDeployment`). `New-AzResourceGroupDeployment` fails because it can only target pre-existing resource groups.',
        'trap': 'Using `New-AzResourceGroupDeployment`. You cannot use a resource group deployment cmdlet when the template itself creates the resource group!',
        'takeaway': 'Deploy templates that create Resource Groups using the subscription-level cmdlet **`New-AzDeployment`**.'
    }
}

print(f"Loaded {len(q_meta)} metadata items.")
assert len(q_meta) == 48

# Generate Markdown
def generate_markdown():
    lines = []
    lines.append("# AZ-104 Unified Master Error Guide: Shireen Exams #3 & #4")
    lines.append("")
    lines.append("> **Unified Error Post-Mortem:** Complete synthesis of all **48 missed questions** from Shireen Khan Practice Tests #3 & #4.")
    lines.append("> **Candidate Baseline:** Exam #3 (75% - 22 misses) + Exam #4 (71% - 26 misses, speedrun in 78 mins).")
    lines.append("> **Core Mission:** Demystify newly tested concepts from first principles (Mail-Enabled Security Groups, Administrator SSPR Security Question policies, Azure reserved IPs, Storage Archive tier rules, Standard vs Basic Load Balancer boundaries, and App Service backup quirks).")
    lines.append("")
    lines.append("## Executive Error Distribution Matrix")
    lines.append("")
    lines.append("| Architectural Pillar | Exam #3 Misses | Exam #4 Misses | Total Error Count | Focus Severity |")
    lines.append("| :--- | :---: | :---: | :---: | :--- |")
    lines.append("| **Pillar 1: Entra ID Governance, RBAC & SSPR** | 6 | 7 | **13 Questions** | 🔴 High Yield |")
    lines.append("| **Pillar 2: Virtual Networking, Peering & Routing** | 2 | 9 | **11 Questions** | 🔴 Skimming Casualties |")
    lines.append("| **Pillar 3: Azure Load Balancers (Basic vs Standard)** | 0 | 3 | **3 Questions** | 🟡 Core Gotchas |")
    lines.append("| **Pillar 4: Storage Architecture & Access Tiers** | 4 | 3 | **7 Questions** | 🔴 Protocol / Tier Gates |")
    lines.append("| **Pillar 5: Compute, Containers & App Service** | 6 | 3 | **9 Questions** | 🟡 Feature Gates |")
    lines.append("| **Pillar 6: Monitoring, Diagnostics & BCDR** | 4 | 1 | **5 Questions** | 🟢 Quick Wins |")
    lines.append("| **TOTAL COMBINED** | **22** | **26** | **48 Questions** | 🎯 The Exact Path to 85%+ |")
    lines.append("")
    lines.append("---")
    lines.append("")
    lines.append("## 🧠 First-Principles Deep-Dives: The Concepts You Asked About")
    lines.append("")
    lines.append("### 1. What Exactly is a 'Mail-Enabled Security Group'? (The 4 Entra Group Types)")
    lines.append("")
    lines.append("Many candidates are confused by **Mail-Enabled Security Groups** because modern cloud architectures heavily favor pure Security Groups or Microsoft 365 Groups. Here is what it actually is from first principles:")
    lines.append("")
    lines.append("In legacy on-premises Active Directory and Exchange, organizations had two separate needs:")
    lines.append("1. **Distribution Groups:** Send an email to an entire team (e.g., `finance@contoso.com`).")
    lines.append("2. **Security Groups:** Grant NTFS permissions to a folder or assign a Windows security token.")
    lines.append("")
    lines.append("A **Mail-Enabled Security Group** is a hybrid object that possesses **BOTH** an email address (so it receives emails like a distribution list) AND a **Security Identifier (SID / Object ID)** (so it can be used for Access Control Lists and RBAC).")
    lines.append("")
    lines.append("#### The 4 Entra ID Group Types Comparison Matrix")
    lines.append("")
    lines.append("| Group Type | Has Email Address? | Has Security SID? | Can Assign Azure RBAC? | Supported for Group Licensing? | Supported for SSPR Targeting? | Supports Dynamic Rules? |")
    lines.append("| :--- | :---: | :---: | :---: | :---: | :---: | :---: |")
    lines.append("| **Security Group** | ❌ No | ✅ **Yes** | ✅ **Yes** | ✅ **Yes** | ✅ **Yes** | ✅ **Yes** (User & Device) |")
    lines.append("| **Mail-Enabled Security Group** | ✅ **Yes** | ✅ **Yes** | ✅ **Yes** | ✅ **Yes** | ❌ **NO (Forbidden!)** | ❌ No (Direct only) |")
    lines.append("| **Microsoft 365 Group** | ✅ **Yes** | ✅ **Yes** | ✅ **Yes** | ✅ **Yes** | ✅ **Yes** (if securityEnabled) | ✅ **Yes** (User only) |")
    lines.append("| **Distribution Group** | ✅ **Yes** | ❌ No | ❌ No | ❌ No | ❌ No | ❌ No |")
    lines.append("")
    lines.append("> [!IMPORTANT]")
    lines.append("> **🎯 The Golden SSPR vs Licensing Contrast Rule:**")
    lines.append("> - **Group-Based Licensing** supports **all three security-enabled groups**: Security, Mail-Enabled Security, and M365.")
    lines.append("> - **Self-Service Password Reset (SSPR)** supports **ONLY pure Security Groups and M365 Groups**. Mail-Enabled Security Groups are **strictly excluded** because SSPR identity workflows do not support Exchange-synchronized recipient objects.")
    lines.append("")
    lines.append("---")
    lines.append("")
    lines.append("### 2. The Administrator SSPR Trap: Why Administrators Cannot Use Security Questions")
    lines.append("")
    lines.append("You noted: *'I didn't know administrator roles can't use security questions, I've halfly given up on those.'*")
    lines.append("Do NOT give up! This is actually one of the most logical, high-yield security rules Microsoft enforces:")
    lines.append("")
    lines.append("#### The 'Administrator SSPR Policy' (Hardcoded Platform Rule)")
    lines.append("Microsoft enforces a strict, **default administrator password reset policy** on any user holding an administrative directory role (e.g., Global Admin, Helpdesk Admin, User Admin, Billing Admin):")
    lines.append("1. **Admins Require 2 Authentication Methods by Default:** Unlike normal users who can be configured for 1-method reset, administrators must ALWAYS provide 2 distinct verification methods.")
    lines.append("2. **Security Questions are Strictly FORBIDDEN for Admins:** Microsoft considers security questions (mother's maiden name, favorite pet) **too weak and vulnerable to social engineering** to protect privileged accounts! Even if you enable security questions tenant-wide in the SSPR portal blade, **administrative users are blocked from using security questions to reset passwords**!")
    lines.append("3. **Permitted Admin Methods:** Mobile App Notification, Mobile App Code (OATH / Authenticator), Phone Call, SMS, Email, or FIDO2.")
    lines.append("")
    lines.append("#### Who Can Configure Tenant-Wide SSPR vs Who Can Reset Passwords?")
    lines.append("")
    lines.append("| Administrative Directory Role | Can Configure Tenant SSPR Policies? | Can Reset Non-Admin Passwords? | Can Reset Admin Passwords? | Can Configure SSPR Security Questions? |")
    lines.append("| :--- | :---: | :---: | :---: | :---: |")
    lines.append("| **Global Administrator** | ✅ **YES** | ✅ **YES** | ✅ **YES** | ✅ **YES** |")
    lines.append("| **Authentication Policy Administrator** | ✅ **YES** | ❌ No | ❌ No | ✅ **YES** |")
    lines.append("| **Privileged Authentication Admin** | ❌ No | ✅ **YES** | ✅ **YES** (even Global Admins) | ❌ No |")
    lines.append("| **Authentication Administrator** | ❌ No | ✅ **YES** (Non-admins only) | ❌ No | ❌ No |")
    lines.append("| **User Administrator** | ❌ No | ✅ **YES** (Non-admins only) | ❌ No | ❌ No |")
    lines.append("| **Security Administrator** | ❌ No | ❌ No | ❌ No | ❌ No |")
    lines.append("")
    lines.append("> [!WARNING]")
    lines.append("> **⚠️ The Exam Gotcha:** **User Administrator** can create user accounts and reset passwords for standard users, but User Admin **CANNOT** touch authentication methods, configure SSPR, or add security questions. Only **Global Admin** and **Authentication Policy Admin** can configure tenant-wide SSPR properties!")
    lines.append("")
    lines.append("---")
    lines.append("")
    lines.append("### 3. Storage Access Tiers & Early Deletion Penalty Math")
    lines.append("")
    lines.append("Azure Blob Storage charges an early deletion fee if a blob is deleted, overwritten, or moved to another tier before its mandatory minimum retention threshold:")
    lines.append("")
    lines.append("| Access Tier | Minimum Retention Period | Early Deletion Fee Behavior | Supported Redundancy Types |")
    lines.append("| :--- | :---: | :--- | :--- |")
    lines.append("| **Hot Tier** | **0 Days** | **None.** Delete anytime without penalty. | LRS, ZRS, GRS, RA-GRS, GZRS |")
    lines.append("| **Cool Tier** | **30 Days** | Prorated fee if deleted or moved before 30 days. | LRS, ZRS, GRS, RA-GRS, GZRS |")
    lines.append("| **Cold Tier** | **90 Days** | Prorated fee if deleted or moved before 90 days. | LRS, ZRS, GRS, RA-GRS, GZRS |")
    lines.append("| **Archive Tier** | **180 Days** | Prorated fee if rehydrated, deleted, or moved before 180 days. | **LRS, GRS, RA-GRS ONLY** *(NO ZRS, NO GZRS!)* |")
    lines.append("")
    lines.append("---")
    lines.append("")
    lines.append("### 4. Networking Platform Boundaries (The Skimmer Traps)")
    lines.append("")
    lines.append("1. **Azure Reserves the First 4 IPs in Every Subnet:** In `10.0.1.0/24`: `.0` (network), `.1` (gateway), `.2` & `.3` (Azure DNS), and `.255` (broadcast). **`10.0.1.3` CANNOT be assigned! First usable is `.4`.**")
    lines.append("2. **Standard Load Balancer is Closed by Default:** Basic LB is open by default. Standard LB drops all traffic unless an **NSG explicitly allows it**!")
    lines.append("3. **Basic Load Balancer Backend Constraint:** All backend VMs must be in a **single Availability Set** (or single VMSS).")
    lines.append("4. **Azure Firewall Colocation:** Must reside in the **same region AND same Resource Group** as the VNet.")
    lines.append("5. **VNet Peering Disconnected:** A disconnected peering cannot be repaired in place; you must **delete and recreate it**.")
    lines.append("6. **GatewaySubnet Capacity:** S2S VPN requires dedicated `GatewaySubnet`. If workload subnets consume the full VNet CIDR, S2S VPN cannot be created.")
    lines.append("")
    lines.append("---")
    lines.append("")
    lines.append("## 📑 Complete 48 Missed Questions Deep-Dive")
    lines.append("")

    for p in pillars:
        lines.append(f"### {p['title']}")
        lines.append("")
        lines.append(f"*{p['desc']}*")
        lines.append("")

        for item in p['items']:
            ex_num = item['exam']
            qid = item['qid']
            key = f"{ex_num}_{qid}"
            q_dict = e3 if ex_num == 3 else e4
            q = q_dict[str(qid)]
            m = q_meta[key]

            q_clean = q['q_body']
            q_clean = re.sub(r'^Question\s+\d+\s*\n+(Correct|Incorrect)\s*\n*', '', q_clean)
            q_clean = re.sub(r'Your answer is (correct|incorrect)\s*\n*', '', q_clean)
            clean_snippet = q_clean.split('Overall explanation')[0].strip()
            exp = q['explanation'].strip()

            lines.append(f"#### [Exam #{ex_num} - Q{qid:02d}] {m['title']}")
            lines.append("")
            lines.append(f"- **Domain:** `{m['domain']}` | **Pillar Category:** `{item['tag']}`")
            lines.append("")
            lines.append("**Scenario Context:**")
            formatted_snippet = "\n> ".join(clean_snippet.split('\n')[:12])
            lines.append(f"> {formatted_snippet}")
            lines.append("")
            lines.append("> [!IMPORTANT]")
            lines.append(f"> **🎯 Core Platform Rule & Architectural Boundary:**\n> {m['core_rule']}")
            lines.append("")
            lines.append("> [!WARNING]")
            lines.append(f"> **⚠️ The Candidate Trap / Skimming Casualties:**\n> {m['trap']}")
            lines.append("")
            lines.append(f"**Key AZ-104 Takeaway:** `{m['takeaway']}`")
            lines.append("")
            lines.append("<details>")
            lines.append(f"<summary>🔍 Technical Explanation & Microsoft Learn Context</summary>")
            lines.append("")
            lines.append(f"{exp}")
            lines.append("</details>")
            lines.append("")
            lines.append("---")
            lines.append("")

    return "\n".join(lines)

# Generate HTML
def generate_html(md_content):
    html_lines = [
        "<!DOCTYPE html>",
        "<html lang=\"en\">",
        "<head>",
        "  <meta charset=\"UTF-8\">",
        "  <meta name=\"viewport\" content=\"width=device-width, initial-scale=1.0, maximum-scale=5.0\">",
        "  <meta name=\"theme-color\" content=\"#4f46e5\">",
        "  <title>AZ-104 Unified Master Error Guide: Exams #3 & #4 (48 Questions)</title>",
        "  <style>",
        "    :root {",
        "      --bg: #f8fafc;",
        "      --card-bg: #ffffff;",
        "      --border: #e2e8f0;",
        "      --text-main: #0f172a;",
        "      --text-muted: #64748b;",
        "      --accent-blue: #0284c7;",
        "      --accent-indigo: #4f46e5;",
        "      --accent-red: #e11d48;",
        "      --accent-green: #059669;",
        "      --accent-amber: #d97706;",
        "      --font: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif;",
        "    }",
        "    * { box-sizing: border-box; margin: 0; padding: 0; }",
        "    body {",
        "      background-color: var(--bg);",
        "      color: var(--text-main);",
        "      font-family: var(--font);",
        "      line-height: 1.6;",
        "      padding: 1.5rem 1rem 4rem;",
        "    }",
        "    .container { max-width: 1040px; margin: 0 auto; }",
        "    .nav-bar {",
        "      margin-bottom: 1.5rem;",
        "      display: flex;",
        "      justify-content: space-between;",
        "      align-items: center;",
        "      background: #ffffff;",
        "      padding: 0.75rem 1.25rem;",
        "      border-radius: 9999px;",
        "      border: 1px solid var(--border);",
        "      box-shadow: 0 2px 8px rgba(0,0,0,0.04);",
        "      flex-wrap: wrap;",
        "      gap: 0.5rem;",
        "    }",
        "    .nav-bar a {",
        "      color: var(--accent-indigo);",
        "      font-weight: 700;",
        "      font-size: 0.85rem;",
        "      text-decoration: none;",
        "      display: inline-flex;",
        "      align-items: center;",
        "      gap: 0.35rem;",
        "    }",
        "    .nav-bar a:hover { text-decoration: underline; }",
        "    .hero {",
        "      background: linear-gradient(135deg, #1e1b4b 0%, #312e81 100%);",
        "      color: #ffffff;",
        "      padding: 2.25rem 2rem;",
        "      border-radius: 1rem;",
        "      margin-bottom: 2rem;",
        "      box-shadow: 0 10px 25px -5px rgba(0,0,0,0.15);",
        "    }",
        "    .hero h1 { font-size: 1.85rem; font-weight: 800; margin-bottom: 0.5rem; letter-spacing: -0.02em; }",
        "    .hero p { color: #c7d2fe; font-size: 1rem; margin-bottom: 1.25rem; max-width: 850px; }",
        "    .hero-stats {",
        "      display: grid;",
        "      grid-template-columns: repeat(auto-fit, minmax(140px, 1fr));",
        "      gap: 0.75rem;",
        "      margin-top: 1.25rem;",
        "    }",
        "    .stat-pill {",
        "      background: rgba(255,255,255,0.08);",
        "      padding: 0.75rem;",
        "      border-radius: 0.6rem;",
        "      border: 1px solid rgba(255,255,255,0.15);",
        "      text-align: center;",
        "    }",
        "    .stat-pill .num { font-size: 1.35rem; font-weight: 800; color: #a5b4fc; }",
        "    .stat-pill .label { font-size: 0.72rem; text-transform: uppercase; color: #e0e7ff; font-weight: 600; margin-top: 0.2rem; }",
        "    .theory-section {",
        "      background: #ffffff;",
        "      border: 1px solid var(--border);",
        "      border-radius: 0.85rem;",
        "      padding: 1.75rem 2rem;",
        "      margin-bottom: 2.25rem;",
        "      box-shadow: 0 4px 10px rgba(0,0,0,0.03);",
        "    }",
        "    .theory-section h2 { font-size: 1.35rem; font-weight: 800; color: var(--accent-indigo); margin-bottom: 1rem; display: flex; align-items: center; gap: 0.5rem; }",
        "    .theory-section h3 { font-size: 1.1rem; font-weight: 700; color: var(--text-main); margin-top: 1.25rem; margin-bottom: 0.5rem; }",
        "    .theory-section p { font-size: 0.92rem; color: #334155; margin-bottom: 0.75rem; line-height: 1.6; }",
        "    .module-header {",
        "      background: #ffffff;",
        "      border: 1px solid var(--border);",
        "      border-left: 6px solid var(--accent-indigo);",
        "      padding: 1.25rem 1.5rem;",
        "      border-radius: 0.75rem;",
        "      margin-top: 2.5rem;",
        "      margin-bottom: 1.25rem;",
        "      box-shadow: 0 4px 6px -1px rgba(0,0,0,0.04);",
        "    }",
        "    .module-header h2 { font-size: 1.35rem; font-weight: 800; color: var(--text-main); margin-bottom: 0.35rem; }",
        "    .module-header p { font-size: 0.9rem; color: var(--text-muted); }",
        "    .q-card {",
        "      background: var(--card-bg);",
        "      border: 1px solid var(--border);",
        "      border-radius: 0.75rem;",
        "      padding: 1.25rem 1.5rem;",
        "      margin-bottom: 1.25rem;",
        "      box-shadow: 0 2px 5px rgba(0,0,0,0.02);",
        "    }",
        "    .q-card:hover { box-shadow: 0 6px 15px rgba(0,0,0,0.05); }",
        "    .q-header {",
        "      display: flex;",
        "      justify-content: space-between;",
        "      align-items: center;",
        "      margin-bottom: 0.75rem;",
        "      flex-wrap: wrap;",
        "      gap: 0.5rem;",
        "    }",
        "    .q-num { font-size: 1.05rem; font-weight: 800; color: var(--text-main); }",
        "    .badge {",
        "      padding: 0.25rem 0.65rem;",
        "      border-radius: 9999px;",
        "      font-size: 0.72rem;",
        "      font-weight: 700;",
        "      text-transform: uppercase;",
        "      letter-spacing: 0.03em;",
        "    }",
        "    .badge-exam { background: #e0e7ff; color: #3730a3; border: 1px solid #c7d2fe; }",
        "    .badge-tag { background: #f1f5f9; color: #475569; border: 1px solid #e2e8f0; }",
        "    .scenario-box {",
        "      background: #f8fafc;",
        "      border-left: 3px solid #cbd5e1;",
        "      padding: 0.75rem 1rem;",
        "      font-size: 0.88rem;",
        "      color: #334155;",
        "      border-radius: 0 0.4rem 0.4rem 0;",
        "      margin-bottom: 1rem;",
        "      white-space: pre-wrap;",
        "      line-height: 1.5;",
        "    }",
        "    .callout {",
        "      padding: 0.85rem 1.15rem;",
        "      border-radius: 0.55rem;",
        "      margin-bottom: 0.85rem;",
        "      font-size: 0.88rem;",
        "      line-height: 1.55;",
        "    }",
        "    .callout-rule {",
        "      background: #f0fdf4;",
        "      border: 1px solid #bbf7d0;",
        "      border-left: 4px solid var(--accent-green);",
        "      color: #14532d;",
        "    }",
        "    .callout-trap {",
        "      background: #fff1f2;",
        "      border: 1px solid #fecdd3;",
        "      border-left: 4px solid var(--accent-red);",
        "      color: #881337;",
        "    }",
        "    .callout strong { display: block; margin-bottom: 0.25rem; font-weight: 800; font-size: 0.9rem; }",
        "    .takeaway-bar {",
        "      background: #f1f5f9;",
        "      padding: 0.5rem 0.85rem;",
        "      border-radius: 0.4rem;",
        "      font-size: 0.83rem;",
        "      font-weight: 600;",
        "      color: #1e293b;",
        "      margin-bottom: 0.75rem;",
        "    }",
        "    .takeaway-bar code {",
        "      background: #e2e8f0;",
        "      padding: 0.15rem 0.35rem;",
        "      border-radius: 0.25rem;",
        "      color: #0f172a;",
        "      font-size: 0.82rem;",
        "    }",
        "    details {",
        "      background: #fdfdfd;",
        "      border: 1px solid var(--border);",
        "      border-radius: 0.4rem;",
        "      padding: 0.65rem 0.85rem;",
        "      font-size: 0.83rem;",
        "    }",
        "    details summary { cursor: pointer; font-weight: 700; color: var(--accent-blue); outline: none; }",
        "    details .details-content {",
        "      margin-top: 0.65rem;",
        "      color: #475569;",
        "      white-space: pre-wrap;",
        "      line-height: 1.55;",
        "    }",
        "    table { display: block; width: 100%; max-width: 100%; overflow-x: auto; -webkit-overflow-scrolling: touch; border-collapse: collapse; margin: 1rem 0; font-size: 0.86rem; }",
        "    th, td { border: 1px solid var(--border); padding: 0.65rem 0.85rem; text-align: left; }",
        "    th { background: #f1f5f9; font-weight: 700; color: #1e293b; }",
        "    tr:nth-child(even) { background: #f8fafc; }",
        "    code { font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace; overflow-wrap: anywhere; word-break: break-word; }",
        "    pre { max-width: 100%; overflow-x: auto; white-space: pre-wrap; word-break: break-word; }",
        "    html, body { max-width: 100%; overflow-x: hidden; }",
        "    .q-card, .theory-section, .scenario-box, .callout, .details-content, .takeaway-bar { min-width: 0; overflow-wrap: anywhere; word-break: break-word; }",
        "    @media (max-width: 768px) { body { padding: 0.75rem 0.6rem; } .nav-bar { border-radius: 12px; padding: 0.65rem 0.85rem; } .hero { padding: 1.25rem 1rem; } .q-card, .theory-section { padding: 1rem; } }",
        "  </style>",
        "</head>",
        "<body>",
        "  <div class=\"container\">",
        "    <div class=\"nav-bar\">",
        "      <a href=\"index.html\">← Back to AZ-104 Hub</a>",
        "      <div style=\"display:flex; gap:0.65rem;\">",
        "        <a href=\"questions_1_to_88_exam3_master_guide.html\">Exam #3 Guide</a>",
        "        <a href=\"questions_1_to_90_exam4_master_guide.html\">Exam #4 Guide</a>",
        "        <a href=\"combined_exam3_and_exam4_master_error_guide.md\" target=\"_blank\">Markdown (.md)</a>",
        "      </div>",
        "    </div>",
        "",
        "    <div class=\"hero\">",
        "      <h1>AZ-104 Unified Master Error Guide: Exams #3 & #4</h1>",
        "      <p>A complete synthesis of all <strong>48 missed questions</strong> across Shireen Khan Practice Tests #3 & #4. Built from first principles to resolve fundamental conceptual gaps: Mail-Enabled Security Groups, Administrator SSPR Policies & Security Questions, Storage Archive tier rules, Azure Reserved IPs, and Load Balancer SKU traps.</p>",
        "      <div class=\"hero-stats\">",
        "        <div class=\"stat-pill\"><div class=\"num\">48</div><div class=\"label\">Total Errors Synthesized</div></div>",
        "        <div class=\"stat-pill\"><div class=\"num\" style=\"color:#f43f5e;\">13</div><div class=\"label\">Identity & Governance</div></div>",
        "        <div class=\"stat-pill\"><div class=\"num\" style=\"color:#38bdf8;\">11</div><div class=\"label\">Virtual Networking</div></div>",
        "        <div class=\"stat-pill\"><div class=\"num\" style=\"color:#fbbf24;\">7</div><div class=\"label\">Storage & Lifecycle</div></div>",
        "        <div class=\"stat-pill\"><div class=\"num\" style=\"color:#a855f7;\">9</div><div class=\"label\">Compute & Containers</div></div>",
        "        <div class=\"stat-pill\"><div class=\"num\" style=\"color:#22c55e;\">5</div><div class=\"label\">Monitoring & BCDR</div></div>",
        "      </div>",
        "    </div>",
        "",
        "    <div class=\"theory-section\">",
        "      <h2>🧠 Concept Deep-Dive 1: What is a 'Mail-Enabled Security Group'?</h2>",
        "      <p>In Microsoft Entra ID (formerly Azure AD), candidates often mix up group capabilities. A <strong>Mail-Enabled Security Group</strong> originated in Exchange on-premises. It possesses two identities simultaneously: an <strong>Email Address</strong> (can receive group emails) AND a <strong>Security Identifier (SID / Object ID)</strong> (can be used to grant permissions and ACLs).</p>",
        "      <table>",
        "        <thead>",
        "          <tr>",
        "            <th>Group Type</th>",
        "            <th>Has Email?</th>",
        "            <th>Has Security SID?</th>",
        "            <th>Can Assign Azure RBAC?</th>",
        "            <th>Group-Based Licensing?</th>",
        "            <th>SSPR Target Group?</th>",
        "            <th>Dynamic Membership?</th>",
        "          </tr>",
        "        </thead>",
        "        <tbody>",
        "          <tr>",
        "            <td><strong>Security Group</strong></td>",
        "            <td>❌ No</td>",
        "            <td>✅ Yes</td>",
        "            <td>✅ Yes</td>",
        "            <td>✅ <strong>YES</strong></td>",
        "            <td>✅ <strong>YES</strong></td>",
        "            <td>✅ Yes (User/Device)</td>",
        "          </tr>",
        "          <tr>",
        "            <td><strong>Mail-Enabled Security Group</strong></td>",
        "            <td>✅ Yes</td>",
        "            <td>✅ Yes</td>",
        "            <td>✅ Yes</td>",
        "            <td>✅ <strong>YES</strong></td>",
        "            <td>❌ <strong>FORBIDDEN (NO)</strong></td>",
        "            <td>❌ No (Direct only)</td>",
        "          </tr>",
        "          <tr>",
        "            <td><strong>Microsoft 365 Group</strong></td>",
        "            <td>✅ Yes</td>",
        "            <td>✅ Yes</td>",
        "            <td>✅ Yes</td>",
        "            <td>✅ <strong>YES</strong></td>",
        "            <td>✅ <strong>YES</strong> (securityEnabled)</td>",
        "            <td>✅ Yes (User only)</td>",
        "          </tr>",
        "          <tr>",
        "            <td><strong>Distribution Group</strong></td>",
        "            <td>✅ Yes</td>",
        "            <td>❌ No</td>",
        "            <td>❌ No</td>",
        "            <td>❌ No</td>",
        "            <td>❌ No</td>",
        "            <td>❌ No</td>",
        "          </tr>",
        "        </tbody>",
        "      </table>",
        "      <div class=\"callout callout-rule\">",
        "        <strong>🎯 The Golden Heuristic:</strong><br>",
        "        • <strong>Group-Based Licensing:</strong> Supports all 3 security types (Security, Mail-Enabled Security, M365).<br>",
        "        • <strong>SSPR Scoping:</strong> Supports ONLY pure Security Groups and M365 Groups! Mail-Enabled Security groups are <strong>strictly blocked</strong>.",
        "      </div>",
        "    </div>",
        "",
        "    <div class=\"theory-section\">",
        "      <h2>🔐 Concept Deep-Dive 2: Built-in Administrative Roles & The SSPR Security Question Trap</h2>",
        "      <p>Many candidates stumble on questions asking if administrators can use security questions or who can configure SSPR. Here is the exact platform logic:</p>",
        "      <h3>The Hardcoded 'Administrator SSPR Policy'</h3>",
        "      <p>Microsoft enforces an immutable, built-in security policy for all users assigned an administrative directory role:</p>",
        "      <ul style=\"margin-left:1.5rem; font-size:0.9rem; color:#334155; line-height:1.7;\">",
        "        <li><strong>Admins Must Use 2 Methods:</strong> Administrators are always required to authenticate with 2 gates for SSPR.</li>",
        "        <li><strong>Security Questions are FORBIDDEN for Admins:</strong> Microsoft considers security questions vulnerable to social engineering. Even if security questions are turned on for the tenant, <strong>administrators cannot register or use security questions to reset passwords</strong>! Admins must use Microsoft Authenticator, Phone, SMS, or Email.</li>",
        "      </ul>",
        "      <h3>Role Permissions Hierarchy Matrix</h3>",
        "      <table>",
        "        <thead>",
        "          <tr>",
        "            <th>Directory Role</th>",
        "            <th>Can Configure Tenant SSPR?</th>",
        "            <th>Can Reset Non-Admin PW?</th>",
        "            <th>Can Reset Admin PW?</th>",
        "            <th>Can Configure Security Questions?</th>",
        "          </tr>",
        "        </thead>",
        "        <tbody>",
        "          <tr>",
        "            <td><strong>Global Administrator</strong></td>",
        "            <td>✅ <strong>YES</strong></td>",
        "            <td>✅ Yes</td>",
        "            <td>✅ Yes</td>",
        "            <td>✅ <strong>YES</strong></td>",
        "          </tr>",
        "          <tr>",
        "            <td><strong>Authentication Policy Administrator</strong></td>",
        "            <td>✅ <strong>YES</strong></td>",
        "            <td>❌ No</td>",
        "            <td>❌ No</td>",
        "            <td>✅ <strong>YES</strong></td>",
        "          </tr>",
        "          <tr>",
        "            <td><strong>Privileged Authentication Admin</strong></td>",
        "            <td>❌ No</td>",
        "            <td>✅ Yes</td>",
        "            <td>✅ Yes (even Global Admins)</td>",
        "            <td>❌ No</td>",
        "          </tr>",
        "          <tr>",
        "            <td><strong>Authentication Administrator</strong></td>",
        "            <td>❌ No</td>",
        "            <td>✅ Yes</td>",
        "            <td>❌ No</td>",
        "            <td>❌ No</td>",
        "          </tr>",
        "          <tr>",
        "            <td><strong>User Administrator</strong></td>",
        "            <td>❌ No</td>",
        "            <td>✅ Yes</td>",
        "            <td>❌ No</td>",
        "            <td>❌ No</td>",
        "          </tr>",
        "        </tbody>",
        "      </table>",
        "      <div class=\"callout callout-trap\">",
        "        <strong>⚠️ The User Administrator Trap:</strong> User Administrator can create users and reset non-admin passwords, but has <strong>ZERO permissions</strong> to configure tenant SSPR policies or modify authentication methods/security questions!",
        "      </div>",
        "    </div>"
    ]

    # Generate Pillars & Questions
    for p in pillars:
        html_lines.append(f"    <div class=\"module-header\" id=\"{p['id']}\">")
        html_lines.append(f"      <h2>{html.escape(p['title'])}</h2>")
        html_lines.append(f"      <p>{html.escape(p['desc'])}</p>")
        html_lines.append("    </div>")

        for item in p['items']:
            ex_num = item['exam']
            qid = item['qid']
            key = f"{ex_num}_{qid}"
            q_dict = e3 if ex_num == 3 else e4
            q = q_dict[str(qid)]
            m = q_meta[key]

            q_clean = q['q_body']
            q_clean = re.sub(r'^Question\s+\d+\s*\n+(Correct|Incorrect)\s*\n*', '', q_clean)
            q_clean = re.sub(r'Your answer is (correct|incorrect)\s*\n*', '', q_clean)
            clean_snippet = q_clean.split('Overall explanation')[0].strip()
            exp = q['explanation'].strip()

            html_lines.append("    <div class=\"q-card\">")
            html_lines.append("      <div class=\"q-header\">")
            html_lines.append(f"        <div class=\"q-num\">[Exam #{ex_num} - Q{qid:02d}] {html.escape(m['title'])}</div>")
            html_lines.append("        <div style=\"display:flex; gap:0.4rem; align-items:center;\">")
            html_lines.append(f"          <span class=\"badge badge-exam\">Exam #{ex_num}</span>")
            html_lines.append(f"          <span class=\"badge badge-tag\">{html.escape(item['tag'])}</span>")
            html_lines.append("        </div>")
            html_lines.append("      </div>")

            html_lines.append(f"      <div class=\"scenario-box\">{html.escape(clean_snippet[:550])}{'...' if len(clean_snippet) > 550 else ''}</div>")

            html_lines.append("      <div class=\"callout callout-rule\">")
            html_lines.append(f"        <strong>🎯 Core Platform Rule & Architectural Boundary:</strong>")
            html_lines.append(f"        {html.escape(m['core_rule']).replace(chr(10), '<br>')}")
            html_lines.append("      </div>")

            html_lines.append("      <div class=\"callout callout-trap\">")
            html_lines.append(f"        <strong>⚠️ The Candidate Trap & Skimming Casualty:</strong>")
            html_lines.append(f"        {html.escape(m['trap']).replace(chr(10), '<br>')}")
            html_lines.append("      </div>")

            html_lines.append(f"      <div class=\"takeaway-bar\">🔑 Key Takeaway: <code>{html.escape(m['takeaway'])}</code></div>")

            html_lines.append("      <details>")
            html_lines.append("        <summary>🔍 Technical Explanation & Microsoft Learn Context</summary>")
            html_lines.append(f"        <div class=\"details-content\">{html.escape(exp)}</div>")
            html_lines.append("      </details>")
            html_lines.append("    </div>")

    html_lines.append("  </div>")
    html_lines.append("</body>")
    html_lines.append("</html>")
    return "\n".join(html_lines)

# Write output files
md_output = generate_markdown()
with open('/home/actual/projects/az-104/combined_exam3_and_exam4_master_error_guide.md', 'w') as f:
    f.write(md_output)
print(f"Combined Error Markdown guide written: {len(md_output)} bytes.")

html_output = generate_html(md_output)
with open('/home/actual/projects/az-104/combined_exam3_and_exam4_master_error_guide.html', 'w') as f:
    f.write(html_output)
print(f"Combined Error HTML guide written: {len(html_output)} bytes.")

