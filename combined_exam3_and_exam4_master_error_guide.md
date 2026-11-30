# AZ-104 Unified Master Error Guide: Shireen Exams #3 & #4

> **Unified Error Post-Mortem:** Complete synthesis of all **48 missed questions** from Shireen Khan Practice Tests #3 & #4.
> **Candidate Baseline:** Exam #3 (75% - 22 misses) + Exam #4 (71% - 26 misses, speedrun in 78 mins).
> **Core Mission:** Demystify newly tested concepts from first principles (Mail-Enabled Security Groups, Administrator SSPR Security Question policies, Azure reserved IPs, Storage Archive tier rules, Standard vs Basic Load Balancer boundaries, and App Service backup quirks).

## Executive Error Distribution Matrix

| Architectural Pillar | Exam #3 Misses | Exam #4 Misses | Total Error Count | Focus Severity |
| :--- | :---: | :---: | :---: | :--- |
| **Pillar 1: Entra ID Governance, RBAC & SSPR** | 6 | 7 | **13 Questions** | 🔴 High Yield |
| **Pillar 2: Virtual Networking, Peering & Routing** | 2 | 9 | **11 Questions** | 🔴 Skimming Casualties |
| **Pillar 3: Azure Load Balancers (Basic vs Standard)** | 0 | 3 | **3 Questions** | 🟡 Core Gotchas |
| **Pillar 4: Storage Architecture & Access Tiers** | 4 | 3 | **7 Questions** | 🔴 Protocol / Tier Gates |
| **Pillar 5: Compute, Containers & App Service** | 6 | 3 | **9 Questions** | 🟡 Feature Gates |
| **Pillar 6: Monitoring, Diagnostics & BCDR** | 4 | 1 | **5 Questions** | 🟢 Quick Wins |
| **TOTAL COMBINED** | **22** | **26** | **48 Questions** | 🎯 The Exact Path to 85%+ |

---

## 🧠 First-Principles Deep-Dives: The Concepts You Asked About

### 1. What Exactly is a 'Mail-Enabled Security Group'? (The 4 Entra Group Types)

Many candidates are confused by **Mail-Enabled Security Groups** because modern cloud architectures heavily favor pure Security Groups or Microsoft 365 Groups. Here is what it actually is from first principles:

In legacy on-premises Active Directory and Exchange, organizations had two separate needs:
1. **Distribution Groups:** Send an email to an entire team (e.g., `finance@contoso.com`).
2. **Security Groups:** Grant NTFS permissions to a folder or assign a Windows security token.

A **Mail-Enabled Security Group** is a hybrid object that possesses **BOTH** an email address (so it receives emails like a distribution list) AND a **Security Identifier (SID / Object ID)** (so it can be used for Access Control Lists and RBAC).

#### The 4 Entra ID Group Types Comparison Matrix

| Group Type | Has Email Address? | Has Security SID? | Can Assign Azure RBAC? | Supported for Group Licensing? | Supported for SSPR Targeting? | Supports Dynamic Rules? |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Security Group** | ❌ No | ✅ **Yes** | ✅ **Yes** | ✅ **Yes** | ✅ **Yes** | ✅ **Yes** (User & Device) |
| **Mail-Enabled Security Group** | ✅ **Yes** | ✅ **Yes** | ✅ **Yes** | ✅ **Yes** | ❌ **NO (Forbidden!)** | ❌ No (Direct only) |
| **Microsoft 365 Group** | ✅ **Yes** | ✅ **Yes** | ✅ **Yes** | ✅ **Yes** | ✅ **Yes** (if securityEnabled) | ✅ **Yes** (User only) |
| **Distribution Group** | ✅ **Yes** | ❌ No | ❌ No | ❌ No | ❌ No | ❌ No |

> [!IMPORTANT]
> **🎯 The Golden SSPR vs Licensing Contrast Rule:**
> - **Group-Based Licensing** supports **all three security-enabled groups**: Security, Mail-Enabled Security, and M365.
> - **Self-Service Password Reset (SSPR)** supports **ONLY pure Security Groups and M365 Groups**. Mail-Enabled Security Groups are **strictly excluded** because SSPR identity workflows do not support Exchange-synchronized recipient objects.

---

### 2. The Administrator SSPR Trap: Why Administrators Cannot Use Security Questions

You noted: *'I didn't know administrator roles can't use security questions, I've halfly given up on those.'*
Do NOT give up! This is actually one of the most logical, high-yield security rules Microsoft enforces:

