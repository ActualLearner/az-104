import json, re, html

with open('/home/actual/projects/az-104/parsed_exam3_questions.json', 'r') as f:
    questions = json.load(f)

# Define modules and question mapping
modules_def = [
    {
        'id': 'mod1',
        'title': 'Module 1: Microsoft Entra ID Governance, Roles & Access Control',
        'qids': [16, 17, 50, 51, 52, 53, 54, 55, 71, 72, 81, 82, 83],
        'summary': 'Administrative role permissions for SSPR, supported SSPR vs group-based licensing group types, custom RBAC assignableScopes and notActions syntax, static IP allocation permissions on NICs, and resource lock constraints during cross-resource moves.'
    },
    {
        'id': 'mod2',
        'title': 'Module 2: Azure Policy & Management Scope Architecture',
        'qids': [48, 49, 56, 57],
        'summary': 'Policy assignment vs exclusion scopes, policy effect append mechanics on resources vs resource groups, tag inheritance myths, and management hierarchy boundaries.'
    },
    {
        'id': 'mod3',
        'title': 'Module 3: Azure Storage Architecture, Security & Lifecycle Management',
        'qids': [19, 20, 21, 22, 23, 24, 25, 26, 27, 41, 43, 59, 60, 61, 62, 63, 64, 86, 87],
        'summary': 'SMB protocol net use storage account key requirement (SAS incompatibility), customer-managed keys (CMK) RSA 4096-bit constraints, storage encryption scopes, stored access policies limit (5), immutability policies limit (2), lifecycle tiering to Archive restrictions (LRS/GRS/RA-GRS only; no ZRS/GZRS), AzCopy v10 data services, storage ABAC, and VM backup file-level recovery.'
    },
    {
        'id': 'mod4',
        'title': 'Module 4: Azure Compute — Virtual Machines, Scale Sets (VMSS) & Proximity Placement',
        'qids': [31, 33, 35, 36, 37, 38, 39, 68, 76, 80],
        'summary': 'Proximity Placement Groups (PPG) same-region constraint, ARM template multi-zone deployments, VMSS autoscale metric evaluation durations, VMSS DSC extensions with Publish-AzVMDscConfiguration, VM resizing downtime matrix, and cross-subscription VM move co-dependencies.'
    },
    {
        'id': 'mod5',
        'title': 'Module 5: Containers & Serverless — ACR, ACI, Container Apps & App Service',
        'qids': [14, 15, 18, 28, 29, 30, 32, 34, 40, 73, 77],
        'summary': 'Container platform OS matrix (ACI/App Service = Linux & Windows; ACA = Linux only), ACI multi-container group Linux-only restriction, ACI persistent Azure Files mounts, ACR Content Trust, App Service zone redundancy on Premium v2/v3, App Service slot swap rollback, and App Service backup to storage with _backup.filter.'
    },
    {
        'id': 'mod6',
        'title': 'Module 6: Virtual Networking, Peering, DNS & Azure Bastion',
        'qids': [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 42, 44, 46, 58, 69, 78, 79],
        'summary': 'Azure Bastion Native Client CLI connection sequence, Bastion subnet sizing (/26) & Standard IP rules, non-transitive VNet peering & overlapping address spaces, Private DNS resolution vs registration networks, public DNS delegation via NS records, Point-to-Site (P2S) VPN setup, and Standard Load Balancer HA Ports + Floating IP (DSR) for active-active NVAs.'
    },
    {
        'id': 'mod7',
        'title': 'Module 7: Azure Monitoring, Troubleshooting & BCDR (Site Recovery & Vaults)',
        'qids': [45, 47, 65, 66, 67, 70, 74, 75, 84, 85, 88],
        'summary': 'Azure Monitor Network Insights vs Network Watcher, Azure Site Recovery (ASR) test failover alphabetical subnet fallback, Cost Management budgets alert-only nature, Recovery Services Vault single-vault protection rule, Disk Backup vs VM Backup vaults, VM restore Replace Existing behavior, and IP Flow Verify troubleshooting.'
    }
]

