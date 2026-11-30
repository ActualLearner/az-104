import json, re, html

with open('/home/actual/projects/az-104/parsed_exam4_questions.json', 'r') as f:
    questions = json.load(f)

# Define 6 comprehensive modules covering all 90 questions
modules_def = [
    {
        'id': 'mod1',
        'title': 'Module 1: Microsoft Entra ID Governance, RBAC & Entitlement Management',
        'qids': [1, 2, 3, 4, 15, 16, 17, 18, 20, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 59, 60, 70],
        'summary': 'Access packages and guest lifecycle (365-day assignment + 30-day deletion), SSPR 2-method requirement, group targeting boundaries, User Admin vs Auth Admin limits, custom RBAC vs custom Azure Policy, ARM deployment history blade, scope inheritance (Subscription Owner inherits VMs), Resource Lock and Tag target scopes (Subscription, RG, Resource), group-based licensing nested group limits, and RSV deletion prerequisites.'
    },
    {
        'id': 'mod2',
        'title': 'Module 2: Virtual Networking Architecture, Peering & Routing',
        'qids': [5, 6, 7, 8, 9, 10, 22, 23, 36, 37, 41, 42, 43, 44, 45, 46, 47, 54, 55, 58, 61, 62, 63, 64, 65, 66, 67, 75, 76, 77],
        'summary': 'Service Endpoints (Entra ID uses public IPs only), NSG rule evaluation (Internet deny does NOT block VNet-to-VNet), VNet peering Disconnected state remediation (delete and recreate), cross-tenant VNet gateways, GatewaySubnet CIDR exhaustion blocking S2S VPN, Azure Firewall regional + RG colocation rules, UDR on GatewaySubnet (route 10.0.0.0/16 to NVA), Azure reserved IPs (.0 to .3), and Bicep VNet idempotency.'
    },
    {
        'id': 'mod3',
        'title': 'Module 3: Azure Load Balancers — Basic vs Standard SKU',
        'qids': [11, 12, 13, 14, 21, 38, 39, 40, 78, 79],
        'summary': 'Standard Load Balancer backend pool Public IP compatibility (Standard SKU or none), Standard LB secure-by-default model (mandatory NSG configuration), Basic LB single Availability Set backend constraint, health probe evaluation (Probe1.htm), and inbound NAT rules for specific port forwarding.'
    },
    {
        'id': 'mod4',
        'title': 'Module 4: Azure Storage Security, Lifecycle & Early Deletion Charges',
        'qids': [19, 48, 49, 50, 51, 56, 57, 72, 73, 74],
        'summary': 'Container-level SAS for blob enumeration/listing, App Service Managed Identity + RBAC vs time-bounded SAS (30 days), Premium SSD ZRS with Read-only host caching (preventing data loss on host crash), and early deletion retention fees across Hot (0 days), Cool (30 days), and Archive (180 days).'
    },
    {
        'id': 'mod5',
        'title': 'Module 5: Compute, App Service & Infrastructure as Code (IaC)',
        'qids': [52, 53, 82, 83, 86, 87, 88, 89, 90],
        'summary': 'App Service Runtime Stacks (.NET 8 multi-platform vs ASP.NET 4.8 Windows only), App Service backup retention (0 days = indefinite, slot isolation, cross-slot restore), ARM template nested resource group deployment (New-AzDeployment), Docker CLI image tagging, Availability Set update domains for planned maintenance, and custom domain DNS binding.'
    },
    {
        'id': 'mod6',
        'title': 'Module 6: Monitoring, Alert Rules & Network Diagnostics',
        'qids': [68, 69, 71, 80, 81, 84, 85],
        'summary': 'Azure Monitor Alert Rules (4 distinct signals) vs Action Groups (3 recipient sets), Network Watcher Connection Troubleshoot (outbound testing) vs IP Flow Verify (NSG rule evaluation), and interactive querying of Internal Load Balancer traffic using NSG Flow Logs and Log Analytics.'
    }
]

# Verify all 90 questions mapped
all_qids = [qid for m in modules_def for qid in m['qids']]
assert len(all_qids) == 90, f"Expected 90, got {len(all_qids)}"
assert len(set(all_qids)) == 90, "Duplicates found"