#### The 'Administrator SSPR Policy' (Hardcoded Platform Rule)
Microsoft enforces a strict, **default administrator password reset policy** on any user holding an administrative directory role (e.g., Global Admin, Helpdesk Admin, User Admin, Billing Admin):
1. **Admins Require 2 Authentication Methods by Default:** Unlike normal users who can be configured for 1-method reset, administrators must ALWAYS provide 2 distinct verification methods.
2. **Security Questions are Strictly FORBIDDEN for Admins:** Microsoft considers security questions (mother's maiden name, favorite pet) **too weak and vulnerable to social engineering** to protect privileged accounts! Even if you enable security questions tenant-wide in the SSPR portal blade, **administrative users are blocked from using security questions to reset passwords**!
3. **Permitted Admin Methods:** Mobile App Notification, Mobile App Code (OATH / Authenticator), Phone Call, SMS, Email, or FIDO2.

#### Who Can Configure Tenant-Wide SSPR vs Who Can Reset Passwords?

| Administrative Directory Role | Can Configure Tenant SSPR Policies? | Can Reset Non-Admin Passwords? | Can Reset Admin Passwords? | Can Configure SSPR Security Questions? |
| :--- | :---: | :---: | :---: | :---: |
| **Global Administrator** | ✅ **YES** | ✅ **YES** | ✅ **YES** | ✅ **YES** |
| **Authentication Policy Administrator** | ✅ **YES** | ❌ No | ❌ No | ✅ **YES** |
| **Privileged Authentication Admin** | ❌ No | ✅ **YES** | ✅ **YES** (even Global Admins) | ❌ No |
| **Authentication Administrator** | ❌ No | ✅ **YES** (Non-admins only) | ❌ No | ❌ No |
| **User Administrator** | ❌ No | ✅ **YES** (Non-admins only) | ❌ No | ❌ No |
| **Security Administrator** | ❌ No | ❌ No | ❌ No | ❌ No |

> [!WARNING]
> **⚠️ The Exam Gotcha:** **User Administrator** can create user accounts and reset passwords for standard users, but User Admin **CANNOT** touch authentication methods, configure SSPR, or add security questions. Only **Global Admin** and **Authentication Policy Admin** can configure tenant-wide SSPR properties!

---

### 3. Storage Access Tiers & Early Deletion Penalty Math

Azure Blob Storage charges an early deletion fee if a blob is deleted, overwritten, or moved to another tier before its mandatory minimum retention threshold:

| Access Tier | Minimum Retention Period | Early Deletion Fee Behavior | Supported Redundancy Types |
| :--- | :---: | :--- | :--- |
| **Hot Tier** | **0 Days** | **None.** Delete anytime without penalty. | LRS, ZRS, GRS, RA-GRS, GZRS |
| **Cool Tier** | **30 Days** | Prorated fee if deleted or moved before 30 days. | LRS, ZRS, GRS, RA-GRS, GZRS |
| **Cold Tier** | **90 Days** | Prorated fee if deleted or moved before 90 days. | LRS, ZRS, GRS, RA-GRS, GZRS |
| **Archive Tier** | **180 Days** | Prorated fee if rehydrated, deleted, or moved before 180 days. | **LRS, GRS, RA-GRS ONLY** *(NO ZRS, NO GZRS!)* |

---

### 4. Networking Platform Boundaries (The Skimmer Traps)

1. **Azure Reserves the First 4 IPs in Every Subnet:** In `10.0.1.0/24`: `.0` (network), `.1` (gateway), `.2` & `.3` (Azure DNS), and `.255` (broadcast). **`10.0.1.3` CANNOT be assigned! First usable is `.4`.**
2. **Standard Load Balancer is Closed by Default:** Basic LB is open by default. Standard LB drops all traffic unless an **NSG explicitly allows it**!
3. **Basic Load Balancer Backend Constraint:** All backend VMs must be in a **single Availability Set** (or single VMSS).
4. **Azure Firewall Colocation:** Must reside in the **same region AND same Resource Group** as the VNet.
5. **VNet Peering Disconnected:** A disconnected peering cannot be repaired in place; you must **delete and recreate it**.
6. **GatewaySubnet Capacity:** S2S VPN requires dedicated `GatewaySubnet`. If workload subnets consume the full VNet CIDR, S2S VPN cannot be created.

---

## 📑 Complete 48 Missed Questions Deep-Dive

### Pillar 1: Microsoft Entra ID Governance, RBAC & Administrative SSPR

*Deep-dive into Mail-Enabled Security Groups, Entra Administrative Roles, SSPR Multi-Method & Security Question restrictions, Scope Inheritance, Custom RBAC syntax, and ARM Governance.*

#### [Exam #3 - Q16] Tenant SSPR Configuration Administrative Roles

- **Domain:** `Manage Azure identities and governance` | **Pillar Category:** `Admin Roles`

**Scenario Context:**
> You have a Microsoft Entra tenant that contains the users listed in the following table, each assigned specific administrative roles.
> 
> 
> The tenant also contains the groups as shown in the below table, with different group types and membership configurations.
> 
> 
> Self-service password reset (SSPR) must be configured for the tenant.
> 
> Which of the listed users are permitted to configure SSPR?
> 
> AdminA only
> 

> [!IMPORTANT]
> **🎯 Core Platform Rule & Architectural Boundary:**
> Configuring tenant-wide Self-Service Password Reset (SSPR) requires at least **Global Administrator** or **Authentication Policy Administrator**. Other roles (Authentication Administrator, Privileged Authentication Administrator, Security Administrator) can reset passwords for certain users, but CANNOT configure tenant-wide SSPR properties.

> [!WARNING]
> **⚠️ The Candidate Trap / Skimming Casualties:**
> Assuming Authentication Administrator can configure SSPR. Auth Admin can reset non-admin passwords, but lacks rights to toggle or configure tenant SSPR policies.

**Key AZ-104 Takeaway:** `Tenant SSPR Configuration = Global Admin OR Authentication Policy Admin ONLY.`

<details>
<summary>🔍 Technical Explanation & Microsoft Learn Context</summary>

AdminA and AdminB only is correct because in order to configure Self-Service Password Reset (SSPR) in Microsoft Entra, a user must have at least the Authentication Policy Administrator role. In this case, AdminA is the user with the Global Administrator role and AdminA has Authentication Policy Admin role which grant them the necessary permissions to configure SSPR.

AdminA only is the incorrect answer because AdminB (Authentication Policy Administrator) also has the required permissions to configure SSPR.

AdminB only is incorrect  because AdminA (Global Administrator) also has permissions to configure SSPR, and AdminB cannot be the only one who can configure it.

AdminC only is incorrect because neither Authentication Administrator nor Security Administrator roles provide permissions to configure SSPR.

AdminB and AdminC only is incorrect because AdminC does not have the required role to configure SSPR. Only AdminA and AdminB have the necessary roles.

AdminA, AdminB, and AdminC is incorrect because AdminC does not hold a role that permits configuring SSPR. Only AdminA and AdminB meet the role requirements.

Reference(s):

https://learn.microsoft.com/en-us/azure/active-directory/authentication/tutorial-enable-sspr

https://learn.microsoft.com/en-us/entra/identity/role-based-access-control/permissions-reference#authentication-policy-administrator

Domain
Manage Azure identities and governance
</details>

---

#### [Exam #3 - Q17] SSPR Target Group Support Boundaries (Mail-Enabled Security Exclusion)

- **Domain:** `Manage Azure identities and governance` | **Pillar Category:** `Group Types`

**Scenario Context:**
> You have a Microsoft Entra tenant that contains the users listed in the following table, each assigned specific administrative roles.
> 
> 
> 
> The tenant also contains the groups as shown in the below table, with different group types and membership configurations.
> 
> 
> 
> Self-service password reset (SSPR) must be configured for the tenant.
> 
> For which group can SSPR be enabled?
> 

> [!IMPORTANT]
> **🎯 Core Platform Rule & Architectural Boundary:**
> When scoping Self-Service Password Reset (SSPR) to a subset of users, it can be assigned to **Security groups** and **Microsoft 365 groups** (where `securityEnabled=true`). **Mail-enabled security groups are strictly NOT supported for SSPR!**

> [!WARNING]
> **⚠️ The Candidate Trap / Skimming Casualties:**
> Group-based licensing supports mail-enabled security groups, but SSPR explicitly excludes them! Do not confuse the two matrices.

**Key AZ-104 Takeaway:** `SSPR Group Scoping: Security Groups & M365 Groups YES. Mail-Enabled Security Groups NO.`

<details>
<summary>🔍 Technical Explanation & Microsoft Learn Context</summary>

SecGroup or M365Group only is the correct answer because Self-Service Password Reset (SSPR) can be enabled for security groups and Microsoft 365 groups. SecGroup is a Security group, and M365Group is a Microsoft 365 group, both of which are supported for SSPR.


MailSecGrou is a Mail-enabled security group, which does not support SSPR.



Reference(s):

https://learn.microsoft.com/en-us/entra/identity/authentication/concept-sspr-howitworks

https://learn.microsoft.com/en-us/entra/identity/authentication/tutorial-enable-sspr#enable-self-service-password-reset

Domain
Manage Azure identities and governance
</details>

---

#### [Exam #3 - Q48] Azure Policy Effect append on Resource Group Tags

- **Domain:** `Manage Azure identities and governance` | **Pillar Category:** `Policy & Tags`

**Scenario Context:**
> You have an Azure subscription named Subscription1 that contains a resource group with the following characteristics:
> 
> Name: RG1
> 
> Region: West US
> 
> Tags: "tag1": "value1"
> 
> You assign an Azure Policy named Policy1 at the Subscription1 scope with these settings:
> 
> Exclusions: None
> 

> [!IMPORTANT]
> **🎯 Core Platform Rule & Architectural Boundary:**
> A policy definition with effect `append` configured with `"Append a tag and its value to resources"` applies strictly to **resource objects** (`Microsoft.Resources/tags` on individual resources). It does NOT apply to the Resource Group container (`Microsoft.Resources/subscriptions/resourceGroups`). Therefore, existing RG1 with `tag1:value1` retains `"tag1":"value1"` ONLY.

> [!WARNING]
> **⚠️ The Candidate Trap / Skimming Casualties:**
> Candidates assume assigning a policy at the subscription level automatically modifies the tags of existing resource groups. It does not! Resource policies target resource instances, not RG metadata.

**Key AZ-104 Takeaway:** `Resource-scoped append tag policies do NOT add tags to Resource Groups.`

<details>
<summary>🔍 Technical Explanation & Microsoft Learn Context</summary>

"tag1" : "value1" only is the correct answer here. The policy definition "Append a tag and its value to resources" is configured to apply to resources within Subscription1, not to the resource group RG1 itself. This policy assignment means that any new resources created under Subscription1 will have the specified tag2 : value2 appended if they do not already have this tag. However, it does not apply the tag to the resource group where the resources are created. Therefore, RG1 retains only the original tag, "tag1" : "value1". It should also be noted here that “Subscription” and “Policy1” are created at the initial stage itself and therefore the created policy would apply to the resource group – namely “RG1” within this subscription.





"tag2" : "value2" only is incorrect because Policy1 does not add tag2 : value2 to the resource group itself, only to resources created within the scope of Subscription1.



"tag1" : "value1" and "tag2" : "value2" is incorrect because, as explained, Policy1 does not alter tags on the resource group RG1 directly. It only affects newly created resources within Subscription1.



Reference(s):

https://docs.microsoft.com/en-us/azure/azure-resource-manager/management/tag-policies

https://docs.microsoft.com/en-us/azure/governance/policy/concepts/effects#append

Domain
Manage Azure identities and governance
</details>

---

#### [Exam #3 - Q53] Custom RBAC Static Private IP Assignment on NIC

- **Domain:** `Manage Azure identities and governance` | **Pillar Category:** `Custom RBAC`

**Scenario Context:**
> You have a custom Azure role-based access control (RBAC) role named Role1, defined as shown below.
> 
> {
>   "id": "c47291ab-3f5e-4a11-b9d2-7e6c2f9a8b10",
>   "properties": {
>     "roleName": "Role1",
>     "description": "",
>     "assignableScopes": [
>       "/subscriptions/1a2b3c4d-55e6-47f8-9abc-0d1e2f3a4b5c"
>     ],
>     "permissions": [
>       {

> [!IMPORTANT]
> **🎯 Core Platform Rule & Architectural Boundary:**
> Configuring a static private IP address on an existing Azure virtual machine modifies the Network Interface IP configuration (`Microsoft.Network/networkInterfaces/ipConfigurations/write`). Because the custom role contains `Microsoft.Network/networkInterfaces/*`, the user has full rights to change the private IP allocation method from Dynamic to Static.

> [!WARNING]
> **⚠️ The Candidate Trap / Skimming Casualties:**
> Candidates think assigning a static IP requires Virtual Network permissions (`Microsoft.Network/virtualNetworks/*`). When the NIC already belongs to the subnet, modifying its private IP setting is strictly an operation on the network interface!

**Key AZ-104 Takeaway:** `Static Private IP allocation on an existing NIC is governed by `Microsoft.Network/networkInterfaces/*`.`

<details>
<summary>🔍 Technical Explanation & Microsoft Learn Context</summary>

True is the correct answer here. The custom role "Role1" includes Microsoft.Network/networkInterfaces/* in the allowed actions, which grants users permissions to manage network interfaces, including the ability to set IP configurations on them. This permission allows users assigned "Role1" to configure settings such as static IP addresses on the network interface associated with a virtual machine.



Reference(s):

https://learn.microsoft.com/en-us/azure/role-based-access-control/built-in-roles

Domain
Manage Azure identities and governance
</details>

---

#### [Exam #3 - Q57] Azure Policy Exclusions Scope Hierarchy

- **Domain:** `Manage Azure identities and governance` | **Pillar Category:** `Policy Scopes`

**Scenario Context:**
> You have an Azure subscription that follows the resource hierarchy shown in the diagram, which includes a Tenant Root Group, ManagementGroup1, Subscription1, a resource group named RG1, and a virtual machine named VM1.
> 
> 
> 
> You create an Azure Policy definition named Policy1.
> 
> Which Azure resources can you specify as exclusions from Policy1?
> 
> VM1 only
> 
> RG1 and VM1 only
> 

> [!IMPORTANT]
> **🎯 Core Platform Rule & Architectural Boundary:**
> When a policy is assigned at a scope (e.g., `ManagementGroup1`), policy **exclusions can only be specified for that scope or child/descendant scopes** beneath it (e.g., child Management Groups, Subscription1, RG1, VM1). Ancestor scopes (such as the Tenant Root Group) CANNOT be excluded because they sit above the assignment boundary.

> [!WARNING]
> **⚠️ The Candidate Trap / Skimming Casualties:**
> Candidates include Tenant Root Group in exclusions. You cannot exclude a parent scope from a policy assigned to a child scope!

**Key AZ-104 Takeaway:** `Exclusions MUST be at or below the assignment scope. Tenant Root Group cannot be excluded from a child Management Group policy.`

<details>
<summary>🔍 Technical Explanation & Microsoft Learn Context</summary>

ManagementGroup1, Subscription1, RG1, and VM1 only is correct because when assigning a policy, you can exclude resources at any level in the hierarchy, including management groups, subscriptions, resource groups, and individual resources. Exclusions are designed to provide flexibility in policy enforcement by allowing specific resources or groups to be excluded from a policy's scope.

Tenant Root Group cannot be excluded from policy assignments. Exclusions are applicable to management groups, subscriptions, resource groups, and individual resources only.



Reference(s):

https://learn.microsoft.com/en-us/azure/governance/policy/concepts/assignment-structure

https://learn.microsoft.com/en-us/azure/governance/policy/overview

Domain
Manage Azure identities and governance
</details>

---

#### [Exam #3 - Q71] Custom RBAC Role assignableScopes Syntax

- **Domain:** `Monitor and maintain Azure resources` | **Pillar Category:** `Custom RBAC`

**Scenario Context:**
> You have an Azure subscription named Sub1 with the subscription ID 8f3a1c92-5d47-4b6e-a2f9-71c3d8e5ab40.
> 
> You want to create a custom Azure RBAC role named CustomRole1 that meets the following conditions:
> 
> The role can be assigned only at the resource group scope within Sub1.
> 
> The role must not allow users to manage access permissions (RBAC) on the resource groups.
> 
> The role must allow users to view, create, update, and delete resources inside the resource groups.
> 
> You are defining the role by using a JSON definition that includes the assignableScopes and permissions sections.
> 

> [!IMPORTANT]
> **🎯 Core Platform Rule & Architectural Boundary:**
> In an Azure custom role definition JSON, `assignableScopes` specifies the boundaries where the role can be assigned. To allow the role to be assigned to any resource group within a subscription, the scope must be declared at the subscription level: `"/subscriptions/8f3a1c92-5d47-4b6e-a2f9-71c3d8e5ab40"`.

> [!WARNING]
> **⚠️ The Candidate Trap / Skimming Casualties:**
> Candidates guess `"/subscriptions/<id>/resourceGroups"` (or with wildcards). In Azure ARM REST API, `"/subscriptions/<id>/resourceGroups"` is an invalid, non-existent scope URI and throws a schema parsing error!

**Key AZ-104 Takeaway:** `To allow assignment across resource groups in Sub1, `assignableScopes` MUST be `"/subscriptions/<Sub-ID>"`. There is no `/resourceGroups` wildcard syntax.`

<details>
<summary>🔍 Technical Explanation & Microsoft Learn Context</summary>

"/subscriptions/8f3a1c92-5d47-4b6e-a2f9-71c3d8e5ab40" is the correct answer here. The assignableScopes property defines where a custom role can be assigned, and it accepts scopes such as management groups, subscriptions, or specific resource groups. Since Subscription1 has a subscription ID of 8f3a1c92-5d47-4b6e-a2f9-71c3d8e5ab40, and the requirement is to allow assignment of the role only to resource groups within this subscription, the correct assignable scope is the subscription level. This ensures the custom role is available for assignment at the resource group level within that subscription without being overly permissive.











"/" is incorrect because the root scope is not supported in custom role definitions. AssignableScopes cannot be set to "/", and attempting to do so will result in a validation error.



"/subscriptions/8f3a1c92-5d47-4b6e-a2f9-71c3d8e5ab40/resourceGroups" is incorrect because this is not a valid scope. The string "resourceGroups" is a collection placeholder, and not a valid scope by itself. Using it will result in a validation error such as:
"Validation error: Invalid scope: /subscriptions/<SubscriptionID>/resourceGroups".
Additionally, the question does not reference any specific resource group. It refers broadly to “resource groups” within the subscription, and therefore the assignable scope must be set at the subscription level.







Reference(s.):

https://docs.microsoft.com/en-us/azure/role-based-access-control/custom-roles

https://docs.microsoft.com/en-us/azure/role-based-access-control/role-definitions#assignablescopes

Domain
Monitor and maintain Azure resources
</details>

---

#### [Exam #4 - Q15] Enforcing Custom NSG Security Rules via Azure Policy

- **Domain:** `Manage Azure identities and governance` | **Pillar Category:** `Policy`

**Scenario Context:**
> Note: This question is part of a series that uses the same overall scenario. Each question in the series proposes a different solution that may or may not satisfy the stated requirement.
> 
> You have an Azure subscription that contains 10 virtual networks, each deployed in its own resource group.
> 
> Another administrator intends to create multiple network security groups (NSGs) within the subscription.
> 
> You must ensure that every newly created NSG automatically blocks TCP traffic on port 8080 between the virtual networks.
> 
> Proposed solution: Assign a built-in Azure Policy definition at the subscription scope.
> 
> Does this solution satisfy the requirement?
> 

> [!IMPORTANT]
> **🎯 Core Platform Rule & Architectural Boundary:**
> Built-in Azure policies focus on general security baselines (e.g. audit open internet ports). Automatically blocking a specific, arbitrary TCP port (such as 8080) across all newly created NSGs requires a **Custom Azure Policy definition**, not a built-in policy.

> [!WARNING]
> **⚠️ The Candidate Trap / Skimming Casualties:**
> Assuming Microsoft provides built-in policies for every conceivable port number. Custom requirements mandate Custom Policies.

**Key AZ-104 Takeaway:** `Blocking specific custom ports across newly created NSGs requires a **Custom Azure Policy**.`

<details>
<summary>🔍 Technical Explanation & Microsoft Learn Context</summary>

No is the correct answer here. To meet the specific requirement of automatically blocking TCP port 8080 between virtual networks when an NSG is created, you would need to create a custom Azure policy. Built-in policies provided by Microsoft focus on general compliance and best practices and do not cover specific, custom configurations such as blocking a specific port across all new NSGs. Creating a custom policy allows you to define specific actions, such as blocking or allowing certain ports, tailored to your Azure environment's unique needs.



Reference(s):

https://docs.microsoft.com/en-us/azure/azure-policy/policy-definition

https://learn.microsoft.com/en-us/azure/governance/policy/tutorials/create-custom-policy-definition

Domain
Manage Azure identities and governance
</details>

---

#### [Exam #4 - Q20] Viewing ARM Deployment History and Templates

- **Domain:** `Manage Azure identities and governance` | **Pillar Category:** `ARM Templates`

**Scenario Context:**
> You have an Azure subscription named Subscription1 that is shared across multiple departments. The subscription currently includes the following resources:
> 
> storage1 - Azure Storage account
> 
> RG1 - Resource group
> 
> container1 - Blob container
> 
> share1 - Azure file share
> 
> Another administrator deploys two new resources, a virtual machine named VM1 and a storage account named storage2, by using a single Azure Resource Manager (ARM) template.
> 

> [!IMPORTANT]
> **🎯 Core Platform Rule & Architectural Boundary:**
> To review the ARM template used to deploy resources (such as VM1 and storage2), you must navigate to the **Resource Group blade (`RG1`)** and select **Deployments**. The deployment history, input parameters, and original template are tracked at the Resource Group scope.

> [!WARNING]
> **⚠️ The Candidate Trap / Skimming Casualties:**
> Looking at the `VM1` blade. The VM blade offers "Export template" (which reverse-engineers current state), but historical deployment records live on the Resource Group.

**Key AZ-104 Takeaway:** `View ARM deployment history and original templates in the **Resource Group blade** (`RG1`).`

<details>
<summary>🔍 Technical Explanation & Microsoft Learn Context</summary>

RG1 is correct because to view the Azure Resource Manager (ARM) template used for a deployment, you need to access the Resource Group (in this case, RG1) where the deployment was made. The Resource Group blade in the Azure portal includes an option to view the deployment history and allows you to access the templates used in those deployments.


container1 is incorrect because a Blob container does not have deployment information or templates associated with it directly. It is a storage object within a storage account and lacks deployment-level insights.

storage1 is incorrect as it is the storage account itself, and the ARM template used for deployments would not be accessible from the storage account blade. Templates are accessible through the Resource Group level.

VM1 is incorrect because while you can see configuration and settings specific to VM1, the VM blade does not provide access to the ARM template used in the original deployment. The Resource Group blade is needed for viewing deployment templates.



Reference(s):

https://learn.microsoft.com/en-us/azure/azure-resource-manager/templates/deployment-history

Domain
Manage Azure identities and governance
</details>

---

#### [Exam #4 - Q27] SSPR Multi-Method Authentication Requirement

- **Domain:** `Manage Azure identities and governance` | **Pillar Category:** `SSPR Methods`

**Scenario Context:**
> You have a Microsoft Entra tenant named apexcore.onmicrosoft.com that contains the following users:
> 
> User1 is a member of Group1 and has no directory role assigned.
> 
> User2 is a member of Group2 and has no directory role assigned.
> 
> User3 is a member of Group1 and Group2, and is assigned the User Administrator role.
> 
> 
> You enable password reset for apexcore.onmicrosoft.com as below:
> 
> SSPR is enabled for Selected users only.

> [!IMPORTANT]
> **🎯 Core Platform Rule & Architectural Boundary:**
> When SSPR requires **2 authentication methods**, answering security questions satisfies only ONE method. Answering 3 security questions correctly does NOT allow immediate password reset; the user must still provide a second distinct method (such as mobile phone verification).

> [!WARNING]
> **⚠️ The Candidate Trap / Skimming Casualties:**
> Skimming past "Number of methods required to reset: 2" and seeing only "Number of security questions required: 3". Questions are 1 method category.

**Key AZ-104 Takeaway:** `Security questions count as a single authentication method; multi-method SSPR requires a second distinct method.`

<details>
<summary>🔍 Technical Explanation & Microsoft Learn Context</summary>

False is correct because, based on the password reset settings, two methods are required for a successful password reset. Although User2 can use security questions as one of the authentication methods, they would still need to provide a second method (such as a mobile phone verification) to reset their password. Answering only three security questions alone is insufficient as per the configured policy, which mandates two authentication methods.



Reference(s):

https://learn.microsoft.com/en-us/entra/identity/authentication/tutorial-enable-sspr

https://learn.microsoft.com/en-us/entra/identity/authentication/passwords-faq

Domain
Manage Azure identities and governance
</details>

---

#### [Exam #4 - Q29] User Administrator Administrative Boundaries (SSPR Methods)

- **Domain:** `Manage Azure identities and governance` | **Pillar Category:** `Admin Roles`

**Scenario Context:**
> You have a Microsoft Entra tenant named apexcore.onmicrosoft.com that contains the following users:
> 
> User1 is a member of Group1 and has no directory role assigned.
> 
> User2 is a member of Group2 and has no directory role assigned.
> 
> User3 is a member of Group1 and Group2, and is assigned the User Administrator role.
> 
> 
> You enable password reset for apexcore.onmicrosoft.com as below:
> 
> SSPR is enabled for Selected users only.

> [!IMPORTANT]
> **🎯 Core Platform Rule & Architectural Boundary:**
> The **User Administrator** directory role allows creating users and resetting passwords for non-administrators, but CANNOT configure tenant-wide authentication methods or SSPR security questions. Only **Global Administrator** or **Authentication Administrator** (or Auth Policy Admin) can modify SSPR security questions.

> [!WARNING]
> **⚠️ The Candidate Trap / Skimming Casualties:**
> Assuming User Administrator has full control over all password reset configurations.

**Key AZ-104 Takeaway:** `Configuring tenant-wide SSPR security questions requires **Global Admin** or **Authentication Admin**; User Admin cannot.`

<details>
<summary>🔍 Technical Explanation & Microsoft Learn Context</summary>

False is correct because although User3 has the User Administrator role, this role does not include permissions to modify the security questions configured for self-service password reset (SSPR). Only users with the Global Administrator or Authentication Administrator roles have the necessary permissions to modify security questions in the SSPR settings.







Reference(s):

https://docs.microsoft.com/en-us/azure/active-directory/authentication/quickstart-sspr

https://docs.microsoft.com/en-us/azure/active-directory/authentication/active-directory-passwords-faq

https://docs.microsoft.com/en-us/azure/active-directory/authentication/concept-sspr-policy

https://docs.microsoft.com/en-us/azure/active-directory/authentication/tutorial-enable-sspr

https://docs.microsoft.com/en-us/azure/active-directory/authentication/howto-sspr-authenticationdata

https://docs.microsoft.com/en-us/azure/active-directory/roles/permissions-reference#user-administrator

Domain
Manage Azure identities and governance
</details>

---

#### [Exam #4 - Q31] Resource Lock Eligible Scopes Hierarchy

- **Domain:** `Manage Azure identities and governance` | **Pillar Category:** `Resource Locks`

**Scenario Context:**
> You have the following Azure resources:
> 
> Tenant Root Group - tenant root management group
> 
> MG1 - management group
> 
> Sub1 - subscription
> 
> RG1 - resource group
> 
> VM1 - virtual machine
> 

> [!IMPORTANT]
> **🎯 Core Platform Rule & Architectural Boundary:**
> Azure Resource Locks can be applied ONLY to: (1) **Subscriptions**, (2) **Resource Groups**, and (3) **Individual Resources**. Resource locks **CANNOT be applied to Management Groups or the Tenant Root Group**! Result: `Sub1, RG1, and VM1 only`.

> [!WARNING]
> **⚠️ The Candidate Trap / Skimming Casualties:**
> Assuming Management Groups can be locked. ARM resource locks operate exclusively at Subscription level and below.

**Key AZ-104 Takeaway:** `Resource Locks can only be applied to **Subscriptions, Resource Groups, and Resources** (never Management Groups).`

<details>
<summary>🔍 Technical Explanation & Microsoft Learn Context</summary>

Sub1, RG1, and VM1 only is correct because locks can be applied at the subscription, resource group, and resource (such as a virtual machine) levels to prevent accidental deletion or modification. In this case, Sub1 (the subscription), RG1 (the resource group), and VM1 (the virtual machine) are valid targets for applying locks to track usage and prevent deletion.


RG1 and VM1 only is incorrect because locks can also be applied at the subscription level (Sub1), not just at the resource group and resource levels.

Sub1 and RG1 only is incorrect because locks can also be applied directly to resources like VM1.

MG1, Sub1, RG1, and VM1 only is incorrect because locks cannot be applied to management groups (MG1).

Tenant Root Group, MG1, Sub1, RG1, and VM1 is incorrect because locks cannot be applied to the Tenant Root Group or management groups.



Reference(s):

https://learn.microsoft.com/en-us/azure/azure-resource-manager/management/lock-resources?tabs=json

Domain
Manage Azure identities and governance
</details>

---

#### [Exam #4 - Q32] Azure Tags Eligible Scopes Hierarchy

- **Domain:** `Manage Azure identities and governance` | **Pillar Category:** `Tags`

**Scenario Context:**
> You have the following Azure resources:
> 
> Tenant Root Group - tenant root management group
> 
> MG1 - management group
> 
> Sub1 - subscription
> 
> RG1 - resource group
> 
> VM1 - virtual machine
> 

> [!IMPORTANT]
> **🎯 Core Platform Rule & Architectural Boundary:**
> Azure Tags can be applied to: (1) **Subscriptions**, (2) **Resource Groups**, and (3) **Individual Resources**. Tags **CANNOT be applied to Management Groups or the Tenant Root Group**! Result: `Sub1, RG1, and VM1 only`.

> [!WARNING]
> **⚠️ The Candidate Trap / Skimming Casualties:**
> Assuming Management Groups support Azure tagging. Resource tagging is an ARM feature for Subscriptions, RGs, and resources.

**Key AZ-104 Takeaway:** `Tags can only be applied to **Subscriptions, Resource Groups, and Resources** (never Management Groups).`

<details>
<summary>🔍 Technical Explanation & Microsoft Learn Context</summary>

Sub1, RG1, and VM1 only is correct because tags can be applied to subscriptions (Sub1), resource groups (RG1), and resources (such as VM1) in Azure. Tags cannot be applied to management groups (MG1) or the Tenant Root Group.




Reference(s):

https://learn.microsoft.com/en-us/azure/azure-resource-manager/management/tag-resources?tabs=json

Domain
Manage Azure identities and governance
</details>

---

#### [Exam #4 - Q33] RBAC Scope Inheritance — Subscription Owner Inherits VM

- **Domain:** `Manage Azure identities and governance` | **Pillar Category:** `RBAC Hierarchy`

**Scenario Context:**
> You are provided with a JSON file that lists several Azure role assignments at different scopes as shown below.
> 
> [
>   {
>     "RoleAssignmentId": "f1a9c2d4-8b35-4e71-9c2a-6d5e7f8a9012",
>     "Scope": "/subscriptions/9b2d7f41-6c8e-4a55-b1d9-3e7f2a6c4b10",
>     "DisplayName": "User1",
>     "SignInName": "User1@apexcore.onmicrosoft.com",
>     "RoleDefinitionName": "Owner"
>   },
>   {
>     "RoleAssignmentId": "a7c4e1b2-5d93-4f60-8a1e-2b6c9d7f3e44",

> [!IMPORTANT]
> **🎯 Core Platform Rule & Architectural Boundary:**
> User3 is explicitly assigned Owner at `VM1`. User1 is assigned Owner at the parent `Subscription`. Because RBAC roles inherit downward through the container hierarchy, User1 is ALSO an Owner of VM1. Result: **User1 and User3 are assigned the Owner role for VM1**.

> [!WARNING]
> **⚠️ The Candidate Trap / Skimming Casualties:**
> Looking only at the exact line matching VM1 and forgetting that Subscription Owner inherits full ownership over all child resources.

**Key AZ-104 Takeaway:** `Subscription Owners automatically inherit Owner permissions on all VMs within the subscription.`

<details>
<summary>🔍 Technical Explanation & Microsoft Learn Context</summary>

User1 and User3 are is correct because in the provided role assignment file, User3 is specifically assigned the Owner role at the scope of VM1 (/subscriptions/.../resourceGroups/RG1/providers/Microsoft.Compute/virtualMachines/VM1).

And User1 is the owner of the subscription, which inherently makes it the owner of VM inside that subscription as well.



Reference(s):

https://learn.microsoft.com/en-us/azure/role-based-access-control/built-in-roles

https://learn.microsoft.com/en-us/azure/role-based-access-control/rbac-and-directory-admin-roles

Domain
Manage Azure identities and governance
</details>

---

### Pillar 2: Virtual Networking Architecture, Peering & Routing

*Service Endpoint addressing reality, NSG Internet-only deny rules, VNet Peering Disconnected state, cross-tenant VPN gateways, GatewaySubnet CIDR exhaustion, Azure Firewall placement, and Azure Reserved IPs.*

#### [Exam #3 - Q08] Azure Bastion Native Client CLI Workflow

- **Domain:** `Implement and manage virtual networking` | **Pillar Category:** `Azure Bastion`

**Scenario Context:**
> You have a Windows 11 computer named Device1 and an Azure subscription that includes the following resources:
> 
> A virtual network named VNET1
> 
> A virtual machine named VM1 that runs Windows Server 2022, has no public IP address, and is connected to VNET1
> 
> An Azure Bastion Basic SKU host named Bastion1 that is connected to VNET1
> 
> Device1 has both Azure PowerShell and the Azure CLI installed.
> 
> You need to establish a Remote Desktop (RDP) connection from Device1 to VM1.
> 

> [!IMPORTANT]
> **🎯 Core Platform Rule & Architectural Boundary:**
> To connect to an Azure VM from a Windows 11 PC using native RDP (mstsc.exe) via Azure Bastion:
1. Upgrade Bastion to the **Standard SKU** (Native Client is unsupported on Basic SKU).
2. Under Bastion Configuration, check **Native Client Support**.
3. From the local command line, run: `az network bastion rdp --name Bastion1 --resource-group RG1 --target-resource-id <VM-ID>`.
You do NOT run `mstsc.exe` directly; the CLI authenticates to Azure, creates an encrypted HTTPS tunnel through Bastion, and spawns the local RDP client with a loopback port.

> [!WARNING]
> **⚠️ The Candidate Trap / Skimming Casualties:**
> Launching `mstsc.exe` directly and typing Bastion's public IP. Native client connections MUST be initiated via the Azure CLI or PowerShell tunnel.

**Key AZ-104 Takeaway:** `Bastion Native Client: Standard SKU -> Enable Native Client -> CLI `az network bastion rdp`.`

<details>
<summary>🔍 Technical Explanation & Microsoft Learn Context</summary>

(Action 3) Upgrade Bastion1 to the Standard SKU – To use the native client feature for Azure Bastion, which allows connecting via a local RDP client (such as mstsc.exe), Bastion1 must be upgraded to the Standard SKU, as this feature is not available with the Basic SKU.

(Action 1) From Bastion1, select Native Client Support – After upgrading, enable the native client support option within the Azure Bastion configuration. This feature allows Device1 to connect to VM1 through Bastion using an RDP client.



(Action 6) From Azure CLI on Device1, run az network bastion rdp – Use the az network bastion rdp command on Device1’s Azure CLI to initiate the RDP connection to VM1 through Bastion1. This command establishes the RDP session without requiring the direct use of mstsc.exe.



To connect via RDP, use the following command:

az network bastion rdp --name "<BastionName>" --resource-group "<ResourceGroupName>" --target-resource-id "<VMResourceId>"



(Action 2) On Device1, run mstsc.exe is not necessary when using the Azure CLI command, as az network bastion rdp initiates the connection directly.



(Action 4) Enable Kerberos authentication and (Action 5) Enable just-in-time (JIT) VM access are not required for this setup.



Reference(s):

https://learn.microsoft.com/en-us/azure/bastion/bastion-connect-cli

https://learn.microsoft.com/en-us/azure/bastion/native-client

Domain
Implement and manage virtual networking
</details>

---

#### [Exam #3 - Q35] ARM Template Multi-Zone Deployment VNet Connectivity

- **Domain:** `Implement and manage virtual networking` | **Pillar Category:** `Multi-Zone VNet`

**Scenario Context:**
> You have an Azure subscription that includes a virtual network named VNET1 located in the East US 2 region. Two network interfaces, VM1-NI and VM2-NI, are connected to VNET1.
> 
> You successfully deploy the following Azure Resource Manager template.
> 
> {
>   "apiVersion": "2017-03-30",
>   "type": "Microsoft.Compute/virtualMachines",
>   "name": "VM1",
>   "zones": "1",
>   "location": "EastUS2",
>   "dependsOn": [
>     "[resourceId('Microsoft.Network/networkInterfaces', 'VM1-NI')]"

> [!IMPORTANT]
> **🎯 Core Platform Rule & Architectural Boundary:**
> In Azure, **Virtual Networks are regional constructs** that span all Availability Zones within that region. In an ARM template where VM1 has `"zones": "1"` and VM2 has `"zones": "2"`, both VMs can attach their network interfaces to the same subnet in `VNet1` in East US 2. Statement: "VM1 and VM2 can connect to VNet1" is **True**.

> [!WARNING]
> **⚠️ The Candidate Trap / Skimming Casualties:**
> Assuming Availability Zones require isolated VNets or that cross-zone NIC attachment to a single VNet is invalid. Subnets and VNets natively span all 3 zones in a region.

**Key AZ-104 Takeaway:** `Virtual Networks span all availability zones in a region; multi-zone VMs connect to the same VNet seamlessly.`

<details>
<summary>🔍 Technical Explanation & Microsoft Learn Context</summary>

True is the correct answer here. VM1 and VM2 can connect to VNET1 as they both have network interfaces (VM1-NI and VM2-NI) explicitly linked to VNET1 within the same location, "East US 2." This configuration ensures that both virtual machines are part of VNET1 and can communicate within this virtual network.



Reference(s):

https://learn.microsoft.com/en-us/azure/virtual-network/virtual-network-vnet-plan-design

Domain
Implement and manage virtual networking
</details>

---

#### [Exam #4 - Q07] Microsoft Entra ID Service Endpoint Addressing Reality

- **Domain:** `Implement and manage virtual networking` | **Pillar Category:** `Service Endpoints`

**Scenario Context:**
> You have an Azure subscription that includes two storage accounts named contoso101 and contoso102.
> 
> The subscription also contains two virtual machines with the following configurations:
> 
> VM1 is connected to VNet1/Subnet1 and uses a Basic public IP address SKU.
> 
> VM2 is connected to VNet1/Subnet2 and uses a Standard public IP address SKU.
> 
> Within VNet1, service endpoints are configured as follows:
> 
> Microsoft.AzureActiveDirectory is enabled on Subnet2.
> 

> [!IMPORTANT]
> **🎯 Core Platform Rule & Architectural Boundary:**
> Microsoft Entra ID is a multi-tenant global cloud service that **is accessible ONLY via public IP addresses**! Enabling the `Microsoft.AzureActiveDirectory` service endpoint allows Entra ID to identify the originating VNet/subnet, but **VM2 DOES NOT USE A PRIVATE IP ADDRESS to access Entra ID**.

> [!WARNING]
> **⚠️ The Candidate Trap / Skimming Casualties:**
> Assuming that enabling any Service Endpoint provides a private IP address. Private IPs are provided by Azure Private Endpoints (Private Link), NOT service endpoints!

**Key AZ-104 Takeaway:** `Service Endpoints do NOT assign private IPs to PaaS services; Microsoft Entra ID is always accessed via public IPs.`

<details>
<summary>🔍 Technical Explanation & Microsoft Learn Context</summary>

False is the correct answer here. While there is a service endpoint for Microsoft.AzureActiveDirectory on Subnet2, which VM2 is connected to, this does not mean that VM2 can use a private IP address to access Microsoft Entra ID. Microsoft Entra ID is a global service that is accessible only via public IP addresses. The service endpoint for Microsoft.AzureActiveDirectory allows secure access to Entra ID but does not provide connectivity via private IP addresses; it only restricts access to specific VNets and subnets to enhance security while still using public IPs for the actual connection.



Reference(s):

https://learn.microsoft.com/en-us/entra/fundamentals/whatis

Domain
Implement and manage virtual networking
</details>

---

#### [Exam #4 - Q09] NSG Rule Scope: Internet Deny vs Intra-VNet Traffic

- **Domain:** `Implement and manage virtual networking` | **Pillar Category:** `NSG Flow`

**Scenario Context:**
> You have an Azure subscription that contains the following resources:
> 
> A virtual network named VNET1, which includes two subnets.
> 
> subnet1 uses the IP address range 10.3.0.0/24.
> 
> subnet2 uses the IP address range 10.4.0.0/24.
> 
> A network security group named NSG1.
> 
> A virtual machine named vm1 that has the private IP address 10.3.0.15 and is deployed in subnet1.
> 

> [!IMPORTANT]
> **🎯 Core Platform Rule & Architectural Boundary:**
> The `HTTPS_VM1_Deny` rule (priority 110) blocks inbound TCP 443 traffic where **Source: Internet**. VM2 is located on Subnet2 inside `VNET1` (`10.4.0.16`). Because VM2 is within the virtual network, the default rule `AllowVnetInBound` (priority 65000) permits HTTPS traffic from VM2 to VM1! Result: **True**.

> [!WARNING]
> **⚠️ The Candidate Trap / Skimming Casualties:**
> Skimming and seeing only "Deny HTTPS on VM1" without checking the Source! The rule blocks the Internet, NOT internal VNet traffic!

**Key AZ-104 Takeaway:** `An NSG deny rule with `Source: Internet` does NOT block intra-VNet traffic between subnets.`

<details>
<summary>🔍 Technical Explanation & Microsoft Learn Context</summary>

True is the correct answer here. The HTTPS_VM1_Deny rule with priority 110 specifically blocks HTTPS (TCP port 443) traffic only from the Internet to VM1. Since VM2 is within the same virtual network (VNet1), the default VNet-to-VNet communication rule will allow HTTPS traffic between VM2 and VM1. Therefore, VM2 can access VM1 using the HTTPS protocol.



Reference(s):

https://docs.microsoft.com/en-us/azure/virtual-network/network-security-groups-overview

https://docs.microsoft.com/en-us/azure/virtual-network/service-tags-overview

Domain
Implement and manage virtual networking
</details>

---

#### [Exam #4 - Q22] Azure Firewall VNet Placement — Region and Resource Group Colocation

- **Domain:** `Implement and manage virtual networking` | **Pillar Category:** `Azure Firewall`

**Scenario Context:**
> You have an Azure subscription that includes several virtual networks deployed across different regions and resource groups.
> 
> The virtual networks are configured as follows:
> 
> VNET1 is deployed in the West US region and belongs to resource group RG1.
> 
> VNET2 is deployed in the Central US region and belongs to resource group RG1.
> 
> VNET3 is deployed in the Central US region and belongs to resource group RG2.
> 
> VNET4 is deployed in the West US region and belongs to resource group RG2.
> 

> [!IMPORTANT]
> **🎯 Core Platform Rule & Architectural Boundary:**
> An Azure Firewall (AF1) **MUST be deployed in the same region AND the same Resource Group as the Virtual Network** it attaches to! AF1 is in `RG1` in West US. Although `VNET4` is in West US, it belongs to `RG2`. Therefore, `VNET1` (West US, RG1) is the **ONLY** valid target virtual network!

> [!WARNING]
> **⚠️ The Candidate Trap / Skimming Casualties:**
> Selecting `VNET1 and VNET4 only` based purely on region matching. Azure Firewall strictly mandates being in the SAME Resource Group as its parent VNet!

**Key AZ-104 Takeaway:** `Azure Firewall must reside in the **same region AND same Resource Group** as its virtual network.`

<details>
<summary>🔍 Technical Explanation & Microsoft Learn Context</summary>

VNET1 only is correct because Azure Firewall can connect to a virtual network within the same region and resource group. In this scenario, AF1 is deployed in RG1 in the West US region. While VNET4 is also in the West US region, it is in a different resource group (RG2), which prevents AF1 from connecting to it. Therefore, VNET1 is the only virtual network eligible for connection to AF1.




Reference(s):

https://learn.microsoft.com/en-us/azure/firewall/firewall-faq#are-there-any-firewall-resource-group-restrictions

Domain
Implement and manage virtual networking
</details>

---

#### [Exam #4 - Q37] Remediating Disconnected VNet Peering State

- **Domain:** `Implement and manage virtual networking` | **Pillar Category:** `VNet Peering`

**Scenario Context:**
> You have several virtual networks in your Azure environment. The peering settings for vNET6 are configured as follows:
> 
> A peering connection Peering1 to vNET1 exists, but its Peering status is Disconnected and Gateway transit is Enabled.
> 
> A peering connection Peering2 to vNET2 exists, but its Peering status is Disconnected and Gateway transit is Disabled.
> 
> Based on this configuration, complete the statement:
> 
> “To change the peering connection between vNET6 and vNET1 to a Connected state, you must first _____________________.”
> 
> add a service endpoint
> 

> [!IMPORTANT]
> **🎯 Core Platform Rule & Architectural Boundary:**
> When an Azure VNet peering enters the **Disconnected** state (typically because the reciprocal peering on the remote VNet was deleted), it cannot be reconnected in-place. You must **delete the disconnected peering (`Peering1`)** and recreate the bidirectional peering relationship.

> [!WARNING]
> **⚠️ The Candidate Trap / Skimming Casualties:**
> Attempting to modify address space or add service endpoints. A disconnected peering must be deleted and recreated.

**Key AZ-104 Takeaway:** `To restore connectivity for a Disconnected peering, you must **delete the peering and recreate it**.`

<details>
<summary>🔍 Technical Explanation & Microsoft Learn Context</summary>

delete peering1 is the correct answer because a peering connection in the Disconnected state indicates that the peering relationship is broken or missing from one side. To restore connectivity between vNET6 and vNET1, the disconnected peering must first be deleted and then recreated.

Although Azure now supports modifying the address space of peered virtual networks without deleting the peering, that functionality applies to active peerings that can be synchronized afterward. In this scenario, the issue is the Disconnected peering state itself, not an address-space update.



Reference(s):

https://learn.microsoft.com/en-us/azure/virtual-network/virtual-network-manage-peering

Domain
Implement and manage virtual networking
</details>

---

#### [Exam #4 - Q43] Cross-Tenant Virtual Network Connectivity via VPN Gateways

- **Domain:** `Implement and manage virtual networking` | **Pillar Category:** `VPN Gateways`

**Scenario Context:**
> You have two Azure subscriptions named Subscription1 and Subscription2.
> Each subscription is associated with a different Microsoft Entra tenant.
> 
> The resources are configured as follows:
> 
> Subscription1
> 
> Contains a virtual network named VNet1
> 
> VNet1 has an address space of 10.0.0.0/16
> 
> VNet1 contains a virtual machine named VM1

> [!IMPORTANT]
> **🎯 Core Platform Rule & Architectural Boundary:**
> Connecting VNet1 in Subscription1 (Tenant 1) to VNet2 in Subscription2 (Tenant 2) across different Microsoft Entra tenants requires provisioning **Virtual Network Gateways** in each VNet and establishing a VNet-to-VNet VPN connection.

> [!WARNING]
> **⚠️ The Candidate Trap / Skimming Casualties:**
> Attempting to change IP addresses or move VMs between tenants. VNet-to-VNet VPN is the standard mechanism for cross-tenant networking.

**Key AZ-104 Takeaway:** `Cross-tenant VNet connectivity is achieved by creating **Virtual Network Gateways** for VNet-to-VNet VPN.`

<details>
<summary>🔍 Technical Explanation & Microsoft Learn Context</summary>

Create and configure virtual network gateways for the virtual networks is correct because to connect VNet1 in Subscription1 to VNet2 in Subscription2, you need to set up VNet-to-VNet connectivity across different subscriptions and tenants. The recommended approach for achieving this connection is to provision virtual network gateways in each virtual network and establish a VPN connection between them. This approach supports cross-subscription and cross-tenant connections.

Move the virtual machine VM1 from Subscription1 to Subscription2 is incorrect because moving the VM does not address the need to connect the virtual networks across different subscriptions and tenants.

Move the virtual network VNet1 into Subscription2 is incorrect because moving the entire virtual network to the same subscription is unnecessary when you can achieve connectivity through virtual network gateways.

Change the IP address range assigned to VNet2 is incorrect because there is no overlapping IP address space that would prevent connectivity; both address spaces are already compatible.



Reference(s):

https://learn.microsoft.com/en-us/azure/vpn-gateway/vpn-gateway-howto-vnet-vnet-resource-manager-portal

Domain
Implement and manage virtual networking
</details>

---

#### [Exam #4 - Q54] Migrating Domain Controllers to Azure — Reserved IP Addresses

- **Domain:** `Implement and manage virtual networking` | **Pillar Category:** `Reserved IPs`

**Scenario Context:**
> Your on-premises network hosts an Active Directory Domain Services (AD DS) domain named apexcore.com. The domain includes the following servers:
> 
> 
> You are planning to migrate the apexcore.com domain to Azure.
> 
> You create an Azure virtual network named VNET1 with these configurations:
> 
> Address space: 10.0.0.0/16
> 
> Subnet configuration:
> 
> Subnet name: Subnet1

> [!IMPORTANT]
> **🎯 Core Platform Rule & Architectural Boundary:**
> Azure **reserves the first four IP addresses and the last IP address** in every subnet. In `10.0.1.0/24`, reserved IPs are: `.0` (network), `.1` (default gateway), `.2` & `.3` (Azure DNS mapping), and `.255` (broadcast). The first usable IP is `.4`!
Therefore, `10.0.1.3` is an invalid, reserved IP and cannot be assigned! The only feasible option is to **Obtain an IP address automatically** (and configure a static private IP allocation via Azure DHCP reservation on the NIC).

> [!WARNING]
> **⚠️ The Candidate Trap / Skimming Casualties:**
> Selecting `10.0.1.3`. Candidates forget that Azure reserves `.0` through `.3` in all subnets!

**Key AZ-104 Takeaway:** `Azure reserves `.0`, `.1`, `.2`, `.3`, and `.255`. `10.0.1.3` cannot be assigned; use automatic assignment.`

<details>
<summary>🔍 Technical Explanation & Microsoft Learn Context</summary>

Obtain an IP address automatically is correct because, out of the options given, this is the most feasible solution. While it's generally best practice to assign a static IP to a Domain Controller (DC) to ensure consistent DNS resolution, obtaining an IP automatically can work as long as DC1 remains active. If DC1 is shut down, it may receive a different IP upon restart, which could disrupt DNS resolution.

Use 10.0.1.3 is incorrect because the first four IP addresses within a subnet range (like 10.0.1.0/24) are reserved by Azure, making 10.0.1.3 unavailable for assignment.

Use 10.0.2.1 is incorrect because, although it’s within the overall VNET1 address space, it falls outside of Subnet1’s range (10.0.1.0/24), which would prevent proper network connectivity.

Use 192.168.2.1 is incorrect as this IP is part of the on-premises network and does not exist within VNET1’s address space, making it unusable in the Azure virtual network.



Reference(s):

https://learn.microsoft.com/en-us/azure/cloud-adoption-framework/ready/azure-best-practices/dns-for-on-premises-and-azure-resources

Domain
Implement and manage virtual networking
</details>

---

#### [Exam #4 - Q61] UDR Address Prefix for GatewaySubnet Ingress Routing

- **Domain:** `Implement and manage virtual networking` | **Pillar Category:** `UDR Routing`

**Scenario Context:**
> You have an Azure subscription that includes a virtual network named VNet1.
> VNet1 uses the IP address space 10.0.0.0/16 and contains the following subnets:
> 
> Subnet0 (IP address range: 10.0.0.0/24)
> 
> Subnet1 (IP address range: 10.0.1.0/24)
> 
> Subnet2 (IP address range: 10.0.2.0/24)
> 
> GatewaySubnet (IP address range: 10.0.254.0/24)
> 
> Subnet1 hosts a virtual appliance named VM1, which functions as a router.

> [!IMPORTANT]
> **🎯 Core Platform Rule & Architectural Boundary:**
> To force all incoming traffic from a VPN Gateway destined for VNet1 to route through NVA `VM1`, the route table applied to `GatewaySubnet` must specify the destination address prefix as the **entire VNet address space (`10.0.0.0/16`)** with next hop `Virtual appliance`.

> [!WARNING]
> **⚠️ The Candidate Trap / Skimming Casualties:**
> Specifying `10.0.254.0/24` (the GatewaySubnet itself) or a single subnet. The route must cover the entire VNet destination range.

**Key AZ-104 Takeaway:** `Route table on GatewaySubnet routing ingress traffic to an NVA must specify the **VNet CIDR (`10.0.0.0/16`)**.`

<details>
<summary>🔍 Technical Explanation & Microsoft Learn Context</summary>

10.0.0.0/16 is correct because it represents the entire IP address range of VNet1, including all its subnets (Subnet0, Subnet1, Subnet2, and GatewaySubnet). Configuring this address prefix in the route table ensures that all traffic arriving at the VPN gateway and destined for any subnet in VNet1 is routed through the virtual appliance (VM1) in Subnet1.



10.0.1.0/24 is incorrect because this prefix only applies to Subnet1. Configuring RT1 with this prefix will not ensure that all traffic from the VPN gateway to the other subnets passes through VM1.



10.0.254.0/24 is incorrect because this prefix refers specifically to the GatewaySubnet. It does not cover the entire VNet, and traffic to other subnets will not be routed through VM1.



Reference(s):

https://azure.microsoft.com/en-in/solutions/network-appliances

https://learn.microsoft.com/en-us/azure/virtual-network/virtual-networks-udr-overview

Domain
Implement and manage virtual networking
</details>

---

#### [Exam #4 - Q75] Site-to-Site VPN Subnet Capacity Constraint (GatewaySubnet Exhaustion)

- **Domain:** `Implement and manage virtual networking` | **Pillar Category:** `VPN Sizing`

**Scenario Context:**
> You manage two Azure subscriptions named Subscription1 and Subscription2.
> 
> Subscription1 has the following virtual networks:
> 
> 
> The virtual networks contain the following subnets:
> 
> 
> Subscription 2 contains the following virtual network:
> 
> Name: VNETA
> 

> [!IMPORTANT]
> **🎯 Core Platform Rule & Architectural Boundary:**
> Deploying a VPN Gateway for Site-to-Site VPN strictly requires a dedicated subnet named **`GatewaySubnet`**. `VNET1` has address space `10.10.10.0/24`, and `Subnet11` consumes the entire `10.10.10.0/24` range. Because there is zero unallocated IP space left in VNET1 to create `GatewaySubnet`, a VPN Gateway cannot be created. Result: **False**.

> [!WARNING]
> **⚠️ The Candidate Trap / Skimming Casualties:**
> Checking only that the address spaces of VNET1 and VNET2 do not overlap, while missing that VNET1 has exhausted all its IP space and cannot fit a GatewaySubnet!

**Key AZ-104 Takeaway:** `A Site-to-Site VPN cannot be established if a VNet has no address space left for `GatewaySubnet`.`

<details>
<summary>🔍 Technical Explanation & Microsoft Learn Context</summary>

False is the correct answer here. A Site-to-Site connection in Azure requires a gateway subnet to be present in each virtual network that participates in the connection. However, in this case, VNet1 uses the entire address space 10.10.10.0/24 for Subnet11, leaving no free IP range available to define a gateway subnet within VNet1.

Since Azure requires a dedicated subnet named GatewaySubnet with available IPs in the address space for a VPN gateway to function, and VNet1 does not have any spare address space, you cannot deploy a gateway there.

Because of this, a Site-to-Site connection cannot be established between VNet1 and VNet2, even though their address spaces do not overlap.



Reference(s.):

https://learn.microsoft.com/en-us/azure/vpn-gateway/vpn-gateway-howto-site-to-site-resource-manager-portal

https://learn.microsoft.com/en-us/azure/vpn-gateway/vpn-gateway-about-vpngateways

https://learn.microsoft.com/en-us/azure/vpn-gateway/tutorial-site-to-site-portal

Domain
Implement and manage virtual networking
</details>

---

#### [Exam #4 - Q77] VNet Peering CIDR Overlap Verification (10.10.10.0/24 vs 10.10.128.0/17)

- **Domain:** `Implement and manage virtual networking` | **Pillar Category:** `CIDR Math`

**Scenario Context:**
> You manage two Azure subscriptions named Subscription1 and Subscription2.
> 
> Subscription1 has the following virtual networks:
> 
> 
> 
> The virtual networks contain the following subnets:
> 
> 
> 
> Subscription 2 contains the following virtual network:
> 

> [!IMPORTANT]
> **🎯 Core Platform Rule & Architectural Boundary:**
> `VNET1` has address space `10.10.10.0/24` (IPs `10.10.10.0` – `10.10.10.255`). `VNETA` has address space `10.10.128.0/17` (IPs `10.10.128.0` – `10.10.255.255`). These address spaces **DO NOT OVERLAP**! Therefore, VNET1 and VNETA can be peered without conflict. Result: **True**.

> [!WARNING]
> **⚠️ The Candidate Trap / Skimming Casualties:**
> Seeing `10.10.` in both networks and assuming they overlap! Calculating CIDR boundaries proves there is zero overlap.

**Key AZ-104 Takeaway:** ``10.10.10.0/24` and `10.10.128.0/17` do not overlap; peering succeeds.`

<details>
<summary>🔍 Technical Explanation & Microsoft Learn Context</summary>

True is the correct answer here.

Azure allows peering between VNets as long as the following conditions are met:

No overlapping address ranges

VNets can be in the same or different subscriptions

VNets can be in the same or different regions

Since VNET1 and VNETA are in different regions but have non-overlapping IP ranges, they can be peered using global VNet peering.



Reference(s.):

https://learn.microsoft.com/en-us/azure/virtual-network/virtual-network-peering-overview

https://learn.microsoft.com/en-us/azure/virtual-network/virtual-network-manage-peering

Domain
Implement and manage virtual networking
</details>

---

### Pillar 3: Azure Load Balancers (Basic vs Standard SKU)

*Standard Load Balancer backend pool Public IP alignment, Standard LB default-closed security model (mandatory NSG), and Basic Load Balancer single Availability Set backend constraint.*

#### [Exam #4 - Q12] Standard Load Balancer Backend Pool Public IP Alignment

- **Domain:** `Implement and manage virtual networking` | **Pillar Category:** `Standard LB`

**Scenario Context:**
> Note: This question is part of a series that uses the same overall scenario. Each question in the series proposes a different solution that may or may not satisfy the stated requirement.
> 
> You have an Azure subscription that contains the virtual machines shown in the following table.
> 
> 
> You deploy a load balancer with the following characteristics:
> 
> The load balancer is named LB1.
> 
> It is an internal load balancer.
> 
> It uses the Standard SKU.

> [!IMPORTANT]
> **🎯 Core Platform Rule & Architectural Boundary:**
> Assigning a **Standard SKU public IP** to both VM1 and VM2 satisfies the backend pool requirements of the Standard SKU Load Balancer (`LB1`). Both VMs can now be added to the backend pool.

> [!WARNING]
> **⚠️ The Candidate Trap / Skimming Casualties:**
> Assuming VMs behind a load balancer cannot have public IPs. They can, provided their public IPs match the Standard SKU.

**Key AZ-104 Takeaway:** `VMs in a Standard Load Balancer backend pool can have Standard SKU public IPs.`

<details>
<summary>🔍 Technical Explanation & Microsoft Learn Context</summary>

Yes is the correct answer here. The load balancer in question has a Standard SKU, which requires any associated virtual machines in the backend pool to either have no public IP or a Standard SKU public IP. In this scenario, by creating Standard SKU public IP addresses and associating them with VM1 and VM2, you meet the requirement for compatibility with the Standard SKU load balancer.

For Standard SKU load balancers, virtual machines added to the backend pool must be within the same virtual network and location. Moreover, it’s important that, if public IPs are present, they are also of the Standard SKU type to ensure compatibility with the Standard SKU load balancer.





Reference(s):

https://learn.microsoft.com/en-us/azure/load-balancer/backend-pool-management#limitations

Domain
Implement and manage virtual networking
</details>

---

#### [Exam #4 - Q38] Basic Load Balancer Backend Pool Single Availability Set Constraint

- **Domain:** `Deploy and manage Azure compute resources` | **Pillar Category:** `Basic LB`

**Scenario Context:**
> You have an Azure subscription that includes the following resources:
> 
> VM1 - a virtual machine
> 
> VM2 - a virtual machine
> 
> LB1 - a load balancer that uses the Basic SKU
> 
> You install the Web Server (IIS) role on both VM1 and VM2. After the installation, you add both virtual machines to the backend pool of LB1.
> 
> LB1 is configured as shown below.
> 

> [!IMPORTANT]
> **🎯 Core Platform Rule & Architectural Boundary:**
> A **Basic SKU Load Balancer** strictly mandates that all virtual machines in its backend pool must belong to a **single Availability Set** (or a single VM scale set). They cannot be standalone VMs across different availability sets. Statement: "VM1 is in the same availability set as VM2" is **True**.

> [!WARNING]
> **⚠️ The Candidate Trap / Skimming Casualties:**
> Assuming Basic LB has the multi-availability set flexibility of Standard LB. Basic LB is strictly locked to one Availability Set!

**Key AZ-104 Takeaway:** `VMs in a Basic Load Balancer backend pool MUST reside in the **same Availability Set**.`

<details>
<summary>🔍 Technical Explanation & Microsoft Learn Context</summary>

True is correct because a Basic SKU load balancer requires that all network interfaces (NICs) connected to it be part of the same availability set. This restriction means that both VM1 and VM2 must be in the same availability set to be added to LB1 (a Basic SKU load balancer). The Basic SKU does not support flexibility across multiple availability sets, enforcing that all associated VMs are within the same availability set.





Reference(s):

https://learn.microsoft.com/en-us/azure/load-balancer/load-balancer-overview

https://learn.microsoft.com/en-us/azure/load-balancer/skus

Domain
Deploy and manage Azure compute resources
</details>

---

#### [Exam #4 - Q79] Standard Load Balancer Default-Closed Security Model (Mandatory NSG)

- **Domain:** `Implement and manage virtual networking` | **Pillar Category:** `Standard LB`

**Scenario Context:**
> You have an Azure virtual machine named VM1 that is connected to a virtual network called VNet1. VM1 has the following configuration:
> 
> Subnet: 10.0.0.0/24
> 
> Availability set: AVSet
> 
> Network security group (NSG): None
> 
> Private IP address: 10.0.0.4 (dynamic)
> 
> Public IP address: 40.90.219.6 (dynamic)
> 

> [!IMPORTANT]
> **🎯 Core Platform Rule & Architectural Boundary:**
> Standard Load Balancers are **secure by default** (all inbound flows are closed). To allow internet traffic to reach backend virtual machines through `slb1`, you **MUST create and configure a Network Security Group (NSG)** with an allow inbound rule for the application port.

> [!WARNING]
> **⚠️ The Candidate Trap / Skimming Casualties:**
> Assuming traffic flows through a Standard Load Balancer without an NSG (confusing it with Basic LB, which is open by default). Standard LB drops all traffic unless an NSG explicitly permits it!

**Key AZ-104 Takeaway:** `Standard Load Balancers are closed by default; you MUST **create and configure an NSG** to allow traffic.`

<details>
<summary>🔍 Technical Explanation & Microsoft Learn Context</summary>

Create and configure an NSG is the correct answer here. In the context of an Internet-facing Standard Load Balancer, after configuring the load balancer and assigning a static, standard public IP to the frontend, you must ensure that traffic is allowed through to the VM. A Network Security Group (NSG) is required to define and permit inbound traffic (such as TCP on port 80 or 443) to the VM or subnet where the VM resides.

By default, no inbound traffic is allowed unless explicitly permitted via an NSG. Without an NSG rule allowing the required traffic, even if the frontend IP and backend pool are configured correctly, the connection to VM1 through slb1 would fail due to traffic being denied at the network layer.



Remove the public IP address from VM1 is incorrect because this step is only relevant if the VM had a dynamic public IP that conflicted with the Standard Load Balancer setup. Since the public IP has already been properly configured in the prior step, there's no need to remove it again. The focus now is on allowing traffic through to the VM, not modifying its IP configuration.



Change the private IP address of VM1 to static is incorrect because this is only required in the context of an internal load balancer or when backend pools rely on consistent internal addressing. For Internet-facing load balancers, private IP settings are not critical for enabling frontend communication. What’s essential is that the NSG allows the traffic to reach the backend VM.



Reference(s.):

https://learn.microsoft.com/en-us/azure/virtual-network/network-security-groups-overview

https://learn.microsoft.com/en-us/azure/load-balancer/load-balancer-standard-overview

https://learn.microsoft.com/en-us/azure/load-balancer/load-balancer-troubleshoot#ensure-nsgs-allow-traffic-to-vms-in-the-backend-pool

Domain
Implement and manage virtual networking
</details>

---

### Pillar 4: Storage Architecture, Access Tiers & Protocol Limits

*SMB 3.0 SAS token incompatibility, storage lifecycle management accounts, Archive tier redundancy restrictions, AzCopy v10 data types, container-level SAS scope, host caching data loss, and Cool tier early deletion fees.*

#### [Exam #3 - Q24] SMB Protocol net use SAS Incompatibility (Azure Files)

- **Domain:** `Implement and manage storage` | **Pillar Category:** `Azure Files`

**Scenario Context:**
> You have an Azure subscription named ProdSub01. In the subscription, you create an Azure file share named fileshare01. You then generate a shared access signature (SAS) named SASKey01 with the following configuration:
> 
> Allowed services: File
> 
> Allowed resource types: Service, Container, Object
> 
> Allowed permissions: Read, Write, List
> 
> Start date/time: September 1, 2018 at 2:00 PM
> 
> End date/time: September 14, 2018 at 2:00 PM
> 

> [!IMPORTANT]
> **🎯 Core Platform Rule & Architectural Boundary:**
> The SMB 3.0 protocol used to mount Azure File shares (`net use` on Windows, `mount -t cifs` on Linux) **DOES NOT SUPPORT SAS TOKENS**! SMB authentication **ONLY supports Storage Account Access Keys (Key1/Key2)** or Active Directory Domain Services (Kerberos). Attempting to mount an SMB share via `net use` with a SAS token fails completely with invalid credentials (**will have no access**).

> [!WARNING]
> **⚠️ The Candidate Trap / Skimming Casualties:**
> Because SAS tokens work seamlessly with Azure Files REST API, Storage Explorer, and AzCopy, candidates falsely assume they work with SMB `net use`. They DO NOT! SMB requires the Storage Account Key.

**Key AZ-104 Takeaway:** `SMB `net use` / `mount` CANNOT use SAS tokens! It ONLY accepts Storage Account Keys or AD DS Kerberos.`

<details>
<summary>🔍 Technical Explanation & Microsoft Learn Context</summary>

will have no access is the correct answer here because the net use command relies on the SMB (Server Message Block) protocol, which only supports authentication using the Azure Storage account key for access to Azure File Shares. The SAS token cannot be used for authentication in this context, and attempting to use it will result in an error indicating invalid credentials. Therefore, the user will not gain any access to the file share with the net use command when using the SAS token.



will be asked for credentials is incorrect because the SAS token is not valid for SMB authentication, so no prompt for credentials will occur in a way that allows access.



will have read, write, and list access is incorrect because, without support for SAS authentication, the SMB protocol cannot grant any permissions in this scenario.



will have read-only access is incorrect because the net use command with SAS authentication will not provide any access due to the limitations of the SMB protocol, which requires the storage account key.



Reference(s):

https://learn.microsoft.com/en-us/azure/storage/common/storage-sas-overview

https://learn.microsoft.com/en-us/azure/storage/storage-explorer/vs-azure-tools-storage-manage-with-storage-explorer?tabs=windows

Domain
Implement and manage storage
</details>

---

#### [Exam #3 - Q61] Storage Lifecycle Management Supported Account Types

- **Domain:** `Implement and manage storage` | **Pillar Category:** `Lifecycle`

**Scenario Context:**
> You have an Azure subscription that includes the storage accounts listed below:
> 
> storage1: StorageV2 with geo-zone-redundant storage (GZRS)
> 
> storage2: BlobStorage with read-access geo-redundant storage (RA-GRS)
> 
> storage3: BlockBlobStorage with zone-redundant storage (ZRS)
> 
> You need to determine which of these storage accounts support Azure Blob lifecycle management policies.
> 
> Which storage accounts meet this requirement?
> 

> [!IMPORTANT]
> **🎯 Core Platform Rule & Architectural Boundary:**
> Azure Blob Lifecycle Management rules are supported across **General-purpose v2 (`StorageV2`), legacy Blob storage (`BlobStorage`), and Premium Block Blob (`BlockBlobStorage`)** accounts. All three support automated tiering and deletion policies.

> [!WARNING]
> **⚠️ The Candidate Trap / Skimming Casualties:**
> Candidates falsely believe that Premium BlockBlobStorage accounts or legacy BlobStorage accounts do not support lifecycle policies. They all support lifecycle rules (note: Premium block blobs support delete/snapshot rules, though not tiering to cool/archive).

**Key AZ-104 Takeaway:** `Lifecycle management is supported on **StorageV2, BlobStorage, and BlockBlobStorage** (all three!).`

<details>
<summary>🔍 Technical Explanation & Microsoft Learn Context</summary>

storage1, storage2, and storage3 is correct because all three storage account types—StorageV2, BlobStorage, and BlockBlobStorage—support lifecycle management policies for block blobs and append blobs. These policies enable automated tiering, deletion, and management of blob data to optimize costs and resource usage.





Reference(s):

https://learn.microsoft.com/en-us/azure/storage/blobs/lifecycle-management-overview

Domain
Implement and manage storage
</details>

---

#### [Exam #3 - Q62] Storage Accounts Supporting the Archive Access Tier

- **Domain:** `Implement and manage storage` | **Pillar Category:** `Archive Tier`

**Scenario Context:**
> You have an Azure subscription that includes the storage accounts listed below:
> 
> storage1: StorageV2 with geo-zone-redundant storage (GZRS)
> 
> storage2: BlobStorage with read-access geo-redundant storage (RA-GRS)
> 
> storage3: BlockBlobStorage with zone-redundant storage (ZRS)
> 
> You need to determine which of these storage accounts support moving blob data to the Archive access tier.
> 
> Which storage accounts satisfy this requirement?
> 

> [!IMPORTANT]
> **🎯 Core Platform Rule & Architectural Boundary:**
> The **Archive access tier is supported ONLY on storage accounts configured with LRS, GRS, or RA-GRS**!

**CRITICAL PLATFORM BOUNDARY:**
- **Zone-redundant storage (ZRS) and Geo-zone-redundant storage (GZRS) DO NOT SUPPORT THE ARCHIVE TIER!**
- `storage1` is GZRS -> CANNOT use Archive tier!
- `storage3` is BlockBlobStorage with ZRS -> CANNOT use Archive tier!
- `storage2` is BlobStorage with RA-GRS -> **CAN use Archive tier!**

> [!WARNING]
> **⚠️ The Candidate Trap / Skimming Casualties:**
> Candidates think ZRS or GZRS can tier to Archive. Microsoft Azure Storage does NOT support Archive tier in any ZRS or GZRS configuration! Only LRS, GRS, and RA-GRS can use Archive.

**Key AZ-104 Takeaway:** `Archive tier is ONLY supported on **LRS, GRS, and RA-GRS**. ZRS and GZRS do NOT support Archive!`

<details>
<summary>🔍 Technical Explanation & Microsoft Learn Context</summary>

storage2 only is correct because only storage accounts configured with LRS (Locally Redundant Storage), GRS (Geo-Redundant Storage), or RA-GRS (Read-Access Geo-Redundant Storage) support moving blob data to the Archive access tier.



storage1 is incorrect because it is a StorageV2 account configured with GZRS (Geo-Zone-Redundant Storage), which does not support the Archive access tier.



storage3 is incorrect because it is a BlockBlobStorage account configured with ZRS (Zone-Redundant Storage), which does not support the Archive access tier.



Reference(s):

https://learn.microsoft.com/en-us/azure/storage/blobs/access-tiers-overview

Domain
Implement and manage storage
</details>

---

#### [Exam #3 - Q63] AzCopy v10 Supported Storage Services

- **Domain:** `Implement and manage storage` | **Pillar Category:** `AzCopy`

**Scenario Context:**
> You have an Azure Storage account named storage1.
> 
> You plan to use AzCopy to transfer data into storage1.
> 
> You need to determine which storage services within storage1 support data uploads by using AzCopy.
> 
> Which storage services should you identify?
> 
> file storage only
> 
> Correct answer
> blob storage and file storage only

> [!IMPORTANT]
> **🎯 Core Platform Rule & Architectural Boundary:**
> AzCopy v10 supports transferring data to and from **Blob storage** (block, page, append) and **File storage** (Azure Files shares). AzCopy v10 **DOES NOT SUPPORT Table storage or Queue storage**!

> [!WARNING]
> **⚠️ The Candidate Trap / Skimming Casualties:**
> Assuming AzCopy is a universal tool for all 4 storage services. Tables and Queues are structured messaging/NoSQL data and cannot be transferred with AzCopy.

**Key AZ-104 Takeaway:** `AzCopy v10 supports **Blob storage and File storage only**.`

<details>
<summary>🔍 Technical Explanation & Microsoft Learn Context</summary>

blob storage and file storage only is correct because AzCopy supports copying data to Blob storage and File storage, but not Table storage or Queue storage. AzCopy is specifically designed for transferring blob and file data efficiently within and across Azure storage accounts.

Reference(s):

https://learn.microsoft.com/en-us/azure/storage/common/storage-use-azcopy-v10?tabs=dnf

Domain
Implement and manage storage
</details>

---

#### [Exam #4 - Q48] SAS Token Signed Resource Scope: Container vs Object for Enumeration

- **Domain:** `Implement and manage virtual networking` | **Pillar Category:** `SAS Tokens`

**Scenario Context:**
> You have an Azure subscription that includes a storage account named storacc1.
> The storacc1 account contains blob data stored in a container named cont1.
> 
> You plan to share access to storacc1 by generating a shared access signature (SAS).
> 
> The SAS must meet the following requirements:
> 
> Ensure that the SAS can only be used to enumerate and download blobs stored in cont1.
> 
> Use the principle of least privilege.
> 
> Which three settings should you enable?

> [!IMPORTANT]
> **🎯 Core Platform Rule & Architectural Boundary:**
> To allow a Shared Access Signature (SAS) to **enumerate (list) and download** blobs stored in `cont1`, the SAS signed resource must be set to **Container**, with permissions **Read** (download) and **List** (enumerate). Setting the scope to Object allows downloading a specific known blob, but forbids listing container contents.

> [!WARNING]
> **⚠️ The Candidate Trap / Skimming Casualties:**
> Selecting `Object`. An Object-level SAS cannot enumerate or list blobs within a container!

**Key AZ-104 Takeaway:** `Enumerating blobs in a container requires a **Container-scoped** SAS with **Read and List** permissions.`

<details>
<summary>🔍 Technical Explanation & Microsoft Learn Context</summary>

Container is correct.  This level of access limits the scope to container-level operations, specifically allowing access to cont1 where the blobs are stored.



Read and List are correct. Enabling Read and List permissions ensures that the SAS can only enumerate and download blobs within container1. Read permission allows downloading the blobs, and List permission allows enumerating the blobs within the container.



Reference(s):

https://learn.microsoft.com/en-us/rest/api/storageservices/create-user-delegation-sas#specify-the-signed-resource-field

https://learn.microsoft.com/en-us/rest/api/storageservices/create-user-delegation-sas#specify-permissions

Domain
Implement and manage virtual networking
</details>

---

#### [Exam #4 - Q57] Host Caching Configuration to Prevent Data Loss on Host Crash

- **Domain:** `Implement and manage storage` | **Pillar Category:** `Disks`

**Scenario Context:**
> You have an Azure subscription that includes a virtual machine named VM1.
> 
> You plan to attach a 1 TB data disk to VM1. The disk must meet the following requirements:
> 
> It must remain available if an entire datacenter becomes unavailable.
> 
> It must deliver the lowest possible latency and the highest performance.
> 
> It must prevent data loss in the event that the host fails.
> 
> Which host caching would you recommend?
> 

> [!IMPORTANT]
> **🎯 Core Platform Rule & Architectural Boundary:**
> Write caching (`Read/Write`) stores write data in volatile host RAM before flushing to persistent disk. If the physical hypervisor host crashes, unflushed write data in the cache is permanently lost! To prevent any data loss on host failure while optimizing read speed, recommend **Read-only** host caching (or None).

> [!WARNING]
> **⚠️ The Candidate Trap / Skimming Casualties:**
> Recommending `Read/Write` caching. Read/Write caching introduces severe data loss risk during unexpected host hardware failures!

**Key AZ-104 Takeaway:** `To prevent data loss on host crash, avoid Read/Write caching; use **Read-only** caching.`

<details>
<summary>🔍 Technical Explanation & Microsoft Learn Context</summary>

Read-only is correct because it provides a balance between performance and data durability. Enabling Read-only caching on a Premium SSD with zone-redundant storage (ZRS) allows frequently accessed data to be cached, which enhances read performance without risking significant data loss. In the event of a host failure, data is read from the redundant storage across zones, ensuring data resiliency. Since only read operations are cached, the data stored on disk remains consistent and resilient to host failures, addressing the requirement of no data loss.


Although None caching eliminates any risk of data loss, Read-only caching is acceptable for workloads that prioritize high performance and data resiliency, as it does not impact data integrity during writes.

None is incorrect because, while it prevents any risk of data loss, it does not utilize the performance benefits of read caching, which may be desirable for high-performance workloads with Premium SSD storage.



Read/Write is incorrect as it caches both read and write operations on the host, which can result in data loss in the event of a host failure. This does not meet the requirement to ensure that no data loss occurs if a host fails.



Reference(s):

https://learn.microsoft.com/en-us/azure/architecture/example-scenario/identity/adds-extend-domain#vm-recommendations

Domain
Implement and manage storage
</details>

---

#### [Exam #4 - Q73] Storage Access Tier Early Deletion Penalty: Cool Tier (30 Days)

- **Domain:** `Implement and manage storage` | **Pillar Category:** `Early Deletion`

**Scenario Context:**
> You have an Azure Storage account named storage1 that has the Blob service properties shown in the following exhibit.
> 
> 
> 
> 
> 
> On January 1, the following blobs are uploaded to storage1:
> 
> File1 is stored in the Hot access tier
> 
> File2 is stored in the Cool access tier
> 

> [!IMPORTANT]
> **🎯 Core Platform Rule & Architectural Boundary:**
> The **Cool access tier has a 30-day minimum retention period**. If a blob is deleted, overwritten, or moved to another tier before 30 days, Azure charges a prorated early deletion fee for the remaining days. `File2` was moved to Archive after 14 days; an early deletion penalty for the remaining 16 days (30 - 14) is charged! Result: **True**.

> [!WARNING]
> **⚠️ The Candidate Trap / Skimming Casualties:**
> Assuming moving a blob to Archive is free of early deletion charges. Tier transitions before 30 days trigger early deletion fees!

**Key AZ-104 Takeaway:** `Moving a blob out of the **Cool tier before 30 days** triggers a prorated early deletion charge.`

<details>
<summary>🔍 Technical Explanation & Microsoft Learn Context</summary>

True is the correct answer here. File2 was added on January 1 with the Cool access tier and was moved to the Archive access tier on January 15; just 14 days after it was created. The Cool tier has a minimum retention period of 30 days, meaning that if a blob is deleted, overwritten, or moved to another tier before 30 days, an early deletion penalty applies.

Since File2 was moved from Cool to Archive after 14 days, Azure will apply a prorated early deletion charge for 16 days (i.e., 30 - 14). This charge reflects the unused portion of the required minimum retention period in the Cool tier.



Reference(s.):

https://learn.microsoft.com/en-us/azure/storage/blobs/access-tiers-overview

Domain
Implement and manage storage
</details>

---

### Pillar 5: Compute, Containers, App Service & Infrastructure as Code

*ACR Content Trust, App Service backup storage account requirement, App Service _backup.filter syntax, ACI persistent Azure Files mounts, VMSS DSC extensions, App Service Zone Redundancy, App Service 0-day retention, slot isolation, and subscription-level ARM deployment.*

#### [Exam #3 - Q18] Azure Container Registry (ACR) Cryptographic Signing via Content Trust

- **Domain:** `Deploy and manage Azure compute resources` | **Pillar Category:** `ACR`

**Scenario Context:**
> You have an Azure subscription and plan to create an Azure Container Registry named ContReg1.
> 
> You must ensure that container images pushed to and pulled from ContReg1 are cryptographically signed and that only trusted images are allowed.
> 
> What configuration should you apply to ContReg1 to meet this requirement?
> 
> Enable encryption by using a customer-managed key.
> 
> Create a connected registry.
> 
> Add a token.
> 

> [!IMPORTANT]
> **🎯 Core Platform Rule & Architectural Boundary:**
> To ensure container images pushed to and pulled from an Azure Container Registry are cryptographically signed and verified for provenance, you must **Enable Content Trust** (powered by the Docker Notary framework).

> [!WARNING]
> **⚠️ The Candidate Trap / Skimming Casualties:**
> Selecting Customer-Managed Keys (CMK) or Connected Registry. CMK encrypts data at rest; Content Trust signs and verifies image tags.

**Key AZ-104 Takeaway:** `Cryptographic image signing in ACR is achieved by enabling **Content Trust**.`

<details>
<summary>🔍 Technical Explanation & Microsoft Learn Context</summary>

Enable content trust is the correct answer here. To ensure that you can push and pull signed container images in ContReg1, you need to enable content trust. Content trust ensures that the integrity of the images is maintained by verifying that the images are signed and have not been tampered with. This allows only trusted and signed images to be pushed and pulled from the registry.

Enable encryption by using a customer-managed key is incorrect because encryption protects data at rest but does not address image signing.

Create a connected registry is incorrect because connected registries are used for geo-replication and scaling deployments but do not address signed images.

Add a token is incorrect because tokens are used to manage authentication for accessing the registry, not for image signing.



Reference(s):

https://learn.microsoft.com/en-us/azure/container-registry/container-registry-content-trust

https://learn.microsoft.com/en-us/azure/container-registry/container-registry-tasks-overview

Domain
Deploy and manage Azure compute resources
</details>

---

#### [Exam #3 - Q29] App Service Native Backup Storage Architecture

- **Domain:** `Implement and manage storage` | **Pillar Category:** `App Service`

**Scenario Context:**
> You have an Azure App Service named AppService01 that includes two folders: LogsFolder and TempFolder.
> 
> You must configure a daily backup of AppService01, but ensure that TempFolder is excluded from the backup process.
> 
> What should you create first to meet this requirement?
> 
> Correct answer
> An Azure Storage account
> 
> A Backup vault
> 
> A Recovery Services vault

> [!IMPORTANT]
> **🎯 Core Platform Rule & Architectural Boundary:**
> Azure App Service native backup requires an **Azure Storage account** (General-Purpose v2) with a blob container and SAS URL to store backup archives. It does NOT use a Recovery Services Vault or Azure Backup Vault.

> [!WARNING]
> **⚠️ The Candidate Trap / Skimming Casualties:**
> Instinctively selecting Recovery Services Vault or Backup Vault. App Service backups write `.zip` snapshots directly to an Azure Storage blob container.

**Key AZ-104 Takeaway:** `App Service native backups require an **Azure Storage account**, NOT a backup vault.`

<details>
<summary>🔍 Technical Explanation & Microsoft Learn Context</summary>

An Azure Storage account is the correct answer because Azure App Service backups require an Azure Storage account to store the backup data. When configuring the backup, you can specify which files and folders to include or exclude, allowing you to exclude TempFolder from the backup of WebApp1.



A Backup vault is incorrect because App Service backups do not use Backup vaults. They rely on Azure Storage accounts.



A Recovery Services vault is incorrect because Recovery Services vaults are used for Azure Backup and Azure Site Recovery, not for App Service backups.



A resource group is incorrect because, while required for organizing resources, it is not specifically needed to configure backups for App Service.



Reference(s):

https://learn.microsoft.com/en-us/azure/app-service/manage-backup

Domain
Implement and manage storage
</details>

---

#### [Exam #3 - Q30] App Service Backup Directory Exclusion via _backup.filter

- **Domain:** `Implement and manage storage` | **Pillar Category:** `App Service`

**Scenario Context:**
> You have an Azure App Service named AppService01 that includes two folders: LogsFolder and TempFolder.
> 
> You must configure a daily backup of AppService01, but ensure that TempFolder is excluded from the backup process.
> 
> What should you use to exclude TempFolder?
> 
> Correct answer
> A _backup.filter file
> 
> A backup policy
> 
> A lock

> [!IMPORTANT]
> **🎯 Core Platform Rule & Architectural Boundary:**
> To exclude specific directories or files (e.g. `TempFolder`) from an Azure App Service native backup, create a **`_backup.filter`** text file placed in the web app root directory (`D:\home\site\wwwroot\`). Each line in this file specifies a path to skip during backup.

> [!WARNING]
> **⚠️ The Candidate Trap / Skimming Casualties:**
> Attempting to configure exclusions in the Azure portal backup GUI (no such GUI option exists) or application settings.

**Key AZ-104 Takeaway:** `Exclude directories from App Service backups by creating a **`_backup.filter`** file in the web app root.`

<details>
<summary>🔍 Technical Explanation & Microsoft Learn Context</summary>

A _backup.filter file is the correct answer because, in Azure App Service, you can exclude specific files or directories from a backup by creating a _backup.filter file in the root directory of the app. This file allows you to specify any files or directories that should be excluded from the backup, such as TempFolder.






A backup policy is incorrect because Azure App Service does not use backup policies to exclude specific directories. It relies on the _backup.filter file.



A lock is incorrect because locks are used to prevent accidental modification or deletion of resources, not to control backup contents.



A WebJob is incorrect because WebJobs are used to run background tasks in Azure App Service, not to manage backup configurations or exclusions.



Reference(s):

https://learn.microsoft.com/en-us/azure/app-service/manage-backup

Domain
Implement and manage storage
</details>

---

#### [Exam #3 - Q34] Persistent File Storage for Azure Container Instances (ACI)

- **Domain:** `Implement and manage storage` | **Pillar Category:** `ACI`

**Scenario Context:**
> You manage an Azure subscription that contains an existing Azure Storage account.
> 
> You plan to deploy an Azure Container Instance named sqlcontainer01, which runs a Docker image named mssqlimage01. The image includes a Microsoft SQL Server instance that requires persistent data storage beyond the lifecycle of the container.
> 
> You must configure a storage solution that ensures the SQL Server data remains available even if sqlcontainer01 is restarted or redeployed.
> 
> Which Azure storage service should you use to provide persistent storage for sqlcontainer01?
> 
> Azure Queue storage
> 
> Azure Blob storage
> 

> [!IMPORTANT]
> **🎯 Core Platform Rule & Architectural Boundary:**
> Azure Container Instances (ACI) supports mounting persistent external volumes exclusively via **Azure Files (SMB/NFS)**. ACI cannot mount Azure Blob, Table, or Queue storage as a native POSIX/Windows directory volume.

> [!WARNING]
> **⚠️ The Candidate Trap / Skimming Casualties:**
> Selecting Azure Blob Storage because it is common for unstructured data. ACI does NOT support mounting blob containers as filesystem volumes natively.

**Key AZ-104 Takeaway:** `ACI mounts persistent volumes using **Azure Files** (SMB).`

<details>
<summary>🔍 Technical Explanation & Microsoft Learn Context</summary>

Azure Files is the correct answer because it provides a fully managed SMB file share that can be mounted by Azure container instances as persistent storage. This is essential for scenarios like running Microsoft SQL Server in a container, where data needs to persist across container restarts. However, it is important to note that volume mounting, including Azure Files, is currently only supported for Linux-based Azure container instances. Therefore, this solution assumes that mssqlimage01 is a Linux container image running SQL Server for Linux (which is fully supported).



Azure Queue storage is incorrect because it is designed for messaging between application components and does not provide file system-based persistent storage.



Azure Blob storage is incorrect because it is used for storing unstructured object data and cannot be mounted as a file system by container instances.

Azure Table storage is incorrect because it is a NoSQL key-value store intended for structured data and not suitable for use as a mounted persistent file system.



Reference(s):

https://learn.microsoft.com/en-us/azure/container-instances/container-instances-volume-azure-files

https://learn.microsoft.com/en-us/azure/storage/files/storage-files-introduction

Domain
Implement and manage storage
</details>

---

#### [Exam #3 - Q68] VMSS Software Bootstrapping via ARM Template & DSC

- **Domain:** `Deploy and manage Azure compute resources` | **Pillar Category:** `VMSS`

**Scenario Context:**
> You plan to deploy multiple Azure virtual machines running Windows Server 2022 as part of a virtual machine scale set by using an Azure Resource Manager template.
> 
> You must ensure that NGINX is installed and available on all virtual machines after the deployment completes.
> 
> Which two options should you use?
> 
> Your selection is correct
> a Desired State Configuration (DSC) extension
> 
> Azure Application Insights
> 
> Correct selection

> [!IMPORTANT]
> **🎯 Core Platform Rule & Architectural Boundary:**
> To ensure NGINX is automatically installed on all Windows Server 2022 VMs in a Virtual Machine Scale Set post-ARM deployment, configure a **Desired State Configuration (DSC) extension** and upload/publish the configuration package using PowerShell cmdlet **`Publish-AzVMDscConfiguration`**.

> [!WARNING]
> **⚠️ The Candidate Trap / Skimming Casualties:**
> Confusing DSC with Custom Script Extensions or guessing non-existent packaging cmdlets. `Publish-AzVMDscConfiguration` packages DSC scripts into `.zip`, uploads to storage, and generates the SAS URL for VMSS deployment.

**Key AZ-104 Takeaway:** `Publish DSC configuration packages to Azure Storage using **`Publish-AzVMDscConfiguration`**.`

<details>
<summary>🔍 Technical Explanation & Microsoft Learn Context</summary>

a Desired State Configuration (DSC) extension is the correct answer because the DSC extension allows you to define a desired state configuration for virtual machines in a scale set. This configuration can include installing and configuring software like NGINX on all virtual machines automatically after deployment.



the Publish-AzVMDscConfiguration cmdlet is also correct because this cmdlet is used to upload and publish a DSC configuration script to an Azure storage account. This script can then be used by the DSC extension to ensure NGINX is installed and configured on the virtual machines in the scale set.



Azure Application Insights is incorrect because Application Insights is a monitoring service used to track application performance and detect issues. It does not install or configure software like NGINX on virtual machines.



the New-AzConfigurationAssignment cmdlet is incorrect because this cmdlet is used to assign configurations in Azure Policy for governance, not for installing or configuring software on virtual machines.



Reference(s):

https://learn.microsoft.com/en-us/azure/virtual-machines/extensions/dsc-overview

https://learn.microsoft.com/en-us/powershell/module/az.compute/publish-azvmdscconfiguration?view=azps-13.0.0

https://learn.microsoft.com/en-us/azure/azure-monitor/app/app-insights-overview

https://learn.microsoft.com/en-us/powershell/module/az.maintenance/new-azconfigurationassignment?view=azps-13.0.0

Domain
Deploy and manage Azure compute resources
</details>

---

#### [Exam #3 - Q77] App Service Plan Zone Redundancy Tier Requirements

- **Domain:** `Deploy and manage Azure compute resources` | **Pillar Category:** `App Service`

**Scenario Context:**
> You have an Azure subscription that contains the following App Service plans:
> 
> ASP1 runs on Linux and uses the Basic B1 pricing tier.
> 
> ASP2 runs on Windows and uses the Standard S1 pricing tier.
> 
> ASP3 runs on Linux and uses the Premium v3 pricing tier.
> 
> You plan to create an additional App Service plan with these settings:
> 
> Name: ASP4
> 

> [!IMPORTANT]
> **🎯 Core Platform Rule & Architectural Boundary:**
> Azure App Service Zone Redundancy is supported **ONLY on Premium v2 and Premium v3 pricing tiers** (and requires a minimum instance count of 3). Basic (B1) and Standard (S1) tiers DO NOT support zone redundancy. In the exam question, ASP4 (Premium v3 Windows) is the valid eligible choice.

> [!WARNING]
> **⚠️ The Candidate Trap / Skimming Casualties:**
> Assuming Standard S1 supports zone redundancy. Standard S1 supports multi-instance scale-out, but NOT Availability Zone redundancy!

**Key AZ-104 Takeaway:** `App Service Zone Redundancy is restricted to **Premium v2 and Premium v3** (min 3 instances).`

<details>
<summary>🔍 Technical Explanation & Microsoft Learn Context</summary>

ASP4 only is the correct answer here. Azure App Service supports zone redundancy only on the Premium v2 and Premium v3 pricing tiers. This makes ASP3 and ASP4 eligible, since both are using the Premium v3 tier.

But since the correct combination (ASP3 and ASP4 only) is not available among the answer choices, we need to select the best possible correct option from the list.

Among the choices provided:

ASP4 only is the most accurate, because while it omits ASP3, it is the only option that exclusively lists a supported plan.

Therefore, ASP4 only is the best and most appropriate answer based on the available options.

Reference(s.):

https://learn.microsoft.com/en-us/azure/reliability/reliability-app-service?pivots=free-shared-basic#regions-supported

https://learn.microsoft.com/en-us/azure/app-service/overview-hosting-plans#premiumv3-pricing-tier

Domain
Deploy and manage Azure compute resources
</details>

---

#### [Exam #4 - Q86] App Service Backup Retention 0 Days = Indefinite Retention

- **Domain:** `Monitor and maintain Azure resources` | **Pillar Category:** `App Service`

**Scenario Context:**
> You manage two Azure App Service apps named App1 and App2. Each app contains:
> 
> A production deployment slot
> 
> A test deployment slot
> 
> The backup settings for the production slots are configured as follows:
> 
> App1
> 
> Backup frequency: Every 1 day
> 

> [!IMPORTANT]
> **🎯 Core Platform Rule & Architectural Boundary:**
> In Azure App Service backups, setting **Retention period: 0 days** DOES NOT mean zero backups are kept! In Azure App Service, a retention period of **0 days means backups are retained INDEFINITELY** (never automatically deleted). With daily backups starting January 6, on January 15 App1 will have multiple backups stored. Statement: "App1 will have only one backup" is **False**.

> [!WARNING]
> **⚠️ The Candidate Trap / Skimming Casualties:**
> Interpreting "0 days retention" as "delete immediately after 0 days". In Azure App Service, 0 = unlimited/indefinite retention!

**Key AZ-104 Takeaway:** `App Service backup retention of **0 days means backups are retained indefinitely**.`

<details>
<summary>🔍 Technical Explanation & Microsoft Learn Context</summary>

False is the correct answer because the backup configuration for App1 specifies a retention period of 0 days with “Keep at least one backup” set to Yes. In Azure App Service, setting the retention to 0 means backups are retained indefinitely unless manually deleted. Additionally, the “keep at least one backup” option ensures that even if retention policies are applied, at least one backup is preserved.

Since App1 is backed up daily starting from January 6, 2024, by January 15, 2024, there would be multiple backups retained unless manually removed. Therefore, App1 would not have only one backup in storage on that date.



Reference(s):

https://learn.microsoft.com/en-us/azure/app-service/manage-backup

https://learn.microsoft.com/en-us/cli/azure/webapp/config/backup?view=azure-cli-latest

Domain
Monitor and maintain Azure resources
</details>

---

#### [Exam #4 - Q87] App Service Backup Slot Isolation (Staging vs Production)

- **Domain:** `Monitor and maintain Azure resources` | **Pillar Category:** `App Service`

**Scenario Context:**
> You manage two Azure App Service apps named App1 and App2. Each app contains:
> 
> A production deployment slot
> 
> A test deployment slot
> 
> The backup settings for the production slots are configured as follows:
> 
> App1
> 
> Backup frequency: Every 1 day
> 

> [!IMPORTANT]
> **🎯 Core Platform Rule & Architectural Boundary:**
> Azure App Service backups configured on the production slot **DO NOT back up deployment slots (test/staging slots)**! Backup configurations are per-slot. If no backup was explicitly configured on the `App2-test` slot, no backup exists for it. Statement: "You can access the backup of App2 test slot" is **False**.

> [!WARNING]
> **⚠️ The Candidate Trap / Skimming Casualties:**
> Assuming that backing up an App Service backs up all its deployment slots. Slots are isolated; backups apply only to the configured slot.

**Key AZ-104 Takeaway:** `App Service backups apply strictly to the specific slot where configured; deployment slots are NOT backed up automatically.`

<details>
<summary>🔍 Technical Explanation & Microsoft Learn Context</summary>

False is the correct answer because the backup configuration applies only to the production slot of App2, not the test slot. The table provided shows backup settings for the production slots of App1 and App2, and there is no mention of backups being configured for the test slot of App2.

Since Azure App Service does not automatically back up deployment slots other than the production slot unless explicitly configured, no backup of the App2 test slot from January 15, 2024 would exist by February 6, 2024.



Reference(s):

https://learn.microsoft.com/en-us/azure/app-service/manage-backup

https://learn.microsoft.com/en-us/azure/app-service/deploy-staging-slots

Domain
Monitor and maintain Azure resources
</details>

---

#### [Exam #4 - Q89] PowerShell Cmdlet for Subscription-Level ARM Deployments

- **Domain:** `Deploy and manage Azure compute resources` | **Pillar Category:** `ARM / Bicep`

**Scenario Context:**
> You are creating an Azure Resource Manager (ARM) template (shown below) that performs the following actions:
> 
> Creates a new resource group.
> 
> Deploys an Azure Storage account into that resource group by using a nested deployment.
> 
> {
>   "$schema": "https://schema.management.azure.com/schemas/2023-04-01/deploymentTemplate.json#",
>   "contentVersion": "1.0.0.0",
>   "resources": [
>     {
>       "type": "Microsoft.Resources/resourceGroups",

> [!IMPORTANT]
> **🎯 Core Platform Rule & Architectural Boundary:**
> When an ARM template creates a new Resource Group (`Microsoft.Resources/resourceGroups`) and nests resources inside it, the deployment is scoped to the **Subscription level**. You must use **`New-AzDeployment`** (or `New-AzSubscriptionDeployment`). `New-AzResourceGroupDeployment` fails because it can only target pre-existing resource groups.

> [!WARNING]
> **⚠️ The Candidate Trap / Skimming Casualties:**
> Using `New-AzResourceGroupDeployment`. You cannot use a resource group deployment cmdlet when the template itself creates the resource group!

**Key AZ-104 Takeaway:** `Deploy templates that create Resource Groups using the subscription-level cmdlet **`New-AzDeployment`**.`

<details>
<summary>🔍 Technical Explanation & Microsoft Learn Context</summary>

New-AzDeployment is the correct cmdlet to use when your ARM template includes a nested deployment of a resource group, as shown in the image. This cmdlet allows you to deploy resources at the subscription level, which is necessary here because the template first creates a resource group (RG1) and then deploys a storage account into that group.

The nested deployment structure in the ARM template includes:

A Microsoft.Resources/resourceGroups resource to create the resource group.

A Microsoft.Resources/deployments resource that deploys the storage account into the newly created group using a nested template.

Since the deployment targets multiple scopes (subscription and resource group), you must use a subscription-level deployment cmdlet like New-AzDeployment.



New-AzResourceGroupDeployment is incorrect because it's used to deploy resources within an existing resource group. It cannot be used when your template includes the creation of a new resource group.



New-AzSubscriptionDeployment is an alias for New-AzDeployment, but the preferred cmdlet name is New-AzDeployment, which works consistently across all scopes in newer versions of the Az PowerShell module.



Reference(s):

https://learn.microsoft.com/en-us/powershell/module/az.resources/new-azdeployment

https://learn.microsoft.com/en-us/azure/azure-resource-manager/templates/deploy-to-subscription

Domain
Deploy and manage Azure compute resources
</details>

---

### Pillar 6: Monitoring, Diagnostics & Business Continuity (BCDR)

*Azure Monitor Network Insights for ExpressRoute topology, IIS log collection with AMA, Cost Management Budgets non-enforcing nature, Azure Site Recovery alphabetical subnet fallback, and Alert Rules vs Action Groups calculation.*

#### [Exam #3 - Q45] Azure Monitor Network Insights vs Network Watcher

- **Domain:** `Manage Azure identities and governance` | **Pillar Category:** `Network Insights`

**Scenario Context:**
> You have an Azure subscription that includes a virtual network named VNet1. VNet1 is connected to two separate on-premises datacenters by using two ExpressRoute circuits.
> 
> You need to build a dashboard that provides in-depth network metrics and a graphical view of the network topology.
> 
> Which Azure service should you use?
> 
> Azure Virtual Network Watcher
> 
> Correct answer
> Azure Monitor Network Insights
> 
> a Data Collection Rule (DCR)

> [!IMPORTANT]
> **🎯 Core Platform Rule & Architectural Boundary:**
> To create a centralized dashboard providing in-depth performance metrics and a comprehensive graphical network topology across ExpressRoute circuits, virtual WANs, and virtual networks, use **Azure Monitor Network Insights**.

> [!WARNING]
> **⚠️ The Candidate Trap / Skimming Casualties:**
> Selecting Network Watcher. Network Watcher provides tactical troubleshooting tools (IP Flow Verify, Next Hop, Packet Capture), but Azure Monitor Network Insights provides enterprise topology dashboards and ExpressRoute circuit telemetry.

**Key AZ-104 Takeaway:** `Use **Azure Monitor Network Insights** for topology maps and ExpressRoute circuit metrics.`

<details>
<summary>🔍 Technical Explanation & Microsoft Learn Context</summary>

Azure Monitor Network Insights is the correct answer here. Azure Monitor Network Insights provides a comprehensive view of your network’s health and performance. It includes detailed metrics, visualizations, and insights into the network topology, making it ideal for monitoring complex environments like the one described with multiple ExpressRoute circuits.



Azure Virtual Network Watcher is incorrect because, while it offers some monitoring and diagnostic tools for network resources, it does not provide an all-encompassing dashboard or a visual representation of network topology as effectively as Network Insights.



A Data Collection Rule (DCR) is incorrect because DCRs are primarily used to define data collection and ingestion rules for Azure Monitor. They do not provide a visual representation of network topology or a network-specific dashboard.



Log Analytics is incorrect because it is a tool for querying and analyzing logs. While you can use Log Analytics to query network data, it does not provide a pre-built dashboard or topology visualization as Network Insights does.



Reference(s):

https://learn.microsoft.com/en-us/azure/network-watcher/network-insights-overview

https://learn.microsoft.com/en-us/azure/network-watcher/network-insights-topology?toc=%2Fazure%2Fazure-monitor%2Ftoc.json&bc=%2Fazure%2Fazure-monitor%2Fbreadcrumb%2Ftoc.json

Domain
Manage Azure identities and governance
</details>

---

#### [Exam #3 - Q67] IIS Log Collection via Azure Monitor Agent (AMA)

- **Domain:** `Monitor and maintain Azure resources` | **Pillar Category:** `AMA / Logs`

**Scenario Context:**
> You have an Azure subscription that includes 10 virtual machines running Windows Server. Each VM hosts a website using IIS, and the Azure Monitor Agent is already installed on all machines.
> 
> Your objective is to collect IIS log files from each virtual machine and store them in a Log Analytics workspace.
> 
> What should you configure as the initial step?
> 
> a private endpoint
> 
> Correct answer
> Diagnostic settings
> 
> a data collection endpoint

> [!IMPORTANT]
> **🎯 Core Platform Rule & Architectural Boundary:**
> To collect IIS log files from Windows Server VMs running the Azure Monitor Agent (AMA) into a Log Analytics workspace, configure **Diagnostic settings** / **Data Collection Rules (DCR)** specifying IIS Logs as a data source.

> [!WARNING]
> **⚠️ The Candidate Trap / Skimming Casualties:**
> Looking for the legacy Microsoft Monitoring Agent (MMA) or Log Analytics VM extension. Modern log collection uses Diagnostic Settings / DCR with AMA.

**Key AZ-104 Takeaway:** `Collect IIS logs with Azure Monitor Agent via **Diagnostic settings / Data Collection Rules**.`

<details>
<summary>🔍 Technical Explanation & Microsoft Learn Context</summary>

Diagnostic settings is the correct answer because Diagnostic settings in Azure allow you to specify which logs and metrics should be collected from your virtual machines and where they should be sent, such as a Log Analytics workspace. To collect IIS logs from each virtual machine and store them in a Log Analytics workspace, you must configure Diagnostic settings on each virtual machine to enable and route IIS log data appropriately.



a private endpoint is incorrect because private endpoints are used to provide private access to Azure services via a private IP address, which is unrelated to configuring IIS log collection.



a data collection endpoint is incorrect because a Data Collection Endpoint (DCE) is only needed if Azure Monitor Private Links are in use, which is not specified in this scenario.



VM insights is incorrect because VM insights focuses on performance monitoring and dependency mapping for virtual machines. It does not handle IIS log collection and routing to a Log Analytics workspace.



an Azure Monitor Private Link Scope (AMPLS) is incorrect because AMPLS enables private access to Azure Monitor resources using Private Links. It is not a requirement for IIS log collection in this context.



Reference(s):

https://learn.microsoft.com/en-us/azure/azure-monitor/essentials/diagnostic-settings

https://learn.microsoft.com/en-us/azure/azure-monitor/agents/data-collection-iis

Domain
Monitor and maintain Azure resources
</details>

---

#### [Exam #3 - Q74] Azure Cost Management Budgets Enforcement Reality

- **Domain:** `Monitor and maintain Azure resources` | **Pillar Category:** `Cost Budgets`

**Scenario Context:**
> You have a pay-as-you-go Azure subscription with the following virtual machines:
> 
> VM1 in resource group RG1, costing 20 euros per day
> 
> VM2 in resource group RG2, costing 30 euros per day
> 
> You create the budget shown in the following exhibit.
> 
> 
> 
> 
> 

> [!IMPORTANT]
> **🎯 Core Platform Rule & Architectural Boundary:**
> Azure Budgets are **monitoring, reporting, and alerting tools ONLY**! Reaching or exceeding 100% of a budget limit sends notifications via Action Groups; **it NEVER automatically stops, deallocates, or restricts Azure virtual machines**! VM1 and VM2 continue running.

> [!WARNING]
> **⚠️ The Candidate Trap / Skimming Casualties:**
> Believing budgets enforce spending caps by shutting down resources. Unless you configure an explicit Automation Runbook in the Action Group, Azure will NEVER shut down your VMs when a budget is exceeded!

**Key AZ-104 Takeaway:** `Azure Budgets **ALERT only**; they do NOT stop or deallocate resources.`

<details>
<summary>🔍 Technical Explanation & Microsoft Learn Context</summary>

VM1 and VM2 continue running is the correct answer here. Azure budgets are a monitoring and alerting tool only. They do not enforce or take automatic action such as shutting down resources. In the case study:

Budget1 is scoped to Resource Group RG1, which contains VM1.

VM2, which is in RG2, is not within the scope of the budget and is therefore not tracked or managed by this budget.

Even when the budget is fully consumed (100%), the configured action groups (AG1, AG2, AG3) only send notifications (via Email, SMS, or Azure app), but do not stop or deallocate any virtual machines.

Therefore, when both VM1 and VM2 reach their maximum cost, they continue to run, and no automatic shutdown occurs.


Reference(s.):

https://learn.microsoft.com/en-us/azure/cost-management-billing/costs/tutorial-acm-create-budgets

https://learn.microsoft.com/en-us/azure/cost-management-billing/manage/cost-management-budget-scenario

https://learn.microsoft.com/en-us/azure/cost-management-billing/costs/cost-mgt-alerts-monitor-usage-spending

Domain
Monitor and maintain Azure resources
</details>

---

#### [Exam #3 - Q88] Azure Site Recovery (ASR) Test Failover Subnet Fallback Logic

- **Domain:** `Implement and manage storage` | **Pillar Category:** `ASR / BCDR`

**Scenario Context:**
> You have an Azure subscription that contains the following resources:
> 
> 
> You configure Azure Site Recovery to replicate VM1 from East US to West US.
> 
> You then initiate a test failover and choose VNET2 as the destination virtual network.
> 
> After the test failover completes, to which subnet in VNET2 will the test instance of VM1 be connected?
> 
> RecoverySubnetB
> 
> Correct answer

> [!IMPORTANT]
> **🎯 Core Platform Rule & Architectural Boundary:**
> During an Azure Site Recovery (ASR) test failover, ASR attempts to connect the test virtual machine to a subnet in the target VNet (`VNET2`) with the **exact same name** as the source subnet (`Subnet2`).

**THE GOLDEN FALLBACK RULE:**
If no matching subnet name exists in the target VNet, **ASR automatically connects the test VM to the FIRST SUBNET IN ALPHABETICAL ORDER**!
- Target VNet subnets: `DemoSubnet1`, `RecoverySubnetB`, `SubnetA`.
- Alphabetical order: `DemoSubnet1` (D) comes before `RecoverySubnetB` (R) and `SubnetA` (S).
- Result: The test VM connects to **`DemoSubnet1`**!

> [!WARNING]
> **⚠️ The Candidate Trap / Skimming Casualties:**
> Candidates guess `SubnetA` (thinking "Subnet" is closest to "Subnet2") or `RecoverySubnetB` (thinking "Recovery" is a reserved name). ASR uses strict **alphabetical sorting** on target subnet names!

**Key AZ-104 Takeaway:** `ASR Test Failover Subnet Fallback = **First subnet in alphabetical order**.`

<details>
<summary>🔍 Technical Explanation & Microsoft Learn Context</summary>

DemoSubnet1 is the correct answer because when performing a test failover in Azure Site Recovery and no matching subnet name exists in the target virtual network (VNET2), the test virtual machine is automatically connected to the first subnet in alphabetical order. In this case, the source subnet is Subnet2, which does not exist in VNET2. Among the available subnets in VNET2—DemoSubnet1, RecoverySubnetA, RecoverySubnetB, and TestSubnet1—the one that comes first alphabetically is DemoSubnet1, so the test VM is connected there.

RecoverySubnetA is incorrect because although it contains “Recovery” in the name, it comes after DemoSubnet1 alphabetically.



RecoverySubnetB is incorrect because it is not the first subnet in alphabetical order and does not match the source subnet name.



TestSubnet1 is incorrect because ASR does not prioritize subnets based on naming conventions like “Test”. It only looks for an exact match or falls back to the first subnet in alphabetical order.



Reference(s):

https://learn.microsoft.com/en-us/azure/site-recovery/azure-to-azure-network-mapping#specify-a-subnet

Domain
Implement and manage storage
</USER_REQUEST>
<ADDITIONAL_METADATA>
The current local time is: 2026-11-22T20:50:32+03:00.
</ADDITIONAL_METADATA>
</details>

---

#### [Exam #4 - Q84] Azure Monitor Alert Rules Calculation

- **Domain:** `Monitor and maintain Azure resources` | **Pillar Category:** `Alert Rules`

**Scenario Context:**
> You have an Azure subscription that includes an Azure Storage account named storage1.
> 
> The subscription has the following users and group memberships:
> 
> User1 is a member of Group1.
> 
> User2 is a member of Group2.
> 
> User3 is a member of Group1.
> 
> You plan to monitor storage1 and configure email notifications for specific monitoring signals.
> 

> [!IMPORTANT]
> **🎯 Core Platform Rule & Architectural Boundary:**
> Alert rules are defined by unique combinations of signal type (Metric vs Activity Log) and condition criteria. Monitoring 4 distinct signals (Ingress, Egress, Delete storage account, Restore blob ranges) strictly requires **4 Alert rules**.

> [!WARNING]
> **⚠️ The Candidate Trap / Skimming Casualties:**
> Confusing the number of alert rules with the number of action groups. Even if rules share action groups, each distinct monitoring signal requires its own alert rule.

**Key AZ-104 Takeaway:** `Each distinct monitoring signal and condition requires its own **Alert rule** (4 signals = 4 rules).`

<details>
<summary>🔍 Technical Explanation & Microsoft Learn Context</summary>

4 is correct. Four alert rules are required because alert rules are based on unique combinations of signal type (Metric vs. Activity log) and conditions.

Here we have 4 different signals, so each rule will monitor a distinct event.



Reference(s):

https://learn.microsoft.com/en-us/azure/azure-monitor/alerts/alerts-overview

https://learn.microsoft.com/en-us/azure/azure-monitor/alerts/action-groups

Domain
Monitor and maintain Azure resources
</details>

---