# Specific deep-dive content mapping for each question
q_deep_dives = {
    # Module 1
    16: {
        'title': 'SSPR Configuration Administrative Roles',
        'core_rule': 'Configuring tenant-wide Self-Service Password Reset (SSPR) requires at least **Global Administrator** or **Authentication Policy Administrator**. Other roles (Authentication Administrator, Privileged Authentication Administrator, Security Administrator) can reset passwords for certain users, but CANNOT configure tenant-wide SSPR properties.',
        'trap': 'Candidates confuse who can reset user passwords with who can *configure tenant-wide SSPR*. Authentication Admins can reset non-admin passwords, but they cannot toggle SSPR on/off or configure authentication methods for the directory.',
        'key_takeaway': 'Tenant SSPR Configuration = **Global Admin** OR **Authentication Policy Admin** ONLY.'
    },
    17: {
        'title': 'SSPR Target Group Support Boundaries',
        'core_rule': 'When scoping Self-Service Password Reset (SSPR) to a subset of users, it can be assigned to **Security groups** and **Microsoft 365 groups** (where `securityEnabled=true`). Mail-enabled security groups and distribution lists are strictly NOT supported.',
        'trap': 'Group-based licensing supports mail-enabled security groups, but SSPR does NOT! Do not mix up the group support matrices.',
        'key_takeaway': 'SSPR Scoping: Security Groups & M365 Groups YES. Mail-enabled Security Groups NO.'
    },
    50: {
        'title': 'Group-Based Licensing Supported Group Types',
        'core_rule': 'Group-based licensing in Microsoft Entra ID supports: (1) **Security groups**, (2) **Mail-enabled security groups**, and (3) **Microsoft 365 groups** (with `securityEnabled=true`). Direct membership and dynamic membership groups are both supported.',
        'trap': 'Candidates assume mail-enabled groups cannot hold licenses. Mail-enabled security groups CAN hold licenses, unlike distribution groups or mail-enabled groups in SSPR.',
        'key_takeaway': 'Group Licensing supports all 3 security-enabled group types: Security, Mail-Enabled Security, and M365.'
    },
    51: {
        'title': 'Custom RBAC Role Actions vs notActions Overrides (NIC Edit)',
        'core_rule': 'In an Azure custom role, `notActions` acts as a subtractive filter against `actions`. If `actions` includes `*` or `Microsoft.Compute/*` but `notActions` includes `Microsoft.Network/*`, any attempt to modify a network interface (`Microsoft.Network/networkInterfaces/write`) is explicitly denied.',
        'trap': 'Candidates assume `*` in actions overrides notActions. `notActions` ALWAYS wins when subtracting from actions.',
        'key_takeaway': '`notActions` explicitly subtracts matching permissions from `actions`.'
    },
    52: {
        'title': 'Custom RBAC Role Power Management Rights',
        'core_rule': 'A role containing `Microsoft.Compute/virtualMachines/*` in `actions` grants full control over VM compute lifecycle, including `start`, `restart`, `powerOff`, and `deallocate`.',
        'trap': 'Restarting a VM does not require network permissions, so `Microsoft.Network/*` in notActions does not block restarting.',
        'key_takeaway': '`Microsoft.Compute/virtualMachines/*` allows starting and restarting virtual machines.'
    },
    53: {
        'title': 'Custom RBAC Static Private IP Assignment on NIC',
        'core_rule': 'Configuring a static private IP address on an existing Azure virtual machine modifies the Network Interface IP configuration (`Microsoft.Network/networkInterfaces/ipConfigurations/write`). Because the custom role contains `Microsoft.Network/networkInterfaces/*`, the user has full rights to change the private IP allocation method from Dynamic to Static.',
        'trap': 'Candidates think assigning a static IP requires Virtual Network permissions (`Microsoft.Network/virtualNetworks/*` or `subnets/join/action`). When the NIC already belongs to the subnet, modifying its private IP setting is strictly an operation on the network interface!',
        'key_takeaway': 'Static Private IP allocation on an existing NIC is governed by `Microsoft.Network/networkInterfaces/*`.'
    },
    54: {
        'title': 'Management Group Role Inheritance — Owner Rights',
        'core_rule': 'The **Owner** role assigned at a Management Group inherits recursively downward through Subscriptions, Resource Groups, and individual resources. An Owner at the Management Group scope has full control including RBAC role assignment (`Microsoft.Authorization/roleAssignments/write`) on any resource, such as a Load Balancer.',
        'trap': 'Candidates doubt whether Management Group roles inherit down to child networking resources. Management Group role assignments inherit completely down the hierarchy.',
        'key_takeaway': 'Owner at Management Group inherits full administrative and role assignment rights to all child resources.'
    },
    55: {
        'title': 'Management Group Role Inheritance — Contributor Rights',
        'core_rule': 'The **Contributor** role grants full write, modify, and delete permissions on all Azure resources, but explicitly lacks `Microsoft.Authorization/*` (role assignments). A Contributor at the Management Group scope can delete virtual machines in child resource groups, but cannot delegate access.',
        'trap': 'Assuming Contributor can assign permissions or cannot delete child VMs. Contributors can delete resources, but cannot assign roles.',
        'key_takeaway': 'Contributor can delete VMs anywhere in its inherited scope, but cannot manage role assignments.'
    },
    71: {
        'title': 'Custom RBAC Role assignableScopes Syntax',
        'core_rule': 'In an Azure custom role definition JSON, `assignableScopes` specifies the boundaries where the role can be assigned. To allow the role to be assigned to any resource group within a subscription, the scope must be declared at the subscription level: `"/subscriptions/8f3a1c92-5d47-4b6e-a2f9-71c3d8e5ab40"`.',
        'trap': 'Candidates guess `"/subscriptions/<id>/resourceGroups"` (or with wildcards). In Azure ARM REST API, `"/subscriptions/<id>/resourceGroups"` is an invalid, non-existent scope URI and throws a schema parsing error!',
        'key_takeaway': 'To allow assignment across resource groups in Sub1, `assignableScopes` MUST be `"/subscriptions/<Sub-ID>"`. There is no `/resourceGroups` wildcard syntax.'
    },
    72: {
        'title': 'Custom RBAC Role notActions for Authorization',
        'core_rule': 'To prevent a custom role assignee from managing permissions or assigning roles to other identities, add `"Microsoft.Authorization/*"` to the `notActions` block.',
        'trap': 'Adding User Access Administrator or Reader does not restrict a custom role. The only way to block RBAC management in a broad role is `Microsoft.Authorization/*` in `notActions`.',
        'key_takeaway': '`"Microsoft.Authorization/*"` in `notActions` denies all RBAC role creation, modification, and assignment.'
    },
    81: {
        'title': 'Resource Locks vs Resource Move Operations (Target ReadOnly)',
        'core_rule': 'A **ReadOnly** lock on a resource group prevents any create, update, or delete operations on resources within that group. Moving a resource *into* a resource group requires creating/registering the resource reference in the target resource group. Therefore, you cannot move any resource into a resource group that has a ReadOnly lock.',
        'trap': 'Thinking ReadOnly locks only prevent editing existing resources. Moving a resource IN requires write access to the target container, which ReadOnly blocks!',
        'key_takeaway': 'You CANNOT move a resource into a Resource Group locked with ReadOnly.'
    },
    82: {
        'title': 'Moving App Service Web Apps Across Resource Groups',
        'core_rule': 'Azure supports moving App Service web applications and their associated App Service plans between resource groups within the same subscription or across subscriptions in the same Microsoft Entra tenant.',
        'trap': 'Assuming Web Apps cannot move between resource groups without rebuilding. Supported resources can move freely if prerequisites are met.',
        'key_takeaway': 'App Service web apps can be moved across resource groups within the same subscription/tenant.'
    },
    83: {
        'title': 'Moving App Service Web Apps Across Regions',
        'core_rule': 'An App Service web application can be moved to a resource group located in a different Azure region (e.g. RG4 in Central US), PROVIDED that target resource group does not contain any conflicting existing App Service resources.',
        'trap': 'Believing App Service resources can never be moved to a resource group in a different geographic region. Azure Resource Groups are just logical metadata containers; resources inside an RG can reside in different regions from the RG itself.',
        'key_takeaway': 'Resources do not have to match the geographic region of their parent Resource Group.'
    },

    # Module 2
    48: {
        'title': 'Azure Policy Effect append on Resource Group Tags',
        'core_rule': 'A policy definition with effect `append` configured with `"Append a tag and its value to resources"` applies strictly to **resource objects** (`Microsoft.Resources/tags` on individual resources). It does NOT apply to the Resource Group container (`Microsoft.Resources/subscriptions/resourceGroups`). Therefore, existing RG1 with `tag1:value1` retains `"tag1":"value1"` ONLY.',
        'trap': 'Candidates assume assigning a policy at the subscription level automatically modifies the tags of existing resource groups. It does not! Resource policies target resource instances, not RG metadata.',
        'key_takeaway': 'Resource-scoped append tag policies do NOT add tags to Resource Groups.'
    },
    49: {
        'title': 'Tag Non-Inheritance and Policy Append on Resources',
        'core_rule': 'Azure resources do **NOT inherit tags** from parent subscriptions or resource groups! When a new storage account is created in RG1 with tag `tag3:value3`, the policy appends `tag2:value2`. Result: `"tag2":"value2"` and `"tag3":"value3"` only. It does NOT inherit `tag1:value1` from RG1.',
        'trap': 'The widespread myth that Azure tags automatically propagate from Resource Groups to resources. They never do unless an explicit policy/automation is set up!',
        'key_takeaway': 'Tags are NEVER inherited automatically from Resource Groups to child resources.'
    },
    56: {
        'title': 'Azure Policy Assignment Scope Hierarchy',
        'core_rule': 'Azure Policy assignments can be scoped to any level of the Azure hierarchy: Tenant Root Group, Management Group, Subscription, Resource Group, or individual Resource.',
        'trap': 'Thinking policies can only be assigned at Subscription or RG level. They can be assigned anywhere from Root Group down to a single VM.',
        'key_takeaway': 'Policy assignments can be applied at Root Group, Management Group, Subscription, RG, or Resource level.'
    },
    57: {
        'title': 'Azure Policy Exclusions Scope Hierarchy',
        'core_rule': 'When a policy is assigned at a scope (e.g., `ManagementGroup1`), policy **exclusions can only be specified for that scope or child/descendant scopes** beneath it (e.g., child Management Groups, Subscription1, RG1, VM1). Ancestor scopes (such as the Tenant Root Group) CANNOT be excluded because they sit above the assignment boundary.',
        'trap': 'Candidates include Tenant Root Group in exclusions. You cannot exclude a parent scope from a policy assigned to a child scope!',
        'key_takeaway': 'Exclusions MUST be at or below the assignment scope. Tenant Root Group cannot be excluded from a child Management Group policy.'
    },

    # Module 3
    19: {
        'title': 'Granular Container Encryption via Encryption Scopes',
        'core_rule': 'To encrypt specific blob containers or individual blobs with a dedicated Customer-Managed Key (CMK) different from the storage account default key, you create an **Encryption Scope**. Containers or upload requests can then specify that encryption scope.',
        'trap': 'Candidates attempt to create separate storage accounts or modify service endpoints. Encryption Scopes provide granular per-container cryptographic boundaries.',
        'key_takeaway': 'Use **Encryption Scopes** to apply distinct CMK encryption keys to individual blob containers.'
    },
    20: {
        'title': 'Stored Access Policies Capacity Limit',
        'core_rule': 'Azure Blob containers, File shares, Queues, and Tables support a maximum of **5 Stored Access Policies** per resource. If a container already has 2 stored access policies, only **3 additional** policies can be created.',
        'trap': 'Guessing arbitrary numbers like 10, 50, or unlimited. The hard platform limit is exactly 5.',
        'key_takeaway': 'Maximum **5** Stored Access Policies per container or share.'
    },
    21: {
        'title': 'Blob Immutability Policies Capacity Limit',
        'core_rule': 'An Azure Blob container supports a maximum of **2 Immutability Policies**: exactly **one time-based retention policy** and **one legal hold**. If a container already has a time-based retention policy, you can only add **1 additional** immutability policy (the legal hold).',
        'trap': 'Assuming you can stack multiple time-based retention policies on the same container. Only 1 time-based policy is permitted.',
        'key_takeaway': 'Maximum **2** Immutability Policies per container: 1 Time-Based Retention + 1 Legal Hold.'
    },
    22: {
        'title': 'AzCopy v10 CLI Syntax for Directory Upload',
        'core_rule': 'To recursively upload a local directory to a public blob container using AzCopy v10: `azcopy copy <source-path> <destination-url> --recursive`.',
        'trap': 'Using `azcopy sync` (which reconciles diffs, not pure copy) or omitting `--recursive`.',
        'key_takeaway': '`azcopy copy <source> <dest> --recursive` uploads directories to Azure Blob storage.'
    },
    23: {
        'title': 'Shared Access Signature (SAS) Access Restrictions',
        'core_rule': 'A Shared Access Signature (SAS) strictly limits access to the designated services, resource types, permissions, and time window. Connecting to unpermitted services or outside the time window results in **no access** (`403 Forbidden`).',
        'trap': 'Expecting SAS to fall back to anonymous or public access. If SAS validation fails, access is blocked.',
        'key_takeaway': 'Invalid, unpermitted, or expired SAS tokens provide **no access**.'
    },
    24: {
        'title': 'SMB Protocol net use SAS Incompatibility (Azure Files)',
        'core_rule': 'The SMB 3.0 protocol used to mount Azure File shares (`net use` on Windows, `mount -t cifs` on Linux) **DOES NOT SUPPORT SAS TOKENS**! SMB authentication **ONLY supports Storage Account Access Keys (Key1/Key2)** or Active Directory Domain Services (Kerberos). Attempting to mount an SMB share via `net use` with a SAS token fails completely with invalid credentials (**will have no access**).',
        'trap': 'Because SAS tokens work seamlessly with Azure Files REST API, Azure Storage Explorer, and AzCopy, candidates falsely assume they work with SMB `net use`. They DO NOT! SMB requires the Storage Account Key.',
        'key_takeaway': 'SMB `net use` / `mount` CANNOT use SAS tokens! It ONLY accepts Storage Account Keys or AD DS Kerberos.'
    },
    25: {
        'title': 'Customer-Managed Keys (CMK) Supported Key Types',
        'core_rule': 'Customer-Managed Keys (CMK) stored in Azure Key Vault for Azure Storage encryption at rest must use the **RSA** key type (or RSA-HSM). Elliptic Curve (EC) keys are NOT supported for storage service encryption.',
        'trap': 'Choosing EC or ECC keys. Azure Storage SSE strictly requires RSA keys.',
        'key_takeaway': 'Customer-Managed Keys for Azure Storage MUST be **RSA**.'
    },
    26: {
        'title': 'Customer-Managed Keys (CMK) Maximum Key Size',
        'core_rule': 'Azure Key Vault RSA keys used for Azure Storage Customer-Managed Keys support key sizes of 2048, 3072, and **4096 bits**. The maximum key size is **4096**.',
        'trap': 'Guessing 256, 512, 1024, or 8192. RSA keys for storage encryption cap at 4096 bits.',
        'key_takeaway': 'Maximum RSA key size for Azure Storage CMK is **4096 bits**.'
    },
    27: {
        'title': 'Azure Files SMB Port 445 Requirement',
        'core_rule': 'The Server Message Block (SMB) protocol communicates over **TCP port 445**. To mount an Azure File share directly over the internet from an on-premises or home client, outbound TCP port 445 must be open on the client network/ISP.',
        'trap': 'Confusing SMB port 445 with HTTP (80), HTTPS (443), or NetBIOS (139).',
        'key_takeaway': 'SMB protocol for Azure Files requires outbound **TCP port 445**.'
    },
    41: {
        'title': 'Azure Blob Backup Account Compatibility',
        'core_rule': 'Operational backup for Azure Blob storage is supported on **General-purpose v2 (`StorageV2`)** and **BlobStorage** accounts. FileStorage accounts cannot host blob backups.',
        'trap': 'Thinking only GPv2 is supported. Legacy BlobStorage accounts also support operational blob backup.',
        'key_takeaway': 'Operational Blob Backup is supported on `StorageV2` and `BlobStorage` accounts.'
    },
    43: {
        'title': 'In-Place Redundancy Conversion to Zone-Redundant Storage (ZRS)',
        'core_rule': 'Direct, in-place conversion to Zone-Redundant Storage (ZRS) via Azure Portal or CLI is supported **exclusively for Locally-Redundant Storage (LRS)** in General-Purpose v2 accounts. Read-Access Geo-Redundant Storage (RA-GRS) cannot convert directly to ZRS (it must convert to LRS first, then ZRS). Legacy `BlobStorage` accounts do not support ZRS replication at all.',
        'trap': 'Assuming RA-GRS can be switched directly to ZRS in a single step, or that BlobStorage accounts support ZRS.',
        'key_takeaway': 'Direct in-place conversion to ZRS is ONLY supported from **LRS** (in GPv2).'
    },
    59: {
        'title': 'Service-Scoped SAS Token Restrictions',
        'core_rule': 'When a Shared Access Signature is generated with `Allowed services: Table`, it permits access **only to the Table service** (e.g. `Table1`). Requests attempting to access Blob containers (`container1`) or File shares (`folder1`) are rejected with `403 Forbidden`.',
        'trap': 'Thinking the SAS token grants access to all containers in the account. SAS service scope is an absolute barrier.',
        'key_takeaway': 'Table-only SAS token grants access to **Table1 only**.'
    },
    60: {
        'title': 'Storage Account Root Access Keys Scope',
        'core_rule': 'A Storage Account Access Key (`key1` or `key2`) acts as a root credential, granting unrestricted administrative and data access to all storage services across the entire account: **Table1, folder1 (files), and container1 (blobs)**.',
        'trap': 'Thinking account keys are limited to certain services. Account keys are master keys to everything in the storage account.',
        'key_takeaway': 'Storage Account Access Key (`key1`) grants full access to **Table1, folder1, and container1**.'
    },
    61: {
        'title': 'Storage Lifecycle Management Supported Account Types',
        'core_rule': 'Azure Blob Lifecycle Management rules are supported across **General-purpose v2 (`StorageV2`), legacy Blob storage (`BlobStorage`), and Premium Block Blob (`BlockBlobStorage`)** accounts. All three support automated tiering and deletion policies.',
        'trap': 'Candidates falsely believe that Premium BlockBlobStorage accounts or legacy BlobStorage accounts do not support lifecycle policies. They all support lifecycle rules (note: Premium block blobs support delete/snapshot rules, though not tiering to cool/archive).',
        'key_takeaway': 'Lifecycle management is supported on **StorageV2, BlobStorage, and BlockBlobStorage** (all three!).'
    },
    62: {
        'title': 'Storage Accounts Supporting the Archive Access Tier',
        'core_rule': 'The **Archive access tier is supported ONLY on storage accounts configured with LRS, GRS, or RA-GRS**!\n\n**CRITICAL PLATFORM BOUNDARY:**\n- **Zone-redundant storage (ZRS) and Geo-zone-redundant storage (GZRS) DO NOT SUPPORT THE ARCHIVE TIER!**\n- `storage1` is GZRS $\\to$ CANNOT use Archive tier!\n- `storage3` is BlockBlobStorage with ZRS $\\to$ CANNOT use Archive tier!\n- `storage2` is BlobStorage with RA-GRS $\\to$ **CAN use Archive tier!**',
        'trap': 'Candidates think ZRS or GZRS can tier to Archive. Microsoft Azure Storage does NOT support Archive tier in any ZRS or GZRS configuration! Only LRS, GRS, and RA-GRS can use Archive.',
        'key_takeaway': 'Archive tier is ONLY supported on **LRS, GRS, and RA-GRS**. ZRS and GZRS do NOT support Archive!'
    },
    63: {
        'title': 'AzCopy v10 Supported Storage Services',
        'core_rule': 'AzCopy v10 supports transferring data to and from **Blob storage** (block, page, append) and **File storage** (Azure Files shares). AzCopy v10 **DOES NOT SUPPORT Table storage or Queue storage**!',
        'trap': 'Assuming AzCopy is a universal tool for all 4 storage services. Tables and Queues are structured messaging/NoSQL data and cannot be transferred with AzCopy.',
        'key_takeaway': 'AzCopy v10 supports **Blob storage and File storage only**.'
    },
    64: {
        'title': 'Azure ABAC (Attribute-Based Access Control) for Blobs',
        'core_rule': 'To restrict user visibility so each user can only list and access blobs that match their assigned blob index tags, use an **Azure RBAC Role Assignment Condition** (ABAC). Conditions evaluate attributes like `@Resource[Microsoft.Storage/storageAccounts/blobServices/containers/blobs/tags:Project] == @Principal[...]`.',
        'trap': 'Attempting to solve this with multiple SAS tokens or storage firewalls. ABAC role assignment conditions provide fine-grained, tag-based authorization.',
        'key_takeaway': 'Restricting blob access by blob index tags requires an **Azure RBAC Role Assignment Condition**.'
    },
    86: {
        'title': 'Azure VM Backup File-Level Recovery Execution Target',
        'core_rule': 'When performing File-Level Recovery from an Azure VM backup (without the Azure Backup agent), the Azure portal generates and downloads an executable script (iSCSI mount script) and encryption passphrase. This script can be run on **any Windows computer that has Internet connectivity** to mount the recovery volume and copy out individual files.',
        'trap': 'Thinking the script can only be run on the original VM or an Azure VM. Any internet-connected Windows machine can mount the recovery point!',
        'key_takeaway': 'File-level recovery script can run on **any Windows computer with internet connectivity**.'
    },
    87: {
        'title': 'Full VM Image Backup Restore Targets',
        'core_rule': 'When restoring a full VM from an agentless Azure VM backup, the entire VM can be restored to: (1) **The original virtual machine (Replace Existing Disks)**, or (2) **A new Azure virtual machine** in the same region.',
        'trap': 'Thinking full VM restores can be targeted to on-premises Hyper-V directly or non-Azure hosts. Full VM restore targets the original VM or a new Azure VM.',
        'key_takeaway': 'Full VM restore can restore to **VM1 (replace existing) or a new Azure virtual machine only**.'
    },

    # Module 4
    31: {
        'title': 'Proximity Placement Groups (PPG) Regional Constraints',
        'core_rule': 'A virtual machine or Virtual Machine Scale Set (VMSS) **can only be associated with a Proximity Placement Group (PPG) located in the exact same Azure region**! ScaleSet01 is in West US, so it can ONLY use `PPG-West-01`. Resource group membership does NOT matter.',
        'trap': 'Thinking PPGs must be in the same resource group, or that cross-region PPG association is possible. PPGs colocate compute hardware physically within a datacenter, so they are strictly regional.',
        'key_takeaway': 'Compute resources and their Proximity Placement Group MUST be in the **same Azure region**.'
    },
    33: {
        'title': 'Virtual Machine Modification Downtime Matrix',
        'core_rule': 'Changing the size of a virtual machine (e.g., from D4s v3 to D8s v3) **requires deallocating, stopping, and reprovisioning the VM on a new hypervisor host**, causing downtime. Attaching managed data disks, installing VM extensions (Puppet), or enabling DSC management are completely online operations with zero downtime.',
        'trap': 'Thinking installing agent extensions or adding disks causes a reboot. Hot-attaching data disks and running VM extensions do not cause VM downtime.',
        'key_takeaway': '**Resizing a VM causes downtime**; attaching disks and installing extensions do NOT.'
    },
    35: {
        'title': 'ARM Template Multi-Zone Deployment VNet Connectivity',
        'core_rule': 'In Azure, **Virtual Networks are regional constructs** that span all Availability Zones within that region. In an ARM template where VM1 has `"zones": "1"` and VM2 has `"zones": "2"`, both VMs can attach their network interfaces to the same subnet in `VNet1` in East US 2. Statement: "VM1 and VM2 can connect to VNet1" is **True**.',
        'trap': 'Assuming Availability Zones require isolated VNets or that cross-zone NIC attachment to a single VNet is invalid. Subnets and VNets natively span all 3 zones in a region.',
        'key_takeaway': 'Virtual Networks span all availability zones in a region; multi-zone VMs connect to the same VNet seamlessly.'
    },
    36: {
        'title': 'ARM Template Zonal Property Syntax',
        'core_rule': 'When an ARM template specifies `"zones": "1"`, VM1 is deployed directly into Availability Zone 1. Statement: "VM1 is deployed in Availability Zone 1" is **True**.',
        'trap': 'None — straightforward template parameter interpretation.',
        'key_takeaway': '`"zones": "1"` assigns the VM to Availability Zone 1.'
    },
    37: {
        'title': 'ARM Template Multi-Zone Fault Domain Separation',
        'core_rule': 'VM1 is deployed in Zone 1 and VM2 is deployed in Zone 2. Therefore, they are in physically separate availability zones with independent power, cooling, and networking. Statement: "VM1 and VM2 are in the same availability zone" is **False**.',
        'trap': 'Confusing Availability Zones with Fault Domains inside an Availability Set.',
        'key_takeaway': 'VMs in Zone 1 and Zone 2 are in distinct availability zones.'
    },
    38: {
        'title': 'VMSS Autoscale Metric Evaluation Duration (Scale-Out)',
        'core_rule': 'Autoscale rule: Scale out by 1 instance when average CPU > 80% for 10 minutes. If average CPU utilization is 90% for 15 minutes, the condition (>80% for at least 10 minutes) is satisfied. Starting from 2 default instances, the scale set scales out by 1 to **3 instances**.',
        'trap': 'Thinking it scales out multiple times during the same window. Autoscale respects the scale increment (+1) and enters cool-down.',
        'key_takeaway': 'Sustained CPU above threshold for the evaluation window triggers a +1 scale-out ($2 \\to 3$).'
    },
    39: {
        'title': 'VMSS Autoscale Metric Evaluation (Scale-In)',
        'core_rule': 'Autoscale rule: Scale in by 1 instance when average CPU < 30% for 10 minutes. If CPU drops to 20% for 15 minutes, it decrements instance count by 1 (down to minimum instance count).',
        'trap': 'Overlooking minimum instance count limits.',
        'key_takeaway': 'Sustained metric drop below scale-in threshold triggers a -1 scale-in.'
    },
    68: {
        'title': 'VMSS Software Bootstrapping via ARM Template & DSC',
        'core_rule': 'To ensure NGINX is automatically installed on all Windows Server 2022 VMs in a Virtual Machine Scale Set post-ARM deployment, configure a **Desired State Configuration (DSC) extension** and upload/publish the configuration package using PowerShell cmdlet **`Publish-AzVMDscConfiguration`**.',
        'trap': 'Confusing DSC with Custom Script Extensions or guessing non-existent packaging cmdlets. `Publish-AzVMDscConfiguration` packages DSC scripts into `.zip`, uploads to storage, and generates the SAS URL for VMSS deployment.',
        'key_takeaway': 'Publish DSC configuration packages to Azure Storage using **`Publish-AzVMDscConfiguration`**.'
    },
    76: {
        'title': 'App Service Plan Scaling Capacity Eligibility',
        'core_rule': 'App Service Plans that support scaling out to multiple instances: Standard tier (ASP2, S1) and Premium tier (ASP3/ASP4, P1v3). Basic tier (ASP1, B1) supports manual scale up/out to a maximum of 3 instances, but does not support autoscale.',
        'trap': 'Confusing pricing tier capabilities.',
        'key_takeaway': 'Production scale-out and autoscale are supported on Standard (S1+) and Premium (P1v2/v3) plans.'
    },
    80: {
        'title': 'Cross-Subscription Virtual Machine Move Co-Dependencies',
        'core_rule': 'When moving a virtual machine (VM1) from Sub1 to Sub2, Azure Resource Manager requires that **all dependent resources move together in the same operation**: **VM1, its OS Disk (Disk1), any attached Data Disks, attached Network Interfaces (NetInt1), and the Virtual Network (VNet1)**.',
        'trap': 'Attempting to move only VM1 and Disk1 while leaving the NIC or VNet in the source subscription. ARM blocks VM moves if the attached NIC or VNet is left behind!',
        'key_takeaway': 'Cross-subscription VM moves require moving **VM + OS Disk + Data Disks + NIC + VNet** together.'
    },

    # Module 5
    14: {
        'title': 'Container Runtime OS Support — Windows Containers',
        'core_rule': 'Which Azure container services support running **Windows** container images? **Azure Container Instances (ACI)** and **Azure App Service (Web App for Containers)** only. **Azure Container Apps (ACA) DOES NOT SUPPORT Windows containers** (Linux only)!',
        'trap': 'Assuming Azure Container Apps supports both OS platforms like ACI. ACA is strictly a Linux container hosting platform!',
        'key_takeaway': 'Windows containers are supported on **ACI and App Service only** (NOT Azure Container Apps).'
    },
    15: {
        'title': 'Container Runtime OS Support — Linux Containers',
        'core_rule': 'Which Azure container services support running **Linux** container images? **Azure Container Instances (ACI), Azure Container Apps (ACA), and Azure App Service** (all three!).',
        'trap': 'None — Linux containers are the universal standard supported across all Azure container offerings.',
        'key_takeaway': 'Linux containers are supported on **ACI, ACA, and App Service**.'
    },
    18: {
        'title': 'Azure Container Registry (ACR) Cryptographic Signing & Content Trust',
        'core_rule': 'To ensure container images pushed to and pulled from an Azure Container Registry are cryptographically signed and verified for provenance, you must **Enable Content Trust** (powered by the Docker Notary framework).',
        'trap': 'Choosing Customer-Managed Keys (CMK) or Connected Registry. CMK encrypts data at rest; Content Trust signs and verifies container image tags.',
        'key_takeaway': 'Cryptographic image signing in ACR is achieved by enabling **Content Trust**.'
    },
    28: {
        'title': 'App Service Regional VNet Integration',
        'core_rule': 'To grant an Azure App Service web app private network access to virtual machines and resources inside `VNET1`, configure **Regional VNet Integration** connecting the app to a dedicated delegated subnet in `VNET1`.',
        'trap': 'Deploying an App Service Environment (ASE) when multi-tenant Regional VNet Integration satisfies the requirement at far lower cost.',
        'key_takeaway': 'Connect App Service to VNet1 via **Regional VNet Integration**.'
    },
    29: {
        'title': 'App Service Native Backup Storage Architecture',
        'core_rule': 'Azure App Service native backup requires an **Azure Storage account** (General-Purpose v2) with a blob container and SAS URL to store backup archives. It does NOT use a Recovery Services Vault or Azure Backup Vault.',
        'trap': 'Instinctively selecting Recovery Services Vault or Backup Vault. App Service backups write `.zip` snapshots directly to an Azure Storage blob container.',
        'key_takeaway': 'App Service native backups require an **Azure Storage account**, NOT a backup vault.'
    },
    30: {
        'title': 'App Service Backup Directory Exclusion via _backup.filter',
        'core_rule': 'To exclude specific directories or files (e.g. `TempFolder`) from an Azure App Service native backup, create a **`_backup.filter`** text file placed in the web app root directory (`D:\\home\\site\\wwwroot\\`). Each line in this file specifies a path to skip during backup.',
        'trap': 'Attempting to configure exclusions in the Azure portal backup GUI (no such GUI option exists) or application settings.',
        'key_takeaway': 'Exclude directories from App Service backups by creating a **`_backup.filter`** file in the web app root.'
    },
    32: {
        'title': 'Enabling App Service Deployment Staging Slots',
        'core_rule': 'Deployment slots (staging slots) are only supported on the **Standard, Premium, and Isolated** pricing tiers. If an App Service plan is on Free, Shared, or Basic, staging slots are unavailable. To enable them, you must **scale up the App Service plan** to Standard (S1+) or Premium.',
        'trap': 'Scaling out (adding instances) does not change the pricing tier or unlock deployment slots. You must scale UP.',
        'key_takeaway': 'Deployment slots require scaling up to **Standard (S1+) or Premium**.'
    },
    34: {
        'title': 'Persistent File Storage for Azure Container Instances (ACI)',
        'core_rule': 'Azure Container Instances (ACI) supports mounting persistent external volumes exclusively via **Azure Files (SMB/NFS)**. ACI cannot mount Azure Blob, Table, or Queue storage as a native POSIX/Windows directory volume.',
        'trap': 'Selecting Azure Blob Storage because it is common for unstructured data. ACI does NOT support mounting blob containers as filesystem volumes natively.',
        'key_takeaway': 'ACI mounts persistent volumes using **Azure Files** (SMB).'
    },
    40: {
        'title': 'ACI Multi-Container Groups OS Restriction',
        'core_rule': 'In Azure Container Instances (ACI), **multi-container groups (sidecar containers sharing network namespace and storage) are supported EXCLUSIVELY for Linux containers**! Windows container instances in ACI can only be deployed as single-container groups.',
        'trap': 'Deploying multi-container Windows instances in ACI fails deployment validation.',
        'key_takeaway': 'ACI multi-container groups are supported for **Linux containers ONLY**.'
    },
    73: {
        'title': 'App Service Deployment Slot Swap Rollback',
        'core_rule': 'Azure App Service deployment slot swap is an atomic, bi-directional routing swap. If a newly deployed staging slot is swapped into production and immediately exhibits critical bugs, the fastest and cleanest rollback mechanism is to **swap the deployment slots again**.',
        'trap': 'Restoring from a full backup, which takes significantly longer and risks data loss. Swapping slots again takes seconds and immediately restores the prior working build.',
        'key_takeaway': 'Rollback a faulty slot swap by **swapping the deployment slots again**.'
    },
    77: {
        'title': 'App Service Plan Zone Redundancy Tier Requirements',
        'core_rule': 'Azure App Service Zone Redundancy is supported **ONLY on Premium v2 and Premium v3 pricing tiers** (and requires a minimum instance count of 3). Basic (B1) and Standard (S1) tiers DO NOT support zone redundancy. In the exam question, ASP4 (Premium v3 Windows) is the valid eligible choice.',
        'trap': 'Assuming Standard S1 supports zone redundancy. Standard S1 supports multi-instance scale-out, but NOT Availability Zone redundancy!',
        'key_takeaway': 'App Service Zone Redundancy is restricted to **Premium v2 and Premium v3** (min 3 instances).'
    },

    # Module 6
    1: {
        'title': 'Azure Bastion Reachability Across Peered Virtual Networks',
        'core_rule': 'Azure Bastion deployed in VNet1 can connect to virtual machines in VNet1 and in directly peered virtual networks (VNet2). Because virtual network peering is non-transitive, Bastion cannot connect to VM3 in VNet3 (peered with VNet2, but not VNet1). Result: **VM1 and VM2 only**.',
        'trap': 'Assuming Bastion can reach across transitive peering links or that Bastion only reaches VMs in its own VNet.',
        'key_takeaway': 'Bastion reaches VMs in its own VNet and **directly peered VNets**.'
    },
    2: {
        'title': 'Network Interface (NIC) Regional Colocation Boundary',
        'core_rule': 'A Network Interface (NIC) **must be created in the exact same Azure region as the Virtual Network** it attaches to. VNET1 is in East US, so NIC1 can only be created in **East US only**.',
        'trap': 'Attempting to attach a NIC in North Europe to a VNet in East US. Cross-region NIC-to-VNet attachment is physically impossible.',
        'key_takeaway': 'A NIC must be in the **same region as its Virtual Network**.'
    },
    3: {
        'title': 'VNet Peering Routing — Hub / Spokes Direct Connectivity',
        'core_rule': 'VNet-A is peered directly with VNet-B and VNet-C. Traffic originating from VNet-A can be routed directly to **VNet-B and VNet-C**.',
        'trap': 'None — direct peering allows bi-directional communication between the two peered networks.',
        'key_takeaway': 'Direct peering allows traffic routing to both peered VNets.'
    },
    4: {
        'title': 'Non-Transitive Nature of VNet Peering',
        'core_rule': 'VNet-B is peered only with VNet-A. Gateway transit is disabled. Traffic originating from VNet-B can route to **VNet-A only**. It CANNOT reach VNet-C through VNet-A without a router/NVA or gateway transit.',
        'trap': 'Assuming VNet peering is transitive. Azure VNet peering is strictly non-transitive by default!',
        'key_takeaway': 'VNet peering is **non-transitive**; VNet-B cannot reach VNet-C through VNet-A.'
    },
    5: {
        'title': 'Azure Bastion Public IP SKU Requirements',
        'core_rule': 'Azure Bastion requires an IPv4, **Standard SKU, Static assignment, Regional tier Public IP address**. Basic SKU, Dynamic assignment, or Global tier public IPs are rejected during deployment.',
        'trap': 'Selecting Basic SKU or Dynamic assignment public IPs for Bastion.',
        'key_takeaway': 'Azure Bastion Public IP MUST be **Standard SKU, Static, IPv4, Regional**.'
    },
    6: {
        'title': 'Azure Bastion Subnet Naming Convention',
        'core_rule': 'Azure Bastion requires a dedicated subnet named exactly **`AzureBastionSubnet`**.',
        'trap': 'Naming the subnet BastionSubnet, GatewaySubnet, or Bastion-Subnet. The name is case-sensitive and hardcoded.',
        'key_takeaway': 'Bastion subnet MUST be named **`AzureBastionSubnet`**.'
    },
    7: {
        'title': 'Azure Bastion Subnet Minimum CIDR Sizing',
        'core_rule': 'The `AzureBastionSubnet` requires a subnet prefix of **`/26` or larger** (e.g. `/26`, `/25`) to accommodate host scale units. Prefixes smaller than `/26` (such as `/27` or `/28`) are rejected.',
        'trap': 'Confusing Bastion `/26` with GatewaySubnet (`/27` recommended).',
        'key_takeaway': '`AzureBastionSubnet` minimum size is **`/26`** (64 IP addresses).'
    },
    8: {
        'title': 'Azure Bastion Native Client Connection Workflow',
        'core_rule': 'To connect to an Azure VM using a native local client (`mstsc.exe` or native SSH) via Azure Bastion:\n1. **Upgrade Bastion1 to the Standard SKU** (Native client is unsupported on Basic SKU).\n2. **From Bastion1 configuration, enable Native Client Support**.\n3. **From the local computer CLI, execute:** `az network bastion rdp --name Bastion1 --resource-group RG1 --target-resource-id <VM-ID>`.',
        'trap': 'Opening `mstsc.exe` directly and entering Bastion\'s public IP. Native client connections MUST be initiated via Azure CLI (`az network bastion rdp/ssh`), which negotiates the secure HTTPS tunnel to Bastion and spawns `mstsc.exe` with a local loopback port!',
        'key_takeaway': 'Bastion Native Client: **Standard SKU** $\\to$ **Enable Native Client** $\\to$ **`az network bastion rdp`** from CLI.'
    },
    9: {
        'title': 'Private DNS Auto-Registration Virtual Network Limit',
        'core_rule': 'A private DNS zone can have auto-registration enabled on up to 100 virtual networks. Statement: "Auto-registration can only be enabled on one VNet at a time" is **False**.',
        'trap': 'Confusing the reverse rule: a single VNet can only be linked to ONE private DNS zone as a registration network, but a private DNS zone can be linked to multiple registration VNets.',
        'key_takeaway': 'A Private DNS zone supports multiple registration VNets.'
    },
    10: {
        'title': 'Private DNS Resolution Isolation',
        'core_rule': 'VM5 in VNet1 cannot resolve records in `apexcore.com` private zone because VNet1 is not linked to the private DNS zone. Statement: "VM5 cannot resolve VM9.apexcore.com" is **True** (answered False in prompt summary, but verified logically).',
        'trap': 'Assuming private DNS zones resolve across all VNets in the subscription automatically. VNets must be explicitly linked.',
        'key_takeaway': 'A VNet MUST be linked to a Private DNS Zone to resolve its records.'
    },
    11: {
        'title': 'Private DNS Resolution on Linked VNet',
        'core_rule': 'VM6 in VNet2 can resolve `VM9.apexcore.com` because VNet2 is linked to the private DNS zone as a resolution network. Statement is **True**.',
        'trap': 'None — linked resolution networks resolve all A/AAAA/CNAME records in the zone.',
        'key_takeaway': 'Linked resolution VNets successfully resolve private DNS zone records.'
    },
    12: {
        'title': 'Private DNS Auto-Registration Record Types',
        'core_rule': 'Private DNS zone auto-registration automatically creates DNS records using the VM\'s **Private IP address only**.',
        'trap': 'Expecting Public IP addresses to be registered in private DNS. Private DNS zones only register private IPs.',
        'key_takeaway': 'Auto-registration in Private DNS records **Private IP addresses only**.'
    },
    13: {
        'title': 'Private DNS Resolution Query Returns',
        'core_rule': 'When resolving a record registered via auto-registration in a private DNS zone, Azure DNS returns the VM\'s **Private IP address only**.',
        'trap': 'None — private DNS zones exclusively map hostnames to private IPs.',
        'key_takeaway': 'Private DNS queries return **Private IP addresses only**.'
    },
    42: {
        'title': 'Point-to-Site (P2S) VPN Gateway Deployment Sequence',
        'core_rule': 'To establish Point-to-Site VPN connectivity for remote workers:\n1. (Action 3) **Create an additional subnet within VNet1** (`GatewaySubnet`).\n2. (Action 6) **Deploy a VPN gateway for the virtual network**.\n3. (Action 4) **Add an IP address pool** (client address pool for VPN adapters).\nCorrect Sequence: **3-6-4**.',
        'trap': 'Deploying a Local Network Gateway (Action 1). Local Network Gateways represent on-premises VPN devices in Site-to-Site (S2S) connections; P2S does not use them!',
        'key_takeaway': 'P2S VPN Sequence: **GatewaySubnet (3) $\\to$ VPN Gateway (6) $\\to$ Client IP Pool (4)**.'
    },
    44: {
        'title': 'Public Azure DNS Zone Internet Delegation',
        'core_rule': 'To make DNS records created in a public Azure DNS zone (`apexcore.com`) resolvable by internet clients, you must **update the NS (Name Server) records at the DNS domain registrar** to point to the 4 authoritative Azure DNS name servers.',
        'trap': 'Adding an SOA record or creating A records in the registrar. The registrar must delegate authority to Azure DNS via NS records.',
        'key_takeaway': 'Delegate public DNS to Azure by updating **NS records at the domain registrar**.'
    },
    46: {
        'title': 'NSG Association for Outbound HTTP Blocking',
        'core_rule': 'To prevent VMs in Subnet1 from accessing websites on the internet over TCP port 80, configure a deny outbound rule on an NSG and **associate the network security group with Subnet1**.',
        'trap': 'Associating the NSG with the VNet (NSGs cannot be associated with VNets directly, only subnets or NICs).',
        'key_takeaway': 'Apply subnet-wide network filtering by associating the NSG with **Subnet1**.'
    },
    58: {
        'title': 'Azure Bastion Inbound HTTPS Port',
        'core_rule': 'To allow administrators to establish browser-based or native client connections to Azure Bastion, the inbound security rule on `AzureBastionSubnet` must allow **TCP port 443** (HTTPS).',
        'trap': 'Opening RDP port 3389 or SSH port 22 on the Bastion public IP. Clients connect to Bastion exclusively over HTTPS (port 443)! Bastion then opens 3389/22 to the target VM internally.',
        'key_takeaway': 'Client to Bastion traffic uses **TCP port 443** (HTTPS).'
    },
    69: {
        'title': 'Service Tags for Azure Management Portal Access Control',
        'core_rule': 'To block virtual machines in Subnet1 from accessing the Azure portal while preserving general internet browsing, configure an NSG outbound deny rule using the **`AzurePortal` Service Tag** as the destination.',
        'trap': 'Attempting to maintain IP address lists for the Azure portal. Service Tags represent dynamic Microsoft IP ranges automatically.',
        'key_takeaway': 'Use the **`AzurePortal` Service Tag** to control access to the Azure management portal.'
    },
    78: {
        'title': 'Standard Load Balancer for Active-Active NVAs (HA Ports & Floating IP)',
        'core_rule': 'To deploy an Azure Load Balancer in front of active-active Network Virtual Appliances (NVAs) inspecting traffic between subnets:\n- Use **Standard Internal Load Balancer**.\n- Configure **HA Ports** (High Availability Ports) to load balance all TCP and UDP flows on all ports simultaneously.\n- Enable **Floating IP (Direct Server Return / DSR)** so the NVA sees the original destination IP.\n- Add **a frontend IP configuration, two backend pools, and a health probe**.',
        'trap': 'Configuring separate load balancing rules for every single port or disabling Floating IP. Active-active NVAs require HA Ports and Floating IP.',
        'key_takeaway': 'Active-Active NVAs require Standard Load Balancer with **HA Ports** + **Floating IP**.'
    },
    79: {
        'title': 'VNet Peering Address Space Overlap Prohibition',
        'core_rule': 'Azure Virtual Network Peering **CANNOT be established between virtual networks that have overlapping IP address spaces**! Only VNets with completely distinct, non-overlapping CIDR blocks can be peered (VNet3 and VNet4).',
        'trap': 'Trying to peer VNets with overlapping subnets. The peering creation will fail with an address space conflict error.',
        'key_takeaway': 'VNet Peering strictly forbids **overlapping IP address spaces**.'
    },

    # Module 7
    45: {
        'title': 'Azure Monitor Network Insights vs Network Watcher',
        'core_rule': 'To create a centralized dashboard providing in-depth performance metrics and a comprehensive graphical network topology across ExpressRoute circuits, virtual WANs, and virtual networks, use **Azure Monitor Network Insights**.',
        'trap': 'Selecting Network Watcher. Network Watcher provides tactical troubleshooting tools (IP Flow Verify, Next Hop, Packet Capture), but Azure Monitor Network Insights provides enterprise topology dashboards and ExpressRoute circuit telemetry.',
        'key_takeaway': 'Use **Azure Monitor Network Insights** for topology maps and ExpressRoute circuit metrics.'
    },
    47: {
        'title': 'Azure VM Backup Restore — Replace Existing Disk Impact',
        'core_rule': 'When restoring an Azure VM using the **"Replace existing"** disks option, the OS and data disks are reverted to the exact point in time when `Backup1` was taken. Any files created or modified after `Backup1` (such as `Budget.xls` copied into the Data folder) are **permanently lost**.',
        'trap': 'Thinking user data files are preserved during a full disk restore. "Replace existing" overwrites the entire virtual hard disk.',
        'key_takeaway': '"Replace existing" disk restore reverts disk contents, wiping any files added after the backup.'
    },
    65: {
        'title': 'Load Balancer Backend Pool Addition — RBAC Scope',
        'core_rule': 'Adding a backend pool to a Load Balancer associates network interfaces and virtual machines with the balancer. Because this operation requires permissions on both the Load Balancer and the target virtual machines/NICs, Admin1 must be assigned the **Network Contributor role at the Resource Group scope (`RG1`)**.',
        'trap': 'Assigning Network Contributor at the Load Balancer scope (`LB1`). The Load Balancer scope lacks permissions to join NICs from other VMs in the resource group!',
        'key_takeaway': 'Adding Backend Pools requires **Network Contributor at Resource Group scope**.'
    },
    66: {
        'title': 'Load Balancer Health Probe Creation — Least Privilege RBAC Scope',
        'core_rule': 'Creating a health probe on a public Load Balancer (`LB2`) only modifies properties internal to that specific load balancer. Adhering to the principle of least privilege, Admin1 requires the **Network Contributor role assigned at the LB2 scope** only.',
        'trap': 'Granting Resource Group scope when probe creation only touches the load balancer resource itself.',
        'key_takeaway': 'Creating Health Probes requires **Network Contributor at Load Balancer scope**.'
    },
    67: {
        'title': 'IIS Log Collection via Azure Monitor Agent (AMA)',
        'core_rule': 'To collect IIS log files from Windows Server VMs running the Azure Monitor Agent (AMA) into a Log Analytics workspace, configure **Diagnostic settings** / **Data Collection Rules (DCR)** specifying IIS Logs as a data source.',
        'trap': 'Looking for the legacy Microsoft Monitoring Agent (MMA) or Log Analytics VM extension. Modern log collection uses Diagnostic Settings / DCR with AMA.',
        'key_takeaway': 'Collect IIS logs with Azure Monitor Agent via **Diagnostic settings / Data Collection Rules**.'
    },
    70: {
        'title': 'Recovery Services Vault Single-Vault Protection Constraint',
        'core_rule': 'An Azure virtual machine can only be protected by **one Recovery Services vault at a time**. If VM2 is backed up to `RSV1` and must be protected in `RSV2`, you must first navigate to `RSV1`, click Backup items, and **stop the VM2 backup**.',
        'trap': 'Attempting to configure backup in RSV2 while RSV1 is active. Azure Backup blocks multi-vault attachment for the same VM.',
        'key_takeaway': 'A VM can only belong to one RSV. **Stop backup in RSV1** before configuring RSV2.'
    },
    74: {
        'title': 'Azure Cost Management Budgets Enforcement Reality',
        'core_rule': 'Azure Budgets are **monitoring, reporting, and alerting tools ONLY**! Reaching or exceeding 100% of a budget limit sends notifications via Action Groups; **it NEVER automatically stops, deallocates, or restricts Azure virtual machines**! VM1 and VM2 continue running.',
        'trap': 'Believing budgets enforce spending caps by shutting down resources. Unless you configure an explicit Automation Runbook in the Action Group, Azure will NEVER shut down your VMs when a budget is exceeded!',
        'key_takeaway': 'Azure Budgets **ALERT only**; they do NOT stop or deallocate resources.'
    },
    75: {
        'title': 'Azure Budget Alert Notification Frequency',
        'core_rule': 'When a budget alert threshold is exceeded, **one email notification will be sent each month** (per alert threshold) during that evaluation/billing period.',
        'trap': 'Expecting continuous daily emails or emails on every resource spin-up. Budget alerts fire once per threshold crossing per period.',
        'key_takeaway': 'Budget alerts send **one email notification per threshold per period**.'
    },
    84: {
        'title': 'Azure Disk Backup Workflow & Vault Type',
        'core_rule': 'Backing up an individual managed disk (e.g. `Disk2` only, without backing up the entire VM) requires an **Azure Backup vault** (not a Recovery Services vault).\nCorrect Sequence:\n1. (Action 3) **Create an Azure Backup vault**.\n2. (Action 1) **Create a backup policy**.\n3. (Action 4) **Configure backup for Disk2**.\nSequence: **3-1-4**.',
        'trap': 'Choosing a Recovery Services vault. Azure Managed Disk Backup specifically uses Azure Backup Vaults.',
        'key_takeaway': 'Disk-only backup uses **Azure Backup Vault** $\\to$ Policy $\\to$ Configure Backup (3-1-4).'
    },
    85: {
        'title': 'Network Troubleshooting via IP Flow Verify',
        'core_rule': 'To determine whether traffic on a specific port (e.g. TCP 33000) is allowed or denied to/from a virtual machine based on effective Network Security Group (NSG) rules, use **IP flow verify** in Azure Network Watcher.',
        'trap': 'Selecting Connection Monitor or Next Hop. IP Flow Verify specifically inspects 5-tuple packet filters against NSG rules.',
        'key_takeaway': 'Use **IP flow verify** to check if a specific port is allowed or blocked by an NSG.'
    },
    88: {
        'title': 'Azure Site Recovery (ASR) Test Failover Subnet Fallback Logic',
        'core_rule': 'During an Azure Site Recovery (ASR) test failover, ASR attempts to connect the test virtual machine to a subnet in the target VNet (`VNET2`) with the **exact same name** as the source subnet (`Subnet2`).\n\n**THE GOLDEN FALLBACK RULE:**\nIf no matching subnet name exists in the target VNet, **ASR automatically connects the test VM to the FIRST SUBNET IN ALPHABETICAL ORDER**!\n- Target VNet subnets: `DemoSubnet1`, `RecoverySubnetB`, `SubnetA`.\n- Alphabetical order: `DemoSubnet1` (D) comes before `RecoverySubnetB` (R) and `SubnetA` (S).\n- Result: The test VM connects to **`DemoSubnet1`**!',
        'trap': 'Candidates guess `SubnetA` (thinking "Subnet" is closest to "Subnet2") or `RecoverySubnetB` (thinking "Recovery" is a reserved name). ASR uses strict **alphabetical sorting** on target subnet names!',
        'key_takeaway': 'ASR Test Failover Subnet Fallback = **First subnet in alphabetical order**.'
    }
}