# Question-specific deep-dive metadata
q_deep_dives = {
    # Module 1
    1: {
        'title': 'Entra Entitlement Management — Connected Organization Eligibility',
        'core_rule': 'Access packages configured with request policy "All configured connected organizations" allow access requests ONLY from partner directories explicitly registered as Connected Organizations. Because only `ironclad.com` is configured and `bluerock.com` is not, users from bluerock.com are ineligible for assignment.',
        'trap': 'Assuming any external domain can request an access package. Connected Organizations must be explicitly pre-configured.',
        'key_takeaway': 'Access packages scoped to connected organizations reject requests from unconfigured external tenants.'
    },
    2: {
        'title': 'Access Package Resource Expiration vs Directory Lifecycle',
        'core_rule': 'When an access package assignment expires after 365 days, Entitlement Management immediately strips access to resources (users are removed from `Group1` and sign-in is blocked). The external user lifecycle setting (removal after 30 days) governs guest account deletion from the directory, not group membership.',
        'trap': 'Confusing resource de-provisioning (immediate upon package expiry, Day 365) with directory deletion (Day 395).',
        'key_takeaway': 'Group membership expires immediately on Day 365; guest account deletion follows 30 days later.'
    },
    3: {
        'title': 'External User Lifecycle — 30-Day Tenant Deletion Timeline',
        'core_rule': 'When an external user loses their last access package assignment, the configured lifecycle policy blocks sign-in immediately and removes the guest account from the tenant after 30 days. Day 365 + 30 days = Day 395 for total directory removal.',
        'trap': 'Thinking the 30 days begins immediately upon user creation instead of after the last package assignment ends.',
        'key_takeaway': 'Guest account removal occurs 30 days after the last access package assignment terminates (365 + 30 = 395 days).'
    },
    4: {
        'title': 'Resource Group Deletion Blockers — Recovery Services Vault',
        'core_rule': 'A Resource Group containing a Recovery Services Vault with active backup jobs or protected items CANNOT be deleted. To delete `ResGrp1`, you must first **stop the backup of SQLDB01** and delete backup data from `RGV1`.',
        'trap': 'Deleting the VM or storage account first. Azure Resource Manager blocks vault deletion while items remain protected.',
        'key_takeaway': 'Stop backups and remove protected items before deleting a Resource Group containing a Recovery Services vault.'
    },
    15: {
        'title': 'Enforcing Custom NSG Security Rules via Azure Policy',
        'core_rule': 'Built-in Azure policies focus on general security baselines (e.g. audit open internet ports). Automatically blocking a specific, arbitrary TCP port (such as 8080) across all newly created NSGs requires a **Custom Azure Policy definition**, not a built-in policy.',
        'trap': 'Assuming Microsoft provides built-in policies for every conceivable port number. Custom requirements mandate Custom Policies.',
        'key_takeaway': 'Blocking specific custom ports across newly created NSGs requires a **Custom Azure Policy**.'
    },
    16: {
        'title': 'Custom Azure Policy for Specific Port Enforcement',
        'core_rule': 'Creating a custom Azure Policy definition and assigning it at the subscription scope successfully enforces that all newly provisioned Network Security Groups audit or deny TCP port 8080 between virtual networks.',
        'trap': 'None — this is the correct implementation of the requirement.',
        'key_takeaway': 'Custom policies assigned at the subscription scope enforce bespoke NSG rules across all child resource groups.'
    },
    17: {
        'title': 'Classic Network Provider Unregistration Irrelevance',
        'core_rule': 'Unregistering the `Microsoft.ClassicNetwork` resource provider has zero effect on modern Azure Resource Manager (ARM) network security groups. NSG rules operate entirely under `Microsoft.Network`.',
        'trap': 'Thinking unregistering legacy providers modifies ARM network filtering behavior.',
        'key_takeaway': '`Microsoft.ClassicNetwork` only pertains to ASM (classic) resources, not ARM NSGs.'
    },
    18: {
        'title': 'Resource Locks vs Behavioral Configuration Enforcement',
        'core_rule': 'Resource locks (ReadOnly and CanNotDelete) prevent accidental deletion or modification of resources. They do NOT inspect packet headers, configure ports, or enforce network security rules.',
        'trap': 'Confusing governance protection (locks) with configuration governance (policy).',
        'key_takeaway': 'Resource locks protect resource existence; Azure Policy governs internal resource configurations.'
    },
    20: {
        'title': 'Viewing ARM Deployment History and Templates',
        'core_rule': 'To review the ARM template used to deploy resources (such as VM1 and storage2), you must navigate to the **Resource Group blade (`RG1`)** and select **Deployments**. The deployment history, input parameters, and original template are tracked at the Resource Group scope.',
        'trap': 'Looking at the `VM1` blade. The VM blade offers "Export template" (which reverse-engineers current state), but historical deployment records live on the Resource Group.',
        'key_takeaway': 'View ARM deployment history and original templates in the **Resource Group blade** (`RG1`).'
    },
    24: {
        'title': 'Management Group Role Inheritance — Contributor Rights',
        'core_rule': 'Role assignments at a Management Group (`MG2`) inherit down through Subscriptions to Resource Groups and resources. User1 with Contributor at `MG2` has full contributor rights on `SubC` $\\to$ `RG3` $\\to$ `VM1`, including the right to resize VM1.',
        'trap': 'Believing Management Group roles do not inherit to compute operations.',
        'key_takeaway': 'Contributor at a Management Group inherits downward, allowing VM resizing in child subscriptions.'
    },
    25: {
        'title': 'Resource-Scoped Role Assignment Lateral Boundary',
        'core_rule': 'User2 is assigned `Storage Account Contributor` scoped strictly to `storage1`. While this role allows creating storage accounts when assigned at the Resource Group or Subscription level, granting it at the individual resource level restricts permissions strictly to that resource. User2 cannot create sibling storage accounts in `RG1`.',
        'trap': 'Thinking the permissions defined in the role definition allow creating new resources even when scoped to an existing child instance.',
        'key_takeaway': 'A role assigned at the individual resource scope cannot create new sibling resources in the parent Resource Group.'
    },
    26: {
        'title': 'Tenant Root Group User Access Administrator Scope',
        'core_rule': 'User3 is assigned `User Access Administrator` at the Tenant Root Group. Because the Tenant Root Group sits at the top of the management hierarchy, User3 can manage RBAC role assignments across all subscriptions, resource groups, and resources in the tenant—including assigning Owner on `RG3`.',
        'trap': 'Assuming User Access Administrator is confined to directory users. It governs Azure RBAC role assignments across the entire Azure resource hierarchy.',
        'key_takeaway': 'User Access Administrator at the Tenant Root Group can assign RBAC roles anywhere in the directory.'
    },
    27: {
        'title': 'SSPR Multi-Method Authentication Requirement',
        'core_rule': 'When SSPR requires **2 authentication methods**, answering security questions satisfies only ONE method. Answering 3 security questions correctly does NOT allow immediate password reset; the user must still provide a second distinct method (such as mobile phone verification).',
        'trap': 'Skimming past "Number of methods required to reset: 2" and seeing only "Number of security questions required: 3". Questions are 1 method category.',
        'key_takeaway': 'Security questions count as a single authentication method; multi-method SSPR requires a second distinct method.'
    },
    28: {
        'title': 'SSPR Group Targeting Boundary',
        'core_rule': 'When SSPR is enabled for "Selected users only" targeting `Group2`, users who belong only to `Group1` (like User1) cannot use SSPR, regardless of what authentication methods are configured.',
        'trap': 'Assuming configured authentication methods grant SSPR access globally.',
        'key_takeaway': 'Users outside the targeted SSPR group cannot reset their passwords.'
    },
    29: {
        'title': 'User Administrator Administrative Boundaries (SSPR Methods)',
        'core_rule': 'The **User Administrator** directory role allows creating users and resetting passwords for non-administrators, but CANNOT configure tenant-wide authentication methods or SSPR security questions. Only **Global Administrator** or **Authentication Administrator** (or Auth Policy Admin) can modify SSPR security questions.',
        'trap': 'Assuming User Administrator has full control over all password reset configurations.',
        'key_takeaway': 'Configuring tenant-wide SSPR security questions requires **Global Admin** or **Authentication Admin**; User Admin cannot.'
    },
    30: {
        'title': 'Assigning Directory Roles via User Properties',
        'core_rule': 'To assign an administrative directory role (like User Administrator) to a user in the Microsoft Entra portal, navigate to the user profile and modify settings in the **Directory role blade**.',
        'trap': 'Looking at Licenses (for product SKUs) or Groups (for group membership).',
        'key_takeaway': 'Assign administrative Entra roles in the **Directory role** blade of user properties.'
    },
    31: {
        'title': 'Resource Lock Eligible Scopes Hierarchy',
        'core_rule': 'Azure Resource Locks can be applied ONLY to: (1) **Subscriptions**, (2) **Resource Groups**, and (3) **Individual Resources**. Resource locks **CANNOT be applied to Management Groups or the Tenant Root Group**! Result: `Sub1, RG1, and VM1 only`.',
        'trap': 'Assuming Management Groups can be locked. ARM resource locks operate exclusively at Subscription level and below.',
        'key_takeaway': 'Resource Locks can only be applied to **Subscriptions, Resource Groups, and Resources** (never Management Groups).'
    },
    32: {
        'title': 'Azure Tags Eligible Scopes Hierarchy',
        'core_rule': 'Azure Tags can be applied to: (1) **Subscriptions**, (2) **Resource Groups**, and (3) **Individual Resources**. Tags **CANNOT be applied to Management Groups or the Tenant Root Group**! Result: `Sub1, RG1, and VM1 only`.',
        'trap': 'Assuming Management Groups support Azure tagging. Resource tagging is an ARM feature for Subscriptions, RGs, and resources.',
        'key_takeaway': 'Tags can only be applied to **Subscriptions, Resource Groups, and Resources** (never Management Groups).'
    },
    33: {
        'title': 'RBAC Scope Inheritance — Subscription Owner Inherits VM',
        'core_rule': 'User3 is explicitly assigned Owner at `VM1`. User1 is assigned Owner at the parent `Subscription`. Because RBAC roles inherit downward through the container hierarchy, User1 is ALSO an Owner of VM1. Result: **User1 and User3 are assigned the Owner role for VM1**.',
        'trap': 'Looking only at the exact line matching VM1 and forgetting that Subscription Owner inherits full ownership over all child resources.',
        'key_takeaway': 'Subscription Owners automatically inherit Owner permissions on all VMs within the subscription.'
    },
    34: {
        'title': 'Creating Resources in a Resource Group — Minimum Permissions',
        'core_rule': 'Creating a virtual machine in `RG1` requires Contributor or Owner permissions at the `RG1` scope or higher. User1 has Owner at Subscription level (inherits to RG1); User4 has Contributor specifically on `RG1`. Both can create VMs in RG1.',
        'trap': 'Excluding User4 because they are "only" a Contributor. Contributors have full resource creation and deletion rights.',
        'key_takeaway': 'Subscription Owners and Resource Group Contributors can create virtual machines in that Resource Group.'
    },
    35: {
        'title': 'Group-Based Licensing Non-Inheritance (No Nested Groups)',
        'core_rule': 'Microsoft Entra group-based licensing **DOES NOT SUPPORT NESTED GROUPS**! Assigning a license to `Group1` grants licenses ONLY to direct members of `Group1` (`User1`). Members of nested child groups (`Group2`, `Group3`) receive NO license. Result: `User1 and User4 only`.',
        'trap': 'Assuming licenses propagate down nested group hierarchies. Group licensing strictly requires direct group membership.',
        'key_takeaway': 'Group-based licensing applies exclusively to **direct group members**; nested groups do not inherit licenses.'
    },
    59: {
        'title': 'Resource Group Contributor Role for Logic Apps',
        'core_rule': 'Assigning the **Contributor** role to the Developers group at the `Dev` resource group scope allows members to create and manage all resources within the group, including Azure Logic Apps.',
        'trap': 'Thinking Contributor is too broad to satisfy the functional requirement. Contributor fully satisfies creation needs.',
        'key_takeaway': 'Contributor at the Resource Group scope permits creating and managing Azure Logic Apps.'
    },
    60: {
        'title': 'Logic App Contributor Least Privilege Role',
        'core_rule': 'The **Logic App Contributor** role provides permissions specifically tailored to managing Azure Logic Apps without granting permissions to other resource types. Assigning it at the `Dev` resource group satisfies the requirement under least privilege.',
        'trap': 'None — both Contributor and Logic App Contributor satisfy the technical ability to create logic apps.',
        'key_takeaway': 'Logic App Contributor at the Resource Group scope provides least-privilege creation rights for logic apps.'
    },
    70: {
        'title': 'Delegating Role Assignment Permissions via User Access Administrator',
        'core_rule': 'User1 has Reader and Security Admin, neither of which permits assigning roles to other users. To allow User1 to assign the Reader role on `VNet1` without granting subscription-wide administrative rights, assign User1 the **User Access Administrator role at the VNet1 scope**.',
        'trap': 'Assigning Contributor. Contributor manages resources, but CANNOT manage role assignments (`Microsoft.Authorization/*`).',
        'key_takeaway': 'Delegating the ability to assign RBAC roles requires the **User Access Administrator** role.'
    },

    # Module 2
    5: {
        'title': 'Service Endpoint Policies Scoped Access Restrictions',
        'core_rule': 'Subnet1 has a `Microsoft.Storage` service endpoint and an endpoint policy allowing access ONLY to `contoso101`. Any request from VM1 to `contoso102` is evaluated against the endpoint policy and blocked at the subnet boundary. VM1 cannot access contoso102.',
        'trap': 'Assuming service endpoint policies are permissive by default. Endpoint policies explicitly filter which storage accounts can be reached.',
        'key_takeaway': 'A service endpoint policy acts as an allowlist, blocking access to unlisted storage accounts from that subnet.'
    },
    6: {
        'title': 'Subnet Boundary of Service Endpoint Policies',
        'core_rule': 'Service endpoint policies apply ONLY to the subnets where they are associated. Subnet2 has no storage service endpoint or policy applied. VM2 in Subnet2 connects to `contoso101` via the default public endpoint over the internet/Azure backbone without restriction.',
        'trap': 'Believing a service endpoint policy applied to Subnet1 somehow restricts traffic originating from Subnet2.',
        'key_takeaway': 'Service endpoint policies are strictly scoped to their assigned subnets; neighboring subnets are unaffected.'
    },
    7: {
        'title': 'Microsoft Entra ID Service Endpoint Addressing Reality',
        'core_rule': 'Microsoft Entra ID is a multi-tenant global cloud service that **is accessible ONLY via public IP addresses**! Enabling the `Microsoft.AzureActiveDirectory` service endpoint allows Entra ID to identify the originating VNet/subnet, but **VM2 DOES NOT USE A PRIVATE IP ADDRESS to access Entra ID**.',
        'trap': 'Assuming that enabling any Service Endpoint provides a private IP address. Private IPs are provided by Azure Private Endpoints (Private Link), NOT service endpoints!',
        'key_takeaway': 'Service Endpoints do NOT assign private IPs to PaaS services; Microsoft Entra ID is always accessed via public IPs.'
    },
    8: {
        'title': 'NSG Outbound Storage Service Tag Rule',
        'core_rule': 'NSG1 contains an outbound allow rule targeting the `Storage` service tag on TCP 443. This enables VM1 in Subnet1 to communicate outbound to `storage1` securely.',
        'trap': 'None — the service tag covers all public storage IP ranges.',
        'key_takeaway': 'The `Storage` service tag permits outbound communication to Azure Storage accounts on port 443.'
    },
    9: {
        'title': 'NSG Rule Scope: Internet Deny vs Intra-VNet Traffic',
        'core_rule': 'The `HTTPS_VM1_Deny` rule (priority 110) blocks inbound TCP 443 traffic where **Source: Internet**. VM2 is located on Subnet2 inside `VNET1` (`10.4.0.16`). Because VM2 is within the virtual network, the default rule `AllowVnetInBound` (priority 65000) permits HTTPS traffic from VM2 to VM1! Result: **True**.',
        'trap': 'Skimming and seeing only "Deny HTTPS on VM1" without checking the Source! The rule blocks the Internet, NOT internal VNet traffic!',
        'key_takeaway': 'An NSG deny rule with `Source: Internet` does NOT block intra-VNet traffic between subnets.'
    },
    10: {
        'title': 'NSG Association Scope — Subnet vs Entire VNet',
        'core_rule': 'Network Security Groups are associated with specific subnets or network interfaces, never with an entire Virtual Network directly. NSG1 associated with Subnet1 applies only to virtual machines in Subnet1, not to all VMs across VNET1.',
        'trap': 'Assuming an NSG associated with one subnet automatically filters all traffic in the parent VNet.',
        'key_takeaway': 'NSG rules apply strictly to the subnets or NICs to which the NSG is associated.'
    },
    22: {
        'title': 'Azure Firewall VNet Placement — Region and Resource Group Colocation',
        'core_rule': 'An Azure Firewall (AF1) **MUST be deployed in the same region AND the same Resource Group as the Virtual Network** it attaches to! AF1 is in `RG1` in West US. Although `VNET4` is in West US, it belongs to `RG2`. Therefore, `VNET1` (West US, RG1) is the **ONLY** valid target virtual network!',
        'trap': 'Selecting `VNET1 and VNET4 only` based purely on region matching. Azure Firewall strictly mandates being in the SAME Resource Group as its parent VNet!',
        'key_takeaway': 'Azure Firewall must reside in the **same region AND same Resource Group** as its virtual network.'
    },
    23: {
        'title': 'Azure Bastion Supported Target Workload Types',
        'core_rule': 'Azure Bastion provides secure browser-based and native RDP/SSH connectivity **exclusively to Virtual Machines (VMs)**. It cannot be used to manage Azure Web Apps (App1) or Microsoft Entra Domain Services (apexcore.com).',
        'trap': 'Assuming Bastion can protect all resources in a VNet. Bastion is solely an RDP/SSH jumpbox for VMs and VM scale sets.',
        'key_takeaway': 'Azure Bastion exclusively secures **virtual machines** via RDP and SSH.'
    },
    36: {
        'title': 'VNet Peering Disconnected Status Connectivity',
        'core_rule': 'When a peering connection displays a status of **Disconnected**, the peering link is non-functional. Virtual machines in `vNET6` can communicate **only within vNET6 itself**.',
        'trap': 'Assuming gateway transit settings override a Disconnected peering status.',
        'key_takeaway': 'A Disconnected peering connection carries zero network traffic.'
    },
    37: {
        'title': 'Remediating Disconnected VNet Peering State',
        'core_rule': 'When an Azure VNet peering enters the **Disconnected** state (typically because the reciprocal peering on the remote VNet was deleted), it cannot be reconnected in-place. You must **delete the disconnected peering (`Peering1`)** and recreate the bidirectional peering relationship.',
        'trap': 'Attempting to modify address space or add service endpoints. A disconnected peering must be deleted and recreated.',
        'key_takeaway': 'To restore connectivity for a Disconnected peering, you must **delete the peering and recreate it**.'
    },
    41: {
        'title': 'NSG Port Range Rule Blocking DNS Traffic',
        'core_rule': 'VM1 hosts a web server (port 80) and DNS server (port 53). Inbound `Rule2` (priority 100) denies destination ports 50-60. Port 53 falls directly within 50-60, blocking DNS. Port 80 is outside the range and allowed. Result: Internet users **can connect to only the web server on VM1**.',
        'trap': 'Forgetting that DNS operates on port 53, which is blocked by the 50-60 range.',
        'key_takeaway': 'Denying port range 50-60 blocks DNS (port 53) while leaving web traffic (port 80) open.'
    },
    42: {
        'title': 'Deleting Conflicting NSG Deny Rule Restores Access',
        'core_rule': 'Deleting `Rule2` (ports 50-60 deny) removes the block on port 53. Because default inbound rules or higher-priority rules allow incoming traffic, Internet users can now connect to **both the web server and the DNS server on VM1**.',
        'trap': 'None — removing the explicit deny unblocks port 53.',
        'key_takeaway': 'Deleting the deny rule unblocks port 53, allowing both web and DNS access.'
    },
    43: {
        'title': 'Cross-Tenant Virtual Network Connectivity via VPN Gateways',
        'core_rule': 'Connecting VNet1 in Subscription1 (Tenant 1) to VNet2 in Subscription2 (Tenant 2) across different Microsoft Entra tenants requires provisioning **Virtual Network Gateways** in each VNet and establishing a VNet-to-VNet VPN connection.',
        'trap': 'Attempting to change IP addresses or move VMs between tenants. VNet-to-VNet VPN is the standard mechanism for cross-tenant networking.',
        'key_takeaway': 'Cross-tenant VNet connectivity is achieved by creating **Virtual Network Gateways** for VNet-to-VNet VPN.'
    },
    44: {
        'title': 'Bicep Resource Naming vs Location Parameters',
        'core_rule': 'In the Bicep template, `name: \'VNET1\'` explicitly sets the virtual network name. The `location: location` parameter defines only the Azure region where the resource is deployed, not its name. Statement: "The virtual network will be named using the resource group location" is **False**.',
        'trap': 'Confusing resource naming attributes with location parameters.',
        'key_takeaway': 'Resource name is dictated by the `name` property, independent of `location`.'
    },
    45: {
        'title': 'Bicep Subnet Address Prefix Validation',
        'core_rule': '`Subnet-1` (`10.0.0.0/24`) and `Subnet-2` (`10.0.1.0/24`) have distinct, non-overlapping CIDR blocks that fit neatly inside VNet1\'s `10.0.0.0/16` address space. Both subnets will be created successfully without error.',
        'trap': 'None — valid CIDR allocation within the parent network.',
        'key_takeaway': 'Non-overlapping subnets within the VNet address space deploy without error.'
    },
    46: {
        'title': 'ARM / Bicep Template Deployment Idempotency',
        'core_rule': 'Azure Resource Manager deployments are **idempotent**. Deploying `File01.bicep` multiple times with identical parameters does not cause an error; ARM detects existing resources and performs an update without modification.',
        'trap': 'Believing redeploying an existing template throws an "already exists" error.',
        'key_takeaway': 'ARM and Bicep deployments are idempotent; redeploying identical templates does not cause an error.'
    },
    47: {
        'title': 'Forced Tunneling Bypass via Service Endpoints',
        'core_rule': 'When forced tunneling is enabled on a VNet, default route `0.0.0.0/0` directs all traffic to an on-premises firewall. To ensure traffic from VM1 to `storage1` travels directly across the **Microsoft backbone network** rather than being hauled on-premises or over the public internet, enable **Service Endpoints** (`Microsoft.Storage`) on the subnet.',
        'trap': 'Selecting Azure Peering Service or Application Gateway. Service Endpoints provide direct, optimal routing to Azure services over the Microsoft backbone, overriding default forced tunneling routes.',
        'key_takeaway': 'Service Endpoints route Azure PaaS traffic over the **Microsoft backbone**, bypassing forced tunneling.'
    },
    54: {
        'title': 'Migrating Domain Controllers to Azure — Reserved IP Addresses',
        'core_rule': 'Azure **reserves the first four IP addresses and the last IP address** in every subnet. In `10.0.1.0/24`, reserved IPs are: `.0` (network), `.1` (default gateway), `.2` & `.3` (Azure DNS mapping), and `.255` (broadcast). The first usable IP is `.4`!\nTherefore, `10.0.1.3` is an invalid, reserved IP and cannot be assigned! The only feasible option is to **Obtain an IP address automatically** (and configure a static private IP allocation via Azure DHCP reservation on the NIC).',
        'trap': 'Selecting `10.0.1.3`. Candidates forget that Azure reserves `.0` through `.3` in all subnets!',
        'key_takeaway': 'Azure reserves `.0`, `.1`, `.2`, `.3`, and `.255`. `10.0.1.3` cannot be assigned; use automatic assignment.'
    },
    55: {
        'title': 'AD DS Domain Controller Name Resolution in Azure',
        'core_rule': 'To ensure member servers in `apexcore.com` can resolve Active Directory SRV and host records after DC1 is moved to Azure, configure `VNET1` to use a **custom DNS server** pointing to DC1\'s IP address.',
        'trap': 'Using Azure-provided default DNS (168.63.129.16), which cannot resolve internal Active Directory domain records.',
        'key_takeaway': 'Active Directory integration requires configuring the VNet with a **custom DNS server** pointing to the Domain Controller.'
    },
    58: {
        'title': 'Network Security Group Regional Colocation Constraint',
        'core_rule': 'A Network Security Group (NSG) **can only be associated with subnets or NICs located in the exact same Azure region**! NSG1 is in East US, so it can only be applied to subnets in `VNet3` (also in East US). It cannot be attached to VNet1 or VNet2 in West US.',
        'trap': 'Assuming NSGs can cross regional boundaries. NSGs are strictly regional resources.',
        'key_takeaway': 'An NSG can only be associated with subnets in the **same Azure region**.'
    },
    61: {
        'title': 'UDR Address Prefix for GatewaySubnet Ingress Routing',
        'core_rule': 'To force all incoming traffic from a VPN Gateway destined for VNet1 to route through NVA `VM1`, the route table applied to `GatewaySubnet` must specify the destination address prefix as the **entire VNet address space (`10.0.0.0/16`)** with next hop `Virtual appliance`.',
        'trap': 'Specifying `10.0.254.0/24` (the GatewaySubnet itself) or a single subnet. The route must cover the entire VNet destination range.',
        'key_takeaway': 'Route table on GatewaySubnet routing ingress traffic to an NVA must specify the **VNet CIDR (`10.0.0.0/16`)**.'
    },
    62: {
        'title': 'UDR Next Hop Type for Network Virtual Appliance',
        'core_rule': 'When routing traffic through a firewall or router VM (like VM1), the next hop type in the route table must be configured as **Virtual appliance** (along with the NVA\'s private IP address).',
        'trap': 'Selecting Virtual network or Virtual network gateway. Routing through a custom VM requires Next Hop: Virtual appliance.',
        'key_takeaway': 'Direct traffic to a router or firewall VM using Next Hop: **Virtual appliance**.'
    },
    63: {
        'title': 'UDR Subnet Association for Ingress VPN Inspection',
        'core_rule': 'To intercept and inspect traffic arriving from an on-premises VPN before it reaches workload subnets, the route table `RT1` must be associated with the **`GatewaySubnet`**.',
        'trap': 'Associating the route table with workload subnets (`Subnet0`, `Subnet2`). The route table must be on the entry subnet (`GatewaySubnet`) to intercept ingress traffic.',
        'key_takeaway': 'Intercept incoming VPN gateway traffic by associating the route table with **`GatewaySubnet`**.'
    },
    64: {
        'title': 'Dual-Level NSG Inbound Processing Order',
        'core_rule': 'Inbound traffic to a VM is evaluated by the **Subnet-level NSG first**, and then by the **NIC-level NSG second**. While Subnet-level NSG1 allows port 1433, NIC-level NSG2 explicitly blocks port 1433 from VM2 (`10.10.2.5`) to VM1 (`10.10.1.5`). Because both must permit traffic, the connection fails. Result: **False**.',
        'trap': 'Thinking that an allow rule at the subnet level overrides a block rule at the NIC level. BOTH levels must allow inbound traffic!',
        'key_takeaway': 'Inbound traffic must pass BOTH the Subnet NSG and NIC NSG; a deny at either layer blocks the flow.'
    },
    65: {
        'title': 'NSG Directionality — Inbound vs Outbound Flow',
        'core_rule': 'Traffic from VM1 to VM2 is outbound from VM1 and inbound to VM2. Subnet2 (where VM2 resides) has no NSG attached, and VM2\'s NIC has no NSG. The deny rule on VM1\'s NIC is an INBOUND rule that has zero effect on outbound connections initiated by VM1. Result: **True**.',
        'trap': 'Assuming an inbound deny rule on VM1 prevents VM1 from making outbound connections to VM2.',
        'key_takeaway': 'Inbound NSG rules on VM1 do not restrict outbound connections initiated from VM1.'
    },
    66: {
        'title': 'Granular IP Targeting in NSG Rules',
        'core_rule': 'The block rule in NSG2 applies strictly to destination `10.10.1.5` (VM1). It has no applicability to traffic between VM2 (`10.10.2.5`) and VM3 (`10.10.2.6`), both residing in unmanaged Subnet2. Result: **True**.',
        'trap': 'Assuming an NSG on VM1 affects other VMs in the network.',
        'key_takeaway': 'A NIC-level NSG rule affects only the specific network interface to which it is attached.'
    },
    67: {
        'title': 'Cross-VNet DNS Resolution via Custom DNS Server',
        'core_rule': 'When virtual networks are configured to use a custom DNS server hosted on a VM (`VM1` in VNET1), clients in VNET2 and VNET3 cannot query VM1 unless underlying IP routing exists. You must **configure VNet peering between VNET1, VNET2, and VNET3**.',
        'trap': 'Adding service endpoints or conditional forwarders. Without VNet peering, the IP packets carrying DNS queries cannot travel between VNets.',
        'key_takeaway': 'Cross-VNet DNS resolution to a custom DNS server requires **VNet peering** between the networks.'
    },
    75: {
        'title': 'Site-to-Site VPN Subnet Capacity Constraint (GatewaySubnet Exhaustion)',
        'core_rule': 'Deploying a VPN Gateway for Site-to-Site VPN strictly requires a dedicated subnet named **`GatewaySubnet`**. `VNET1` has address space `10.10.10.0/24`, and `Subnet11` consumes the entire `10.10.10.0/24` range. Because there is zero unallocated IP space left in VNET1 to create `GatewaySubnet`, a VPN Gateway cannot be created. Result: **False**.',
        'trap': 'Checking only that the address spaces of VNET1 and VNET2 do not overlap, while missing that VNET1 has exhausted all its IP space and cannot fit a GatewaySubnet!',
        'key_takeaway': 'A Site-to-Site VPN cannot be established if a VNet has no address space left for `GatewaySubnet`.'
    },
    76: {
        'title': 'Global Virtual Network Peering Non-Overlapping Subnets',
        'core_rule': '`VNET1` (`10.10.10.0/24`, West US) and `VNET2` (`172.16.0.0/16`, West Europe) have non-overlapping IP address spaces. Azure Global VNet Peering fully supports connecting virtual networks across different regions and subscriptions. Result: **True**.',
        'trap': 'Believing peering is restricted to the same Azure region.',
        'key_takeaway': 'Global VNet Peering seamlessly connects non-overlapping virtual networks across different regions.'
    },
    77: {
        'title': 'VNet Peering CIDR Overlap Verification (10.10.10.0/24 vs 10.10.128.0/17)',
        'core_rule': '`VNET1` has address space `10.10.10.0/24` (IPs `10.10.10.0` – `10.10.10.255`). `VNETA` has address space `10.10.128.0/17` (IPs `10.10.128.0` – `10.10.255.255`). These address spaces **DO NOT OVERLAP**! Therefore, VNET1 and VNETA can be peered without conflict. Result: **True**.',
        'trap': 'Seeing `10.10.` in both networks and assuming they overlap! Calculating CIDR boundaries proves there is zero overlap.',
        'key_takeaway': '`10.10.10.0/24` and `10.10.128.0/17` do not overlap; peering succeeds.'
    },

    # Module 3
    11: {
        'title': 'Standard Load Balancer Public IP SKU Incompatibility (Basic IP)',
        'core_rule': 'A Standard SKU Load Balancer requires all virtual machines in its backend pool to have **either a Standard SKU public IP or no public IP at all**. Associating a Basic SKU public IP address with VM1 violates this constraint and prevents adding the VM to the backend pool.',
        'trap': 'Assuming Basic SKU public IPs work with Standard Load Balancers. Standard LB strictly forbids Basic IPs in its backend.',
        'key_takeaway': 'Standard Load Balancers CANNOT have VMs with Basic SKU Public IPs in their backend pool.'
    },
    12: {
        'title': 'Standard Load Balancer Backend Pool Public IP Alignment',
        'core_rule': 'Assigning a **Standard SKU public IP** to both VM1 and VM2 satisfies the backend pool requirements of the Standard SKU Load Balancer (`LB1`). Both VMs can now be added to the backend pool.',
        'trap': 'Assuming VMs behind a load balancer cannot have public IPs. They can, provided their public IPs match the Standard SKU.',
        'key_takeaway': 'VMs in a Standard Load Balancer backend pool can have Standard SKU public IPs.'
    },
    13: {
        'title': 'Removing Incompatible Basic Public IP for Standard Load Balancer',
        'core_rule': 'VM2 had an incompatible Basic SKU public IP. Removing the public IP association from VM2 leaves it with no public IP, aligning it with Standard Load Balancer requirements so it can join VM1 in the backend pool.',
        'trap': 'None — removing the conflicting Basic IP resolves the incompatibility.',
        'key_takeaway': 'Removing a Basic public IP allows a VM to join a Standard Load Balancer backend pool.'
    },
    14: {
        'title': 'Stopped VM Public IP Incompatibility Persistence',
        'core_rule': 'Shutting down VM2 does not remove its attached Basic SKU public IP configuration. When adding backend pool members, ARM inspects the NIC configuration; an attached Basic public IP continues to block backend pool association even if the VM is stopped.',
        'trap': 'Thinking shutting down a VM deallocates or bypasses its incompatible network configuration.',
        'key_takeaway': 'Stopping a VM does not resolve Basic Public IP incompatibility with Standard Load Balancers.'
    },
    21: {
        'title': 'Inbound NAT Rules for Targeted Port Forwarding (RDP)',
        'core_rule': 'To direct specific external traffic (such as RDP on port 3389) exclusively to a specific virtual machine (`VM3`) behind a public load balancer, configure an **Inbound NAT rule** mapping the frontend port to VM3\'s target port.',
        'trap': 'Using a load balancing rule. Load balancing rules distribute traffic across all backend VMs; Inbound NAT rules forward traffic to a single target VM.',
        'key_takeaway': 'Route traffic exclusively to a specific backend VM using an **Inbound NAT rule**.'
    },
    38: {
        'title': 'Basic Load Balancer Backend Pool Single Availability Set Constraint',
        'core_rule': 'A **Basic SKU Load Balancer** strictly mandates that all virtual machines in its backend pool must belong to a **single Availability Set** (or a single VM scale set). They cannot be standalone VMs across different availability sets. Statement: "VM1 is in the same availability set as VM2" is **True**.',
        'trap': 'Assuming Basic LB has the multi-availability set flexibility of Standard LB. Basic LB is strictly locked to one Availability Set!',
        'key_takeaway': 'VMs in a Basic Load Balancer backend pool MUST reside in the **same Availability Set**.'
    },
    39: {
        'title': 'Health Probe File Existence and Traffic Distribution',
        'core_rule': 'When `Probe1` is an HTTP probe checking port 80 for `Probe1.htm`, the load balancer marks backend instances as healthy only when `Probe1.htm` returns HTTP 200. If `Probe1.htm` is present on both VM1 and VM2, LB1 will balance traffic between them.',
        'trap': 'None — passing health probes enable traffic distribution.',
        'key_takeaway': 'Successful health probes (HTTP 200) allow the load balancer to route traffic to backend instances.'
    },
    40: {
        'title': 'Deleting Load Balancing Rules Stops Port Distribution',
        'core_rule': 'If `Rule1` is deleted, the load balancer has no rule mapping frontend ports to backend ports. It will not balance traffic on any port. Statement: "LB1 will balance all requests for all ports" is **False** (only Standard LB with HA Ports can do that, and only with a configured rule).',
        'trap': 'Assuming deleting a rule causes the load balancer to default to forwarding all traffic.',
        'key_takeaway': 'Without a load balancing rule, a load balancer directs zero traffic to backend pools.'
    },
    78: {
        'title': 'Prerequisite for Adding VM to Standard Internet-Facing Load Balancer',
        'core_rule': 'VM1 has a dynamic Basic public IP address. Before creating a backend pool on a Standard Internet-facing Load Balancer (`slb1`), you must **remove the public IP address from VM1** (or upgrade it to a Standard SKU public IP).',
        'trap': 'Changing private IP to static. Standard Internet-facing load balancers do not require static private IPs on backend VMs.',
        'key_takeaway': 'Remove incompatible dynamic Basic public IPs before adding a VM to a Standard Load Balancer backend pool.'
    },
    79: {
        'title': 'Standard Load Balancer Default-Closed Security Model (Mandatory NSG)',
        'core_rule': 'Standard Load Balancers are **secure by default** (all inbound flows are closed). To allow internet traffic to reach backend virtual machines through `slb1`, you **MUST create and configure a Network Security Group (NSG)** with an allow inbound rule for the application port.',
        'trap': 'Assuming traffic flows through a Standard Load Balancer without an NSG (confusing it with Basic LB, which is open by default). Standard LB drops all traffic unless an NSG explicitly permits it!',
        'key_takeaway': 'Standard Load Balancers are closed by default; you MUST **create and configure an NSG** to allow traffic.'
    },

    # Module 4
    19: {
        'title': 'Cross-VM File Recovery with MARS Agent',
        'core_rule': 'To restore scheduled file-and-folder backups taken with the Microsoft Azure Recovery Services (MARS) agent on VM1 to a different virtual machine (`VM2`), you must first **install the MARS Agent on VM2** and register it with the Recovery Services vault.',
        'trap': 'Installing Windows Server Backup feature. Azure Recovery Services backups require the MARS agent to authenticate and retrieve vault data.',
        'key_takeaway': 'Restoring MARS backups to an alternate VM requires installing the **MARS Agent on the target VM**.'
    },
    48: {
        'title': 'SAS Token Signed Resource Scope: Container vs Object for Enumeration',
        'core_rule': 'To allow a Shared Access Signature (SAS) to **enumerate (list) and download** blobs stored in `cont1`, the SAS signed resource must be set to **Container**, with permissions **Read** (download) and **List** (enumerate). Setting the scope to Object allows downloading a specific known blob, but forbids listing container contents.',
        'trap': 'Selecting `Object`. An Object-level SAS cannot enumerate or list blobs within a container!',
        'key_takeaway': 'Enumerating blobs in a container requires a **Container-scoped** SAS with **Read and List** permissions.'
    },
    49: {
        'title': 'Managed Identity + Azure RBAC for Secret-Free Access',
        'core_rule': 'To grant `App1` permission to read blobs from `storage1` with the fewest possible secrets, configure **Azure RBAC** assigning the `Storage Blob Data Reader` role to App1\'s managed identity. Managed identities handle credential acquisition and rotation automatically without secrets.',
        'trap': 'Using SAS tokens or storage keys. Keys and tokens are secrets that must be managed; managed identities use zero secrets.',
        'key_takeaway': 'Use **Managed Identities with Azure RBAC** to eliminate secrets for application storage access.'
    },
    50: {
        'title': 'Time-Limited Blob Access via Shared Access Signatures',
        'core_rule': 'To grant `App2` read access to blobs in `storage1` strictly for the next 30 days, generate a **Shared Access Signature (SAS)** with a 30-day expiration window. Azure RBAC role assignments do not natively support automated time-based expiration.',
        'trap': 'Attempting to use Azure RBAC for short-term expiration. SAS tokens natively provide start and expiry timestamps.',
        'key_takeaway': 'Enforce exact time-bounded data access (e.g. 30 days) by generating a **Shared Access Signature (SAS)**.'
    },
    51: {
        'title': 'Data-Plane Blob Access vs Account Failover Settings',
        'core_rule': 'To allow User1 to write blob data, configure **Access Control (IAM)** (`Storage Blob Data Contributor`). To enable manual or automatic failover for an RA-GRS storage account to its secondary region, adjust the **Redundancy** settings blade.',
        'trap': 'Using Access Keys for writing data. Best practice uses IAM data-plane roles.',
        'key_takeaway': 'Write blob permissions use **Access Control (IAM)**; failover management uses **Redundancy**.'
    },
    56: {
        'title': 'High-Resiliency Disk Storage Selection (Datacenter Failure)',
        'core_rule': 'To survive an entire datacenter outage while delivering the lowest latency and highest performance, attach a **Premium SSD that uses Zone-Redundant Storage (ZRS)**. ZRS synchronously replicates data across three availability zones within the region.',
        'trap': 'Selecting Locally-Redundant Storage (LRS). LRS stores replicas in a single datacenter, failing if the datacenter goes down.',
        'key_takeaway': 'Datacenter outage resiliency with high performance requires **Premium SSD with ZRS**.'
    },
    57: {
        'title': 'Host Caching Configuration to Prevent Data Loss on Host Crash',
        'core_rule': 'Write caching (`Read/Write`) stores write data in volatile host RAM before flushing to persistent disk. If the physical hypervisor host crashes, unflushed write data in the cache is permanently lost! To prevent any data loss on host failure while optimizing read speed, recommend **Read-only** host caching (or None).',
        'trap': 'Recommending `Read/Write` caching. Read/Write caching introduces severe data loss risk during unexpected host hardware failures!',
        'key_takeaway': 'To prevent data loss on host crash, avoid Read/Write caching; use **Read-only** caching.'
    },
    72: {
        'title': 'Storage Access Tier Early Deletion Penalty: Hot Tier',
        'core_rule': 'The **Hot access tier has NO minimum retention period**. A blob uploaded to the Hot tier on January 1 and deleted on January 5 incurs zero early deletion penalties. Statement: "You are charged an early deletion penalty for File1" is **False**.',
        'trap': 'Assuming all storage tiers have early deletion penalties. Hot tier has a 0-day retention minimum.',
        'key_takeaway': 'The **Hot access tier** has NO minimum retention period and no early deletion charges.'
    },
    73: {
        'title': 'Storage Access Tier Early Deletion Penalty: Cool Tier (30 Days)',
        'core_rule': 'The **Cool access tier has a 30-day minimum retention period**. If a blob is deleted, overwritten, or moved to another tier before 30 days, Azure charges a prorated early deletion fee for the remaining days. `File2` was moved to Archive after 14 days; an early deletion penalty for the remaining 16 days (30 - 14) is charged! Result: **True**.',
        'trap': 'Assuming moving a blob to Archive is free of early deletion charges. Tier transitions before 30 days trigger early deletion fees!',
        'key_takeaway': 'Moving a blob out of the **Cool tier before 30 days** triggers a prorated early deletion charge.'
    },
    74: {
        'title': 'Storage Access Tier Early Deletion Penalty: Archive Tier (180 Days)',
        'core_rule': 'The **Archive access tier has a 180-day minimum retention period**. Rehydrating, deleting, or moving an archived blob before 180 days incurs a prorated early deletion penalty. `File3` was rehydrated after 94 days; an early deletion charge for 86 days (180 - 94) is charged. Result: **True**.',
        'trap': 'None — rehydrating after 94 days violates the 180-day retention requirement.',
        'key_takeaway': 'Rehydrating a blob from **Archive before 180 days** incurs an early deletion penalty.'
    },

    # Module 5
    52: {
        'title': 'App Service Runtime Stack Platform Compatibility (.NET 8)',
        'core_rule': 'WebApp1 uses `.NET 8 (LTS)` in West US. .NET 8 is cross-platform and supported on both Windows and Linux App Service plans. Both `ASP1` (Windows, West US) and `ASP3` (Linux, West US) can host WebApp1. Result: **ASP1 and ASP3 only**.',
        'trap': 'Thinking .NET is Windows-only. Modern .NET (.NET Core / .NET 8) runs natively on Linux App Service plans.',
        'key_takeaway': '.NET 8 (LTS) is supported on both **Windows and Linux** App Service plans.'
    },
    53: {
        'title': 'App Service Runtime Stack Platform Compatibility (ASP.NET 4.8)',
        'core_rule': 'WebApp2 uses legacy `ASP.NET 4.8` in West US. Legacy .NET Framework (4.x) relies on Windows-specific components (IIS, COM) and **CANNOT run on Linux**! Only `ASP1` (Windows, West US) meets the region and OS requirements.',
        'trap': 'Selecting Linux plans. ASP.NET 4.8 is strictly Windows-only in Azure App Service.',
        'key_takeaway': 'Legacy **ASP.NET 4.8** is supported EXCLUSIVELY on Windows App Service plans.'
    },
    82: {
        'title': 'Docker Image Tagging Workflow for Azure Container Registry (ACR)',
        'core_rule': 'After running `az acr login`, before pushing a local container image, you must tag the image with the registry\'s fully qualified login server: `docker tag <image> <registry>.azurecr.io/<repo>:<tag>`. Without this tag, `docker push` does not know which registry to target.',
        'trap': 'Attempting `docker push` directly without tagging, or creating a YAML file.',
        'key_takeaway': 'Tag local container images with the ACR login server URL before executing `docker push`.'
    },
    83: {
        'title': 'Availability Set Update Domains for Planned Maintenance',
        'core_rule': 'To ensure an application remains available when Azure performs **planned maintenance** (hardware updates, hypervisor patching), place VMs across **two update domains**. Azure guarantees that only one update domain is rebooted at a time during maintenance.',
        'trap': 'Selecting fault domains. Fault domains protect against unplanned physical hardware/power failures; Update domains protect against planned platform patching.',
        'key_takeaway': 'Protect against planned maintenance reboots by placing VMs across separate **Update Domains**.'
    },
    86: {
        'title': 'App Service Backup Retention 0 Days = Indefinite Retention',
        'core_rule': 'In Azure App Service backups, setting **Retention period: 0 days** DOES NOT mean zero backups are kept! In Azure App Service, a retention period of **0 days means backups are retained INDEFINITELY** (never automatically deleted). With daily backups starting January 6, on January 15 App1 will have multiple backups stored. Statement: "App1 will have only one backup" is **False**.',
        'trap': 'Interpreting "0 days retention" as "delete immediately after 0 days". In Azure App Service, 0 = unlimited/indefinite retention!',
        'key_takeaway': 'App Service backup retention of **0 days means backups are retained indefinitely**.'
    },
    87: {
        'title': 'App Service Backup Slot Isolation (Staging vs Production)',
        'core_rule': 'Azure App Service backups configured on the production slot **DO NOT back up deployment slots (test/staging slots)**! Backup configurations are per-slot. If no backup was explicitly configured on the `App2-test` slot, no backup exists for it. Statement: "You can access the backup of App2 test slot" is **False**.',
        'trap': 'Assuming that backing up an App Service backs up all its deployment slots. Slots are isolated; backups apply only to the configured slot.',
        'key_takeaway': 'App Service backups apply strictly to the specific slot where configured; deployment slots are NOT backed up automatically.'
    },
    88: {
        'title': 'Cross-Slot Restore Capabilities in App Service',
        'core_rule': 'Azure App Service allows restoring a backup taken from the production slot into **any other slot of the same app**, including the test slot. Because App2 has 30-day retention, the January 6 production backup can be restored to the test slot on January 15. Result: **True**.',
        'trap': 'Assuming backups can only be restored to the exact slot where they were captured.',
        'key_takeaway': 'App Service backups can be restored across deployment slots within the same application.'
    },
    89: {
        'title': 'PowerShell Cmdlet for Subscription-Level ARM Deployments',
        'core_rule': 'When an ARM template creates a new Resource Group (`Microsoft.Resources/resourceGroups`) and nests resources inside it, the deployment is scoped to the **Subscription level**. You must use **`New-AzDeployment`** (or `New-AzSubscriptionDeployment`). `New-AzResourceGroupDeployment` fails because it can only target pre-existing resource groups.',
        'trap': 'Using `New-AzResourceGroupDeployment`. You cannot use a resource group deployment cmdlet when the template itself creates the resource group!',
        'key_takeaway': 'Deploy templates that create Resource Groups using the subscription-level cmdlet **`New-AzDeployment`**.'
    },
    90: {
        'title': 'Custom Domain Mapping Validation via DNS Records',
        'core_rule': 'Before Azure App Service permits binding a custom domain (`www.apexcore.com`), you must prove domain ownership by creating a **DNS record** (CNAME or TXT verification record) in your public DNS provider pointing to `webapp1.azurewebsites.net`.',
        'trap': 'Uploading an SSL certificate or stopping the app. Domain ownership validation requires creating a DNS record first.',
        'key_takeaway': 'The first step to map a custom domain to App Service is creating a **DNS CNAME or TXT record**.'
    },

    # Module 6
    68: {
        'title': 'Network Watcher Connection Troubleshoot for Outbound Testing',
        'core_rule': 'To test and confirm end-to-end outbound network connectivity from an Azure VM to an external destination (validating routing, DNS, latency, and packet loss), use **Connection troubleshoot** in Azure Network Watcher.',
        'trap': 'Selecting IP flow verify. IP Flow Verify checks whether packet 5-tuples match an NSG rule, but does not perform end-to-end outbound connectivity tests.',
        'key_takeaway': 'Validate complete end-to-end outbound VM connectivity using **Connection troubleshoot**.'
    },
    69: {
        'title': 'Network Watcher IP Flow Verify for NSG Rule Diagnosis',
        'core_rule': 'To determine which specific security rule in an NSG is blocking or allowing network packets reaching an Azure VM, use **IP flow verify**.',
        'trap': 'Selecting Next hop or Packet capture. IP flow verify directly evaluates effective NSG rules against 5-tuple packet headers.',
        'key_takeaway': 'Identify the exact NSG rule blocking traffic using **IP flow verify**.'
    },
    71: {
        'title': 'Azure Monitor Network Insights Dependency on NSG Flow Logs',
        'core_rule': 'To configure an Azure Monitor Network Insights alert that detects suspicious network traffic anomalies across virtual machines, you must first **configure NSG flow logs** to capture IP flow data and stream it to Log Analytics.',
        'trap': 'Deploying Connection Monitor or Private Link. Network Insights traffic analysis relies on NSG Flow Logs.',
        'key_takeaway': 'Network Insights traffic analysis and suspicious traffic alerting require enabling **NSG flow logs**.'
    },
    80: {
        'title': 'Interactive Querying of Internal Load Balancer Traffic',
        'core_rule': 'To collect connection details (source IPs) connecting to an Internal Load Balancer and enable interactive KQL querying directly from the Azure portal, the data must be streamed to an **Azure Log Analytics workspace**.',
        'trap': 'Selecting an Azure Storage account. Storing logs in storage accounts does not support interactive portal KQL queries.',
        'key_takeaway': 'Interactive querying of network connection data via the portal requires a **Log Analytics workspace**.'
    },
    81: {
        'title': 'Enabling Diagnostic Logs for Internal Load Balancer Traffic',
        'core_rule': 'Internal Load Balancers do not log connection-level source IP addresses directly on the load balancer resource. To capture source IPs connecting to backend VMs through ILB1, you must enable diagnostic logging (NSG flow logs) on **`NSG1`** (the NSG associated with the subnet).',
        'trap': 'Enabling diagnostics on ILB1. Load balancer diagnostics capture metrics and health probe status, not connection source IPs.',
        'key_takeaway': 'Capture incoming connection source IP addresses by enabling NSG flow logs on the **Network Security Group** (`NSG1`).'
    },
    84: {
        'title': 'Azure Monitor Alert Rules Calculation',
        'core_rule': 'Alert rules are defined by unique combinations of signal type (Metric vs Activity Log) and condition criteria. Monitoring 4 distinct signals (Ingress, Egress, Delete storage account, Restore blob ranges) strictly requires **4 Alert rules**.',
        'trap': 'Confusing the number of alert rules with the number of action groups. Even if rules share action groups, each distinct monitoring signal requires its own alert rule.',
        'key_takeaway': 'Each distinct monitoring signal and condition requires its own **Alert rule** (4 signals = 4 rules).'
    },
    85: {
        'title': 'Azure Monitor Action Groups Calculation',
        'core_rule': 'An Action Group defines a specific set of notification recipients and actions. Examining recipient combinations:\n- Ingress: User1 & User3 $\\to$ Action Group 1\n- Egress: User1 only $\\to$ Action Group 2\n- Delete storage account: User1, User2, User3 $\\to$ Action Group 3\n- Restore blob ranges: User1 & User3 $\\to$ Reuse Action Group 1\nResult: Exactly **3 Action groups** are required.',
        'trap': 'Creating 4 action groups. Duplicate recipient lists (User1 & User3) reuse the existing Action Group.',
        'key_takeaway': 'Distinct recipient combinations determine the number of **Action groups** (3 unique sets = 3 action groups).'
    }
}