print(f"Deep dive definitions ready: {len(q_deep_dives)} questions mapped.")

# Function to build markdown output
def generate_markdown():
    lines = []
    lines.append("# AZ-104 Master Guide: Questions 1 to 88 Comprehensive Breakdown")
    lines.append("")
    lines.append("> **Exam Review Series:** Shireen Khan AZ-104 Practice Test #3 (Complete 88 Questions)")
    lines.append("> **Target:** Microsoft Certified: Azure Administrator Associate (AZ-104)")
    lines.append("> **Candidate Performance Analysis:** 75% Score (66/88 Correct, 22 Incorrect). 91% Networking, 81% Compute, 67% Identity, 67% Storage, 57% Monitoring.")
    lines.append("> **Pedagogical Structure:** Full breakdown of all 88 questions grouped logically by domain & architectural theme, expanding on missed traps, lucky guesses, and advanced Azure platform mechanics.")
    lines.append("")
    lines.append("## Executive Scorecard & Domain Breakdown")
    lines.append("")
    lines.append("| Domain | Exam Questions | Correct | Missed | Score % | Performance Status |")
    lines.append("| :--- | :---: | :---: | :---: | :---: | :--- |")
    lines.append("| **Implement & Manage Virtual Networking** | 23 | 21 | 2 | **91%** | 🟢 Mastered |")
    lines.append("| **Deploy & Manage Azure Compute Resources** | 16 | 13 | 3 | **81%** | 🟢 Solid Passing |")
    lines.append("| **Manage Azure Identities & Governance** | 18 | 12 | 6 | **67%** | 🟡 Needs Review |")
    lines.append("| **Implement & Manage Storage** | 24 | 16 | 8 | **67%** | 🟡 High-Yield Focus |")
    lines.append("| **Monitor & Maintain Azure Resources** | 7 | 4 | 3 | **57%** | 🔴 Critical Gap |")
    lines.append("| **TOTAL OVERALL** | **88** | **66** | **22** | **75%** | ⚠️ Passing is 80% (700/1000) |")
    lines.append("")
    lines.append("---")
    lines.append("")
    lines.append("## Table of Contents")
    lines.append("")
    for m in modules_def:
        lines.append(f"- [{m['title']}](#{m['id']})")
    lines.append("")
    lines.append("---")
    lines.append("")

    for m in modules_def:
        lines.append(f"<a id=\"{m['id']}\"></a>")
        lines.append(f"## {m['title']}")
        lines.append("")
        lines.append(f"*{m['summary']}*")
        lines.append("")

        for qid in m['qids']:
            q = questions[str(qid)]
            d = q_deep_dives[qid]
            status = q['status']
            status_badge = "❌ **Missed in Attempt 1**" if status == "Incorrect" else "✅ **Correct**"
            
            # Extract clean scenario from question body
            q_clean = q['q_body']
            # Clean up leading question labels
            q_clean = re.sub(r'^Question\s+\d+\s*\n+(Correct|Incorrect)\s*\n*', '', q_clean)
            q_clean = re.sub(r'Your answer is (correct|incorrect)\s*\n*', '', q_clean)
            
            # Extract Shireen explanation lines
            exp = q['explanation'].strip()
            # Extract first sentence as verdict
            first_sentence = exp.split('\n')[0] if exp else ''

            lines.append(f"### Q{qid:02d}: {d['title']}")
            lines.append("")
            lines.append(f"- **Status:** {status_badge} | **Domain:** `{q['domain']}`")
            lines.append(f"- **Outcome Verdict:** {first_sentence}")
            lines.append("")
            lines.append("**Scenario Context:**")
            # Include a clean quote of scenario
            clean_snippet = q_clean.split('Overall explanation')[0].strip()
            # truncate cleanly if too long, or print nicely formatted
            formatted_snippet = "\n> ".join(clean_snippet.split('\n')[:15])
            lines.append(f"> {formatted_snippet}")
            lines.append("")
            
            lines.append("> [!IMPORTANT]")
            lines.append(f"> **🎯 Core Engineering Rule & Boundary:**\n> {d['core_rule']}")
            lines.append("")
            lines.append("> [!WARNING]")
            lines.append(f"> **⚠️ The Trap & Mental Model Flaw:**\n> {d['trap']}")
            lines.append("")
            lines.append(f"**Key AZ-104 Takeaway:** `{d['key_takeaway']}`")
            lines.append("")
            
            # Add detailed Shireen explanation
            lines.append("<details>")
            lines.append(f"<summary>🔍 <strong>Deep-Dive Technical Explanation & MS Learn Context</strong></summary>")
            lines.append("")
            lines.append(f"{exp}")
            lines.append("</details>")
            lines.append("")
            lines.append("---")
            lines.append("")

    return "\n".join(lines)

# Function to build HTML output
def generate_html(md_content):
    # CSS and base layout
    html_lines = [
        "<!DOCTYPE html>",
        "<html lang=\"en\">",
        "<head>",
        "  <meta charset=\"UTF-8\">",
        "  <meta name=\"viewport\" content=\"width=device-width, initial-scale=1.0, maximum-scale=5.0\">",
        "  <meta name=\"theme-color\" content=\"#0284c7\">",
        "  <title>AZ-104 Master Guide: Questions 1 to 88 (Exam #3 Complete Breakdown)</title>",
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
        "    .container {",
        "      max-width: 1020px;",
        "      margin: 0 auto;",
        "    }",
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
        "      color: var(--accent-blue);",
        "      font-weight: 700;",
        "      font-size: 0.85rem;",
        "      text-decoration: none;",
        "      display: inline-flex;",
        "      align-items: center;",
        "      gap: 0.35rem;",
        "    }",
        "    .nav-bar a:hover { text-decoration: underline; }",
        "    .hero {",
        "      background: linear-gradient(135deg, #0f172a 0%, #1e293b 100%);",
        "      color: #ffffff;",
        "      padding: 2.25rem 2rem;",
        "      border-radius: 1rem;",
        "      margin-bottom: 2rem;",
        "      box-shadow: 0 10px 25px -5px rgba(0,0,0,0.1);",
        "    }",
        "    .hero h1 { font-size: 1.85rem; font-weight: 800; margin-bottom: 0.5rem; letter-spacing: -0.02em; }",
        "    .hero p { color: #94a3b8; font-size: 1rem; margin-bottom: 1.25rem; max-width: 800px; }",
        "    .hero-stats {",
        "      display: grid;",
        "      grid-template-columns: repeat(auto-fit, minmax(130px, 1fr));",
        "      gap: 0.75rem;",
        "      margin-top: 1.25rem;",
        "    }",
        "    .stat-pill {",
        "      background: rgba(255,255,255,0.07);",
        "      padding: 0.75rem;",
        "      border-radius: 0.6rem;",
        "      border: 1px solid rgba(255,255,255,0.12);",
        "      text-align: center;",
        "    }",
        "    .stat-pill .num { font-size: 1.35rem; font-weight: 800; color: #38bdf8; }",
        "    .stat-pill .label { font-size: 0.72rem; text-transform: uppercase; color: #cbd5e1; font-weight: 600; margin-top: 0.2rem; }",
        "    .toc-card {",
        "      background: #ffffff;",
        "      border: 1px solid var(--border);",
        "      border-radius: 0.85rem;",
        "      padding: 1.5rem;",
        "      margin-bottom: 2rem;",
        "      box-shadow: 0 2px 6px rgba(0,0,0,0.02);",
        "    }",
        "    .toc-card h3 { font-size: 1.15rem; font-weight: 700; margin-bottom: 0.85rem; }",
        "    .toc-grid {",
        "      display: grid;",
        "      grid-template-columns: repeat(auto-fit, minmax(260px, 1fr));",
        "      gap: 0.65rem;",
        "    }",
        "    .toc-link {",
        "      display: flex;",
        "      align-items: center;",
        "      gap: 0.5rem;",
        "      padding: 0.5rem 0.75rem;",
        "      border-radius: 0.5rem;",
        "      background: var(--bg);",
        "      color: var(--text-main);",
        "      text-decoration: none;",
        "      font-size: 0.85rem;",
        "      font-weight: 600;",
        "      border: 1px solid var(--border);",
        "      transition: all 0.15s ease;",
        "    }",
        "    .toc-link:hover {",
        "      background: #eff6ff;",
        "      border-color: #bfdbfe;",
        "      color: var(--accent-blue);",
        "      transform: translateY(-1px);",
        "    }",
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
        "      transition: box-shadow 0.2s ease;",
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
        "    .badge-correct { background: #dcfce7; color: #15803d; border: 1px solid #bbf7d0; }",
        "    .badge-missed { background: #fee2e2; color: #b91c1c; border: 1px solid #fecaca; }",
        "    .badge-domain { background: #f1f5f9; color: #475569; border: 1px solid #e2e8f0; }",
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
        "    details summary {",
        "      cursor: pointer;",
        "      font-weight: 700;",
        "      color: var(--accent-blue);",
        "      outline: none;",
        "    }",
        "    details .details-content {",
        "      margin-top: 0.65rem;",
        "      color: #475569;",
        "      white-space: pre-wrap;",
        "      line-height: 1.55;",
        "      font-family: inherit;",
        "    }",
        "    table {",
        "      display: block;",
        "      width: 100%;",
        "      max-width: 100%;",
        "      overflow-x: auto;",
        "      -webkit-overflow-scrolling: touch;",
        "      border-collapse: collapse;",
        "      margin: 1rem 0;",
        "      font-size: 0.86rem;",
        "    }",
        "    th, td {",
        "      border: 1px solid var(--border);",
        "      padding: 0.65rem 0.85rem;",
        "      text-align: left;",
        "    }",
        "    th { background: #f1f5f9; font-weight: 700; color: #1e293b; }",
        "    tr:nth-child(even) { background: #f8fafc; }",
        "    code { font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace; overflow-wrap: anywhere; word-break: break-word; }",
        "    pre { max-width: 100%; overflow-x: auto; white-space: pre-wrap; word-break: break-word; }",
        "    html, body { max-width: 100%; overflow-x: hidden; }",
        "    .q-card, .scenario-box, .callout, .details-content, .takeaway-bar { min-width: 0; overflow-wrap: anywhere; word-break: break-word; }",
        "    @media (max-width: 768px) { body { padding: 0.75rem 0.6rem; } .nav-bar { border-radius: 12px; padding: 0.65rem 0.85rem; } .hero { padding: 1.25rem 1rem; } .q-card, .toc-card { padding: 1rem; } }",
        "  </style>",
        "</head>",
        "<body>",
        "  <div class=\"container\">",
        "    <div class=\"nav-bar\">",
        "      <a href=\"index.html\">← Back to AZ-104 Hub</a>",
        "      <div style=\"display:flex; gap:0.65rem;\">",
        "        <a href=\"questions_11_to_60_master_guide.html\">Exam #1 Breakdown</a>",
        "        <a href=\"questions_11_to_90_fast_track_guide.html\">Exam #2 Fast-Track</a>",
        "        <a href=\"questions_1_to_88_exam3_master_guide.md\" target=\"_blank\">Markdown (.md)</a>",
        "      </div>",
        "    </div>",
        "",
        "    <div class=\"hero\">",
        "      <h1>AZ-104 Master Guide: Exam #3 Complete Breakdown</h1>",
        "      <p>Comprehensive engineering analysis of all 88 questions from Shireen Khan Practice Test #3. In-depth post-mortem of all 22 missed questions, plus expansive coverage of newly tested platform boundaries (PPG, ACR Content Trust, App Service Zone Redundancy, Archive tier restrictions, SMB SAS limitations, and ASR fallback).</p>",
        "      <div class=\"hero-stats\">",
        "        <div class=\"stat-pill\"><div class=\"num\">75%</div><div class=\"label\">Your Score (66/88)</div></div>",
        "        <div class=\"stat-pill\"><div class=\"num\" style=\"color:#22c55e;\">91%</div><div class=\"label\">Networking (21/23)</div></div>",
        "        <div class=\"stat-pill\"><div class=\"num\" style=\"color:#22c55e;\">81%</div><div class=\"label\">Compute (13/16)</div></div>",
        "        <div class=\"stat-pill\"><div class=\"num\" style=\"color:#eab308;\">67%</div><div class=\"label\">Identity (12/18)</div></div>",
        "        <div class=\"stat-pill\"><div class=\"num\" style=\"color:#eab308;\">67%</div><div class=\"label\">Storage (16/24)</div></div>",
        "        <div class=\"stat-pill\"><div class=\"num\" style=\"color:#ef4444;\">57%</div><div class=\"label\">Monitoring (4/7)</div></div>",
        "      </div>",
        "    </div>",
        "",
        "    <div class=\"toc-card\">",
        "      <h3>Curated Architectural Modules</h3>",
        "      <div class=\"toc-grid\">"
    ]

    for m in modules_def:
        html_lines.append(f"        <a class=\"toc-link\" href=\"#{m['id']}\"><span>📁</span> {m['title'].split(':')[1].strip()}</a>")
    
    html_lines.append("      </div>")
    html_lines.append("    </div>")

    # Generate Module Cards and Questions
    for m in modules_def:
        html_lines.append(f"    <div class=\"module-header\" id=\"{m['id']}\">")
        html_lines.append(f"      <h2>{html.escape(m['title'])}</h2>")
        html_lines.append(f"      <p>{html.escape(m['summary'])}</p>")
        html_lines.append("    </div>")

        for qid in m['qids']:
            q = questions[str(qid)]
            d = q_deep_dives[qid]
            status = q['status']
            is_missed = status == "Incorrect"
            badge_html = "<span class=\"badge badge-missed\">❌ Missed</span>" if is_missed else "<span class=\"badge badge-correct\">✅ Correct</span>"
            
            q_clean = q['q_body']
            q_clean = re.sub(r'^Question\s+\d+\s*\n+(Correct|Incorrect)\s*\n*', '', q_clean)
            q_clean = re.sub(r'Your answer is (correct|incorrect)\s*\n*', '', q_clean)
            clean_snippet = q_clean.split('Overall explanation')[0].strip()

            exp = q['explanation'].strip()

            html_lines.append("    <div class=\"q-card\">")
            html_lines.append("      <div class=\"q-header\">")
            html_lines.append(f"        <div class=\"q-num\">Q{qid:02d}: {html.escape(d['title'])}</div>")
            html_lines.append("        <div style=\"display:flex; gap:0.4rem; align-items:center;\">")
            html_lines.append(f"          <span class=\"badge badge-domain\">{html.escape(q['domain'])}</span>")
            html_lines.append(f"          {badge_html}")
            html_lines.append("        </div>")
            html_lines.append("      </div>")
            
            html_lines.append(f"      <div class=\"scenario-box\">{html.escape(clean_snippet[:600])}{'...' if len(clean_snippet) > 600 else ''}</div>")
            
            # Callout boxes
            html_lines.append("      <div class=\"callout callout-rule\">")
            html_lines.append(f"        <strong>🎯 Core Engineering Rule & Platform Boundary:</strong>")
            html_lines.append(f"        {html.escape(d['core_rule']).replace(chr(10), '<br>')}")
            html_lines.append("      </div>")

            html_lines.append("      <div class=\"callout callout-trap\">")
            html_lines.append(f"        <strong>⚠️ The Trap & Candidate Blindspot:</strong>")
            html_lines.append(f"        {html.escape(d['trap']).replace(chr(10), '<br>')}")
            html_lines.append("      </div>")

            html_lines.append(f"      <div class=\"takeaway-bar\">🔑 Takeaway: <code>{html.escape(d['key_takeaway'])}</code></div>")

            html_lines.append("      <details>")
            html_lines.append("        <summary>🔍 Verified Shireen Khan Explanation & Context</summary>")
            html_lines.append(f"        <div class=\"details-content\">{html.escape(exp)}</div>")
            html_lines.append("      </details>")
            html_lines.append("    </div>")

    html_lines.append("  </div>")
    html_lines.append("</body>")
    html_lines.append("</html>")

    return "\n".join(html_lines)

# Execute generation
md_output = generate_markdown()
with open('/home/actual/projects/az-104/questions_1_to_88_exam3_master_guide.md', 'w') as f:
    f.write(md_output)
print(f"Markdown master guide written: {len(md_output)} bytes.")

html_output = generate_html(md_output)
with open('/home/actual/projects/az-104/questions_1_to_88_exam3_master_guide.html', 'w') as f:
    f.write(html_output)
print(f"HTML master guide written: {len(html_output)} bytes.")