print(f"Deep dive definitions ready: {len(q_deep_dives)} questions mapped.")

# Function to build markdown output
def generate_markdown():
    lines = []
    lines.append("# AZ-104 Master Guide: Questions 1 to 90 Comprehensive Breakdown")
    lines.append("")
    lines.append("> **Exam Review Series:** Shireen Khan AZ-104 Practice Test #4 (Complete 90 Questions)")
    lines.append("> **Target:** Microsoft Certified: Azure Administrator Associate (AZ-104)")
    lines.append("> **Candidate Performance Analysis:** 71% Score (64/90 Correct, 26 Incorrect) completed in 1 hour 18 minutes. 78% Storage, 71% Identity, 71% Compute, 70% Networking, 70% Monitoring.")
    lines.append("> **Post-Mortem Focus:** Analysis of skimming traps vs technical edge cases, including Azure reserved IPs, Standard vs Basic Load Balancers, SSPR multi-method rules, NSG Internet-only deny boundaries, GatewaySubnet CIDR exhaustion, and App Service backup retention 0 days.")
    lines.append("")
    lines.append("## Executive Scorecard & Domain Breakdown")
    lines.append("")
    lines.append("| Domain | Exam Questions | Correct | Missed | Score % | Performance Status |")
    lines.append("| :--- | :---: | :---: | :---: | :---: | :--- |")
    lines.append("| **Implement & Manage Storage** | 9 | 7 | 2 | **78%** | 🟢 Solid Passing |")
    lines.append("| **Deploy & Manage Azure Compute Resources** | 7 | 5 | 2 | **71%** | 🟡 Near Passing |")
    lines.append("| **Manage Azure Identities & Governance** | 24 | 17 | 7 | **71%** | 🟡 Core Gaps |")
    lines.append("| **Implement & Manage Virtual Networking** | 40 | 28 | 12 | **70%** | 🟡 Skimming Casualties |")
    lines.append("| **Monitor & Maintain Azure Resources** | 10 | 7 | 3 | **70%** | 🟡 Near Passing |")
    lines.append("| **TOTAL OVERALL** | **90** | **64** | **26** | **71%** | ⚠️ Passing is 80% (700/1000) |")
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
            
            q_clean = q['q_body']
            q_clean = re.sub(r'^Question\s+\d+\s*\n+(Correct|Incorrect)\s*\n*', '', q_clean)
            q_clean = re.sub(r'Your answer is (correct|incorrect)\s*\n*', '', q_clean)
            
            exp = q['explanation'].strip()
            first_sentence = exp.split('\n')[0] if exp else ''

            lines.append(f"### Q{qid:02d}: {d['title']}")
            lines.append("")
            lines.append(f"- **Status:** {status_badge} | **Domain:** `{q['domain']}`")
            lines.append(f"- **Outcome Verdict:** {first_sentence}")
            lines.append("")
            lines.append("**Scenario Context:**")
            clean_snippet = q_clean.split('Overall explanation')[0].strip()
            formatted_snippet = "\n> ".join(clean_snippet.split('\n')[:15])
            lines.append(f"> {formatted_snippet}")
            lines.append("")
            
            lines.append("> [!IMPORTANT]")
            lines.append(f"> **🎯 Core Engineering Rule & Boundary:**\n> {d['core_rule']}")
            lines.append("")
            lines.append("> [!WARNING]")
            lines.append(f"> **⚠️ The Trap & Candidate Blindspot (Skimming Casualty):**\n> {d['trap']}")
            lines.append("")
            lines.append(f"**Key AZ-104 Takeaway:** `{d['key_takeaway']}`")
            lines.append("")
            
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
    html_lines = [
        "<!DOCTYPE html>",
        "<html lang=\"en\">",
        "<head>",
        "  <meta charset=\"UTF-8\">",
        "  <meta name=\"viewport\" content=\"width=device-width, initial-scale=1.0, maximum-scale=5.0\">",
        "  <meta name=\"theme-color\" content=\"#0284c7\">",
        "  <title>AZ-104 Master Guide: Questions 1 to 90 (Exam #4 Complete Breakdown)</title>",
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
        "        <a href=\"questions_1_to_88_exam3_master_guide.html\">Exam #3 Master Guide</a>",
        "        <a href=\"questions_11_to_90_fast_track_guide.html\">Exam #2 Fast-Track</a>",
        "        <a href=\"questions_1_to_90_exam4_master_guide.md\" target=\"_blank\">Markdown (.md)</a>",
        "      </div>",
        "    </div>",
        "",
        "    <div class=\"hero\">",
        "      <h1>AZ-104 Master Guide: Exam #4 Complete Breakdown</h1>",
        "      <p>Comprehensive post-mortem and engineering breakdown of all 90 questions from Shireen Khan Practice Test #4. Deep dive into the 26 missed questions, dissecting skimming casualties, negative qualifiers, and obscure platform trivia (Azure reserved IPs .0-.3, GatewaySubnet CIDR exhaustion, Standard LB default-closed model, and App Service backup 0-day retention).</p>",
        "      <div class=\"hero-stats\">",
        "        <div class=\"stat-pill\"><div class=\"num\">71%</div><div class=\"label\">Your Score (64/90)</div></div>",
        "        <div class=\"stat-pill\"><div class=\"num\" style=\"color:#22c55e;\">78%</div><div class=\"label\">Storage (7/9)</div></div>",
        "        <div class=\"stat-pill\"><div class=\"num\" style=\"color:#eab308;\">71%</div><div class=\"label\">Compute (5/7)</div></div>",
        "        <div class=\"stat-pill\"><div class=\"num\" style=\"color:#eab308;\">71%</div><div class=\"label\">Identity (17/24)</div></div>",
        "        <div class=\"stat-pill\"><div class=\"num\" style=\"color:#eab308;\">70%</div><div class=\"label\">Networking (28/40)</div></div>",
        "        <div class=\"stat-pill\"><div class=\"num\" style=\"color:#eab308;\">70%</div><div class=\"label\">Monitoring (7/10)</div></div>",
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
            html_lines.append(f"        <strong>⚠️ The Trap & Candidate Blindspot (Skimming Casualty):</strong>")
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

# Write output files
md_output = generate_markdown()
with open('/home/actual/projects/az-104/questions_1_to_90_exam4_master_guide.md', 'w') as f:
    f.write(md_output)
print(f"Exam 4 Markdown guide written: {len(md_output)} bytes.")

html_output = generate_html(md_output)
with open('/home/actual/projects/az-104/questions_1_to_90_exam4_master_guide.html', 'w') as f:
    f.write(html_output)
print(f"Exam 4 HTML guide written: {len(html_output)} bytes.")
