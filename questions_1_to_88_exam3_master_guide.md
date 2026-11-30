# AZ-104 Master Guide: Questions 1 to 88 Comprehensive Breakdown

> **Exam Review Series:** Shireen Khan AZ-104 Practice Test #3 (Complete 88 Questions)
> **Target:** Microsoft Certified: Azure Administrator Associate (AZ-104)
> **Candidate Performance Analysis:** 75% Score (66/88 Correct, 22 Incorrect). 91% Networking, 81% Compute, 67% Identity, 67% Storage, 57% Monitoring.
> **Pedagogical Structure:** Full breakdown of all 88 questions grouped logically by domain & architectural theme, expanding on missed traps, lucky guesses, and advanced Azure platform mechanics.

## Executive Scorecard & Domain Breakdown

| Domain | Exam Questions | Correct | Missed | Score % | Performance Status |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **Implement & Manage Virtual Networking** | 23 | 21 | 2 | **91%** | 🟢 Mastered |
| **Deploy & Manage Azure Compute Resources** | 16 | 13 | 3 | **81%** | 🟢 Solid Passing |
| **Manage Azure Identities & Governance** | 18 | 12 | 6 | **67%** | 🟡 Needs Review |
| **Implement & Manage Storage** | 24 | 16 | 8 | **67%** | 🟡 High-Yield Focus |
| **Monitor & Maintain Azure Resources** | 7 | 4 | 3 | **57%** | 🔴 Critical Gap |
| **TOTAL OVERALL** | **88** | **66** | **22** | **75%** | ⚠️ Passing is 80% (700/1000) |

---

## Table of Contents

- [Module 1: Microsoft Entra ID Governance, Roles & Access Control](#mod1)
- [Module 2: Azure Policy & Management Scope Architecture](#mod2)
- [Module 3: Azure Storage Architecture, Security & Lifecycle Management](#mod3)
- [Module 4: Azure Compute — Virtual Machines, Scale Sets (VMSS) & Proximity Placement](#mod4)
- [Module 5: Containers & Serverless — ACR, ACI, Container Apps & App Service](#mod5)
- [Module 6: Virtual Networking, Peering, DNS & Azure Bastion](#mod6)
- [Module 7: Azure Monitoring, Troubleshooting & BCDR (Site Recovery & Vaults)](#mod7)

---

<a id="mod1"></a>
## Module 1: Microsoft Entra ID Governance, Roles & Access Control

*Administrative role permissions for SSPR, supported SSPR vs group-based licensing group types, custom RBAC assignableScopes and notActions syntax, static IP allocation permissions on NICs, and resource lock constraints during cross-resource moves.*

### Q16: SSPR Configuration Administrative Roles

- **Status:** ❌ **Missed in Attempt 1** | **Domain:** `Manage Azure identities and governance`
- **Outcome Verdict:** AdminA and AdminB only is correct because in order to configure Self-Service Password Reset (SSPR) in Microsoft Entra, a user must have at least the Authentication Policy Administrator role. In this case, AdminA is the user with the Global Administrator role and AdminA has Authentication Policy Admin role which grant them the necessary permissions to configure SSPR.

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
> AdminB only
> 
> AdminC only

> [!IMPORTANT]
> **🎯 Core Engineering Rule & Boundary:**
> Configuring tenant-wide Self-Service Password Reset (SSPR) requires at least **Global Administrator** or **Authentication Policy Administrator**. Other roles (Authentication Administrator, Privileged Authentication Administrator, Security Administrator) can reset passwords for certain users, but CANNOT configure tenant-wide SSPR properties.

> [!WARNING]
> **⚠️ The Trap & Mental Model Flaw:**
> Candidates confuse who can reset user passwords with who can *configure tenant-wide SSPR*. Authentication Admins can reset non-admin passwords, but they cannot toggle SSPR on/off or configure authentication methods for the directory.

**Key AZ-104 Takeaway:** `Tenant SSPR Configuration = **Global Admin** OR **Authentication Policy Admin** ONLY.`

<details>
<summary>🔍 <strong>Deep-Dive Technical Explanation & MS Learn Context</strong></summary>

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

### Q17: SSPR Target Group Support Boundaries

- **Status:** ❌ **Missed in Attempt 1** | **Domain:** `Manage Azure identities and governance`
- **Outcome Verdict:** SecGroup or M365Group only is the correct answer because Self-Service Password Reset (SSPR) can be enabled for security groups and Microsoft 365 groups. SecGroup is a Security group, and M365Group is a Microsoft 365 group, both of which are supported for SSPR.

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
> SecGroup only
> 
> M365Group only

> [!IMPORTANT]
> **🎯 Core Engineering Rule & Boundary:**
> When scoping Self-Service Password Reset (SSPR) to a subset of users, it can be assigned to **Security groups** and **Microsoft 365 groups** (where `securityEnabled=true`). Mail-enabled security groups and distribution lists are strictly NOT supported.

> [!WARNING]
> **⚠️ The Trap & Mental Model Flaw:**
> Group-based licensing supports mail-enabled security groups, but SSPR does NOT! Do not mix up the group support matrices.

**Key AZ-104 Takeaway:** `SSPR Scoping: Security Groups & M365 Groups YES. Mail-enabled Security Groups NO.`

<details>
<summary>🔍 <strong>Deep-Dive Technical Explanation & MS Learn Context</strong></summary>

SecGroup or M365Group only is the correct answer because Self-Service Password Reset (SSPR) can be enabled for security groups and Microsoft 365 groups. SecGroup is a Security group, and M365Group is a Microsoft 365 group, both of which are supported for SSPR.


MailSecGrou is a Mail-enabled security group, which does not support SSPR.



Reference(s):

https://learn.microsoft.com/en-us/entra/identity/authentication/concept-sspr-howitworks

https://learn.microsoft.com/en-us/entra/identity/authentication/tutorial-enable-sspr#enable-self-service-password-reset

Domain
Manage Azure identities and governance
</details>

---

### Q50: Group-Based Licensing Supported Group Types

- **Status:** ✅ **Correct** | **Domain:** `Manage Azure identities and governance`
- **Outcome Verdict:** Group1, Group2, and Group3 only is correct because group-based licensing in Microsoft Entra ID supports security groups (including mail-enabled security groups) and Microsoft 365 groups that have securityEnabled=TRUE.

**Scenario Context:**
> You have a Microsoft Entra tenant that contains the groups listed below, each with a specific group type and security setting.
> 
> Group1 - Security group (Security enabled: Yes)
> 
> Group2 - Mail-enabled security group (Security enabled: Yes)
> 
> Group3 - Microsoft 365 group (Security enabled: Yes)
> 
> Group4 - Microsoft 365 group (Security enabled: No)
> 
> You purchase Microsoft Entra ID P2 licenses and want to assign the licenses by using group-based licensing.
> 
> To which groups can you assign a license?
> 
> Group1 only

> [!IMPORTANT]
> **🎯 Core Engineering Rule & Boundary:**
> Group-based licensing in Microsoft Entra ID supports: (1) **Security groups**, (2) **Mail-enabled security groups**, and (3) **Microsoft 365 groups** (with `securityEnabled=true`). Direct membership and dynamic membership groups are both supported.

> [!WARNING]
> **⚠️ The Trap & Mental Model Flaw:**
> Candidates assume mail-enabled groups cannot hold licenses. Mail-enabled security groups CAN hold licenses, unlike distribution groups or mail-enabled groups in SSPR.

**Key AZ-104 Takeaway:** `Group Licensing supports all 3 security-enabled group types: Security, Mail-Enabled Security, and M365.`

<details>
<summary>🔍 <strong>Deep-Dive Technical Explanation & MS Learn Context</strong></summary>

Group1, Group2, and Group3 only is correct because group-based licensing in Microsoft Entra ID supports security groups (including mail-enabled security groups) and Microsoft 365 groups that have securityEnabled=TRUE.

Group1 is a security group with security enabled, so it can be used.

Group2 is a mail-enabled security group, which is still a type of security group, and Microsoft documentation confirms that it is supported for license assignment.

Group3 is a Microsoft 365 group with security enabled, so it also qualifies.

Group1 only is incorrect because Group3 (a security-enabled Microsoft 365 group) and Group2 (a mail-enabled security group) are also supported.

Group1 and Group3 only is incorrect because Group2 is also eligible for license assignment, as mail-enabled security groups are supported.

Group3 and Group4 only is incorrect because Group4 is a Microsoft 365 group with security disabled, making it ineligible.

Group1, Group2, Group3, and Group4 is incorrect because Group4 is security-disabled and cannot be used for license assignment.



Reference(s):

https://learn.microsoft.com/en-us/microsoft-365/admin/manage/manage-group-licenses?view=o365-worldwide

https://learn.microsoft.com/en-us/microsoft-365/admin/create-groups/compare-groups?view=o365-worldwide

Domain
Manage Azure identities and governance
</details>

---

### Q51: Custom RBAC Role Actions vs notActions Overrides (NIC Edit)

- **Status:** ✅ **Correct** | **Domain:** `Manage Azure identities and governance`
- **Outcome Verdict:** False is the correct answer here. The custom role "Role1" includes various permissions under the "actions" section, but the "notActions" section explicitly denies permissions related to Microsoft.Authorization/*/Delete, Microsoft.Authorization/*/Write, and Microsoft.Authorization/elevateAccess/Action. These restricted permissions prevent users assigned with "Role1" from performing role assignments or modifications, including the ability to assign "Role1" to other users.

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
>         "actions": [
>           "Microsoft.Resources/subscriptions/resourceGroups/resources/read",
>           "Microsoft.Resources/subscriptions/resourceGroups/read",

> [!IMPORTANT]
> **🎯 Core Engineering Rule & Boundary:**
> In an Azure custom role, `notActions` acts as a subtractive filter against `actions`. If `actions` includes `*` or `Microsoft.Compute/*` but `notActions` includes `Microsoft.Network/*`, any attempt to modify a network interface (`Microsoft.Network/networkInterfaces/write`) is explicitly denied.

> [!WARNING]
> **⚠️ The Trap & Mental Model Flaw:**
> Candidates assume `*` in actions overrides notActions. `notActions` ALWAYS wins when subtracting from actions.

**Key AZ-104 Takeaway:** ``notActions` explicitly subtracts matching permissions from `actions`.`

<details>
<summary>🔍 <strong>Deep-Dive Technical Explanation & MS Learn Context</strong></summary>

False is the correct answer here. The custom role "Role1" includes various permissions under the "actions" section, but the "notActions" section explicitly denies permissions related to Microsoft.Authorization/*/Delete, Microsoft.Authorization/*/Write, and Microsoft.Authorization/elevateAccess/Action. These restricted permissions prevent users assigned with "Role1" from performing role assignments or modifications, including the ability to assign "Role1" to other users.



Reference(s):

https://learn.microsoft.com/en-us/azure/role-based-access-control/built-in-roles

Domain
Manage Azure identities and governance
</details>

---

### Q52: Custom RBAC Role Power Management Rights

- **Status:** ✅ **Correct** | **Domain:** `Manage Azure identities and governance`
- **Outcome Verdict:** True is the correct answer here.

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
>         "actions": [
>           "Microsoft.Resources/subscriptions/resourceGroups/resources/read",
>           "Microsoft.Resources/subscriptions/resourceGroups/read",

> [!IMPORTANT]
> **🎯 Core Engineering Rule & Boundary:**
> A role containing `Microsoft.Compute/virtualMachines/*` in `actions` grants full control over VM compute lifecycle, including `start`, `restart`, `powerOff`, and `deallocate`.

> [!WARNING]
> **⚠️ The Trap & Mental Model Flaw:**
> Restarting a VM does not require network permissions, so `Microsoft.Network/*` in notActions does not block restarting.

**Key AZ-104 Takeaway:** ``Microsoft.Compute/virtualMachines/*` allows starting and restarting virtual machines.`

<details>
<summary>🔍 <strong>Deep-Dive Technical Explanation & MS Learn Context</strong></summary>

True is the correct answer here.



Although Microsoft.Compute/virtualMachines/* alone is not always sufficient to deploy a new virtual machine, Role1 includes all the additional permissions required to create a VM and its associated resources.

The role grants the following key permissions:

Microsoft.Compute/virtualMachines/* – Allows all operations on virtual machines, including creating (write), updating, deleting, starting, stopping, restarting, and deallocating VMs.

Microsoft.Compute/disks/* – Allows creation and management of managed disks required by the VM.

Microsoft.Network/networkInterfaces/* – Allows creation and management of network interfaces.

Microsoft.Network/virtualNetworks/subnets/join/action – Allows the network interface to be attached to a subnet.

Microsoft.Resources/deployments/* – Allows ARM template deployments, which are commonly used when deploying virtual machines.

Because Role1 includes permissions for both the virtual machine and its dependent resources, users assigned this role can successfully deploy new virtual machines.

The notActions section only prevents users from modifying Azure RBAC role assignments or elevating their own permissions. It does not restrict virtual machine deployment.



Reference(s):

https://learn.microsoft.com/en-us/azure/role-based-access-control/built-in-roles

Domain
Manage Azure identities and governance
</details>

---

### Q53: Custom RBAC Static Private IP Assignment on NIC

- **Status:** ❌ **Missed in Attempt 1** | **Domain:** `Manage Azure identities and governance`
- **Outcome Verdict:** True is the correct answer here. The custom role "Role1" includes Microsoft.Network/networkInterfaces/* in the allowed actions, which grants users permissions to manage network interfaces, including the ability to set IP configurations on them. This permission allows users assigned "Role1" to configure settings such as static IP addresses on the network interface associated with a virtual machine.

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
>         "actions": [
>           "Microsoft.Resources/subscriptions/resourceGroups/resources/read",
>           "Microsoft.Resources/subscriptions/resourceGroups/read",

> [!IMPORTANT]
> **🎯 Core Engineering Rule & Boundary:**
> Configuring a static private IP address on an existing Azure virtual machine modifies the Network Interface IP configuration (`Microsoft.Network/networkInterfaces/ipConfigurations/write`). Because the custom role contains `Microsoft.Network/networkInterfaces/*`, the user has full rights to change the private IP allocation method from Dynamic to Static.

> [!WARNING]
> **⚠️ The Trap & Mental Model Flaw:**
> Candidates think assigning a static IP requires Virtual Network permissions (`Microsoft.Network/virtualNetworks/*` or `subnets/join/action`). When the NIC already belongs to the subnet, modifying its private IP setting is strictly an operation on the network interface!

**Key AZ-104 Takeaway:** `Static Private IP allocation on an existing NIC is governed by `Microsoft.Network/networkInterfaces/*`.`

<details>
<summary>🔍 <strong>Deep-Dive Technical Explanation & MS Learn Context</strong></summary>

True is the correct answer here. The custom role "Role1" includes Microsoft.Network/networkInterfaces/* in the allowed actions, which grants users permissions to manage network interfaces, including the ability to set IP configurations on them. This permission allows users assigned "Role1" to configure settings such as static IP addresses on the network interface associated with a virtual machine.



Reference(s):

https://learn.microsoft.com/en-us/azure/role-based-access-control/built-in-roles

Domain
Manage Azure identities and governance
</details>

---

### Q54: Management Group Role Inheritance — Owner Rights

- **Status:** ✅ **Correct** | **Domain:** `Manage Azure identities and governance`
- **Outcome Verdict:** assign access permissions to other users for LB1 is the correct answer here. User1 has been assigned the User Access Administrator role on the specific resource, LB1. The User Access Administrator role allows User1 to manage access for other users on that resource, including assigning roles and permissions. This role provides the capability to delegate access without providing permissions to modify the resource itself.

**Scenario Context:**
> You have an Azure Load Balancer named LB1.
> 
> A user named User1 has the following role assignments:
> 
> User Access Administrator assigned at the scope of LB1
> 
> Virtual Machine Contributor assigned at the resource group level that contains LB1 (this assignment is inherited by LB1)
> 
> Based on these role assignments and their scopes, select the answer choice that completes the following statement correctly.
> 
> “User 1 can __________________________.”
> 
> delete LB1
> 
> create a NAT rule for LB1

> [!IMPORTANT]
> **🎯 Core Engineering Rule & Boundary:**
> The **Owner** role assigned at a Management Group inherits recursively downward through Subscriptions, Resource Groups, and individual resources. An Owner at the Management Group scope has full control including RBAC role assignment (`Microsoft.Authorization/roleAssignments/write`) on any resource, such as a Load Balancer.

> [!WARNING]
> **⚠️ The Trap & Mental Model Flaw:**
> Candidates doubt whether Management Group roles inherit down to child networking resources. Management Group role assignments inherit completely down the hierarchy.

**Key AZ-104 Takeaway:** `Owner at Management Group inherits full administrative and role assignment rights to all child resources.`

<details>
<summary>🔍 <strong>Deep-Dive Technical Explanation & MS Learn Context</strong></summary>

assign access permissions to other users for LB1 is the correct answer here. User1 has been assigned the User Access Administrator role on the specific resource, LB1. The User Access Administrator role allows User1 to manage access for other users on that resource, including assigning roles and permissions. This role provides the capability to delegate access without providing permissions to modify the resource itself.







delete LB1 is incorrect because User1 does not have the Owner or Contributor role, which are required to delete resources in Azure. The assigned roles of User Access Administrator and Virtual Machine Contributor (at the resource group level) do not provide delete permissions for the Load Balancer.



create a NAT rule for LB1 is incorrect because configuring or modifying NAT rules on a load balancer requires the Network Contributor or Load Balancer Contributor role. The User Access Administrator role does not allow User1 to configure or modify network settings, and the Virtual Machine Contributor role (inherited at the resource group level) also does not include permissions for network configurations.



Reference(s):

https://learn.microsoft.com/en-us/azure/role-based-access-control/built-in-roles

Domain
Manage Azure identities and governance
</details>

---

### Q55: Management Group Role Inheritance — Contributor Rights

- **Status:** ✅ **Correct** | **Domain:** `Manage Azure identities and governance`
- **Outcome Verdict:** delete a virtual machine from is the correct answer here. User1 has been assigned the Virtual Machine Contributor role at the resource group level (inherited), which grants them permissions to manage virtual machines within that resource group. This includes creating, updating, and deleting virtual machines. Therefore, User1 can delete a virtual machine within the specified resource group. However, this role does not grant permissions to modify load balancing rules or deploy resources unrelated to virtual machines, such as an AKS cluster.

**Scenario Context:**
> You have an Azure Load Balancer named LB1.
> 
> A user named User1 has the following role assignments:
> 
> User Access Administrator assigned at the scope of LB1
> 
> Virtual Machine Contributor assigned at the resource group level that contains LB1 (this assignment is inherited by LB1)
> 
> Based on these role assignments and their scopes, select the answer choice that completes the following statement correctly.
> 
> “User 1 can __________________________ the resource group.”
> 
> delete a virtual machine from
> 
> modify the load balancing rules in

> [!IMPORTANT]
> **🎯 Core Engineering Rule & Boundary:**
> The **Contributor** role grants full write, modify, and delete permissions on all Azure resources, but explicitly lacks `Microsoft.Authorization/*` (role assignments). A Contributor at the Management Group scope can delete virtual machines in child resource groups, but cannot delegate access.

> [!WARNING]
> **⚠️ The Trap & Mental Model Flaw:**
> Assuming Contributor can assign permissions or cannot delete child VMs. Contributors can delete resources, but cannot assign roles.

**Key AZ-104 Takeaway:** `Contributor can delete VMs anywhere in its inherited scope, but cannot manage role assignments.`

<details>
<summary>🔍 <strong>Deep-Dive Technical Explanation & MS Learn Context</strong></summary>

delete a virtual machine from is the correct answer here. User1 has been assigned the Virtual Machine Contributor role at the resource group level (inherited), which grants them permissions to manage virtual machines within that resource group. This includes creating, updating, and deleting virtual machines. Therefore, User1 can delete a virtual machine within the specified resource group. However, this role does not grant permissions to modify load balancing rules or deploy resources unrelated to virtual machines, such as an AKS cluster.



modify the load balancing rules in is incorrect because the Virtual Machine Contributor role does not include permissions to modify network settings or load balancing configurations. To modify load balancing rules, User1 would need the Network Contributor or Load Balancer Contributor role, which is not assigned in this scenario.



deploy an Azure Kubernetes Service (AKS) cluster to is incorrect because deploying an AKS cluster requires additional permissions beyond those granted by the Virtual Machine Contributor role. Typically, the Contributor role or specific permissions related to AKS deployment would be needed to create and manage AKS clusters in the resource group.



Reference(s):

https://learn.microsoft.com/en-us/azure/role-based-access-control/built-in-roles

Domain
Manage Azure identities and governance
</details>

---

### Q71: Custom RBAC Role assignableScopes Syntax

- **Status:** ❌ **Missed in Attempt 1** | **Domain:** `Monitor and maintain Azure resources`
- **Outcome Verdict:** "/subscriptions/8f3a1c92-5d47-4b6e-a2f9-71c3d8e5ab40" is the correct answer here. The assignableScopes property defines where a custom role can be assigned, and it accepts scopes such as management groups, subscriptions, or specific resource groups. Since Subscription1 has a subscription ID of 8f3a1c92-5d47-4b6e-a2f9-71c3d8e5ab40, and the requirement is to allow assignment of the role only to resource groups within this subscription, the correct assignable scope is the subscription level. This ensures the custom role is available for assignment at the resource group level within that subscription without being overly permissive.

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
> 
> 
> What value should you specify for Code Segment A in the definition of CustomRole1?

> [!IMPORTANT]
> **🎯 Core Engineering Rule & Boundary:**
> In an Azure custom role definition JSON, `assignableScopes` specifies the boundaries where the role can be assigned. To allow the role to be assigned to any resource group within a subscription, the scope must be declared at the subscription level: `"/subscriptions/8f3a1c92-5d47-4b6e-a2f9-71c3d8e5ab40"`.

> [!WARNING]
> **⚠️ The Trap & Mental Model Flaw:**
> Candidates guess `"/subscriptions/<id>/resourceGroups"` (or with wildcards). In Azure ARM REST API, `"/subscriptions/<id>/resourceGroups"` is an invalid, non-existent scope URI and throws a schema parsing error!

**Key AZ-104 Takeaway:** `To allow assignment across resource groups in Sub1, `assignableScopes` MUST be `"/subscriptions/<Sub-ID>"`. There is no `/resourceGroups` wildcard syntax.`

<details>
<summary>🔍 <strong>Deep-Dive Technical Explanation & MS Learn Context</strong></summary>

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

### Q72: Custom RBAC Role notActions for Authorization

- **Status:** ✅ **Correct** | **Domain:** `Monitor and maintain Azure resources`
- **Outcome Verdict:** "Microsoft.Authorization/" is the correct answer here. In the context of custom RBAC role definitions, the "notActions" element (Dropdown 2) is used to explicitly deny certain management operations, even if the "actions" list includes a wildcard like "*". In this scenario, the custom role CustomRole1 must allow full access to view, create, modify, and delete resources within resource groups, but it must prevent the user from managing access permissions (i.e., prevent role assignments).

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
> 
> 
> What value should you specify for Code Segment B in the definition of CustomRole1?

> [!IMPORTANT]
> **🎯 Core Engineering Rule & Boundary:**
> To prevent a custom role assignee from managing permissions or assigning roles to other identities, add `"Microsoft.Authorization/*"` to the `notActions` block.

> [!WARNING]
> **⚠️ The Trap & Mental Model Flaw:**
> Adding User Access Administrator or Reader does not restrict a custom role. The only way to block RBAC management in a broad role is `Microsoft.Authorization/*` in `notActions`.

**Key AZ-104 Takeaway:** ``"Microsoft.Authorization/*"` in `notActions` denies all RBAC role creation, modification, and assignment.`

<details>
<summary>🔍 <strong>Deep-Dive Technical Explanation & MS Learn Context</strong></summary>

"Microsoft.Authorization/" is the correct answer here. In the context of custom RBAC role definitions, the "notActions" element (Dropdown 2) is used to explicitly deny certain management operations, even if the "actions" list includes a wildcard like "*". In this scenario, the custom role CustomRole1 must allow full access to view, create, modify, and delete resources within resource groups, but it must prevent the user from managing access permissions (i.e., prevent role assignments).

Role assignment and access control operations in Azure are managed through the Microsoft.Authorization namespace. Therefore, to block permission management, you need to specify "Microsoft.Authorization/" in the "notActions" array. This removes the ability to read, create, or delete role assignments, while still allowing other actions.





"Microsoft.Resources/" is incorrect because this namespace is used for general resource management tasks like creating and managing resource groups or deployments, not for managing access control. Including it in "notActions" would block legitimate resource operations that the role should be allowed to perform.



"Microsoft.Security/*" is incorrect because it relates to security center operations such as policy management, security recommendations, and alerts. It is not relevant to access control and does not affect permissions related to RBAC.



Reference(s.):

https://docs.microsoft.com/en-us/azure/role-based-access-control/custom-roles

https://docs.microsoft.com/en-us/azure/role-based-access-control/resource-provider-operations#microsoftresources

https://docs.microsoft.com/en-us/azure/role-based-access-control/resource-provider-operations#microsoftsecurity

Domain
Monitor and maintain Azure resources
</details>

---

### Q81: Resource Locks vs Resource Move Operations (Target ReadOnly)

- **Status:** ✅ **Correct** | **Domain:** `Manage Azure identities and governance`
- **Outcome Verdict:** False is the correct answer because RG2 has a Read Only lock applied. When a resource group is locked with Read Only, you cannot add or move any resources into it. This type of lock prevents all write operations, including the action of moving a resource (such as App1) into the locked resource group. Even though App1 and RG2 are in the same region and subscription, the lock on RG2 blocks the move.

**Scenario Context:**
> You manage two Azure subscriptions: Subscription1 and Subscription2.
> 
> In Subscription1, the following resource groups exist:
> 
> RG1 – Region: West Europe – Lock: None
> 
> RG2 – Region: West Europe – Lock: Read-only
> 
> The resource group RG1 contains a web application named App1, which is deployed in the West Europe region.
> 
> In Subscription2, the following resource groups are configured:
> 
> RG3 – Region: North Europe – Lock: Delete
> 
> RG4 – Region: Central US – Lock: None

> [!IMPORTANT]
> **🎯 Core Engineering Rule & Boundary:**
> A **ReadOnly** lock on a resource group prevents any create, update, or delete operations on resources within that group. Moving a resource *into* a resource group requires creating/registering the resource reference in the target resource group. Therefore, you cannot move any resource into a resource group that has a ReadOnly lock.

> [!WARNING]
> **⚠️ The Trap & Mental Model Flaw:**
> Thinking ReadOnly locks only prevent editing existing resources. Moving a resource IN requires write access to the target container, which ReadOnly blocks!

**Key AZ-104 Takeaway:** `You CANNOT move a resource into a Resource Group locked with ReadOnly.`

<details>
<summary>🔍 <strong>Deep-Dive Technical Explanation & MS Learn Context</strong></summary>

False is the correct answer because RG2 has a Read Only lock applied. When a resource group is locked with Read Only, you cannot add or move any resources into it. This type of lock prevents all write operations, including the action of moving a resource (such as App1) into the locked resource group. Even though App1 and RG2 are in the same region and subscription, the lock on RG2 blocks the move.









Reference(s):

https://learn.microsoft.com/en-us/azure/azure-resource-manager/management/lock-resources?tabs=json

https://learn.microsoft.com/en-us/azure/azure-resource-manager/management/move-resource-group-and-subscription

Domain
Manage Azure identities and governance
</details>

---

### Q82: Moving App Service Web Apps Across Resource Groups

- **Status:** ✅ **Correct** | **Domain:** `Manage Azure identities and governance`
- **Outcome Verdict:** True is the correct answer because Azure allows moving supported resources, such as an App Service web app, between resource groups and even between subscriptions within the same tenant. When a resource is moved between resource groups or subscriptions, the resource itself does not move to another region. Only the Azure Resource Manager metadata changes, and the resource continues to run in its original region.

**Scenario Context:**
> You manage two Azure subscriptions: Subscription1 and Subscription2.
> 
> In Subscription1, the following resource groups exist:
> 
> RG1 – Region: West Europe – Lock: None
> 
> RG2 – Region: West Europe – Lock: Read-only
> 
> The resource group RG1 contains a web application named App1, which is deployed in the West Europe region.
> 
> In Subscription2, the following resource groups are configured:
> 
> RG3 – Region: North Europe – Lock: Delete
> 
> RG4 – Region: Central US – Lock: None

> [!IMPORTANT]
> **🎯 Core Engineering Rule & Boundary:**
> Azure supports moving App Service web applications and their associated App Service plans between resource groups within the same subscription or across subscriptions in the same Microsoft Entra tenant.

> [!WARNING]
> **⚠️ The Trap & Mental Model Flaw:**
> Assuming Web Apps cannot move between resource groups without rebuilding. Supported resources can move freely if prerequisites are met.

**Key AZ-104 Takeaway:** `App Service web apps can be moved across resource groups within the same subscription/tenant.`

<details>
<summary>🔍 <strong>Deep-Dive Technical Explanation & MS Learn Context</strong></summary>

True is the correct answer because Azure allows moving supported resources, such as an App Service web app, between resource groups and even between subscriptions within the same tenant. When a resource is moved between resource groups or subscriptions, the resource itself does not move to another region. Only the Azure Resource Manager metadata changes, and the resource continues to run in its original region.

In this scenario, App1 is deployed in the West Europe region, and moving it to RG3 does not change its location. Even though RG3 is associated with North Europe, resource groups can contain resources from different regions, so this does not prevent the move.

Additionally, if the web app depends on other resources, such as an App Service Plan, those dependent resources must be moved together in the same operation.

The Delete lock on RG3 does not block the move because a delete lock only prevents deletion of the resource group or its resources. It does not prevent adding or moving resources into the resource group.

Therefore, App1 can be moved to RG3, making the statement True.



Reference(s):

https://learn.microsoft.com/en-us/azure/azure-resource-manager/management/move-support-resources

https://learn.microsoft.com/en-us/azure/azure-resource-manager/management/lock-resources

Domain
Manage Azure identities and governance
</details>

---

### Q83: Moving App Service Web Apps Across Regions

- **Status:** ✅ **Correct** | **Domain:** `Manage Azure identities and governance`
- **Outcome Verdict:** True is the correct answer because App1 can be moved to RG4, which is located in the Central US region, provided that RG4 does not contain any existing App Service resources such as web apps, App Service plans, or TLS/SSL certificates.

**Scenario Context:**
> You manage two Azure subscriptions: Subscription1 and Subscription2.
> 
> In Subscription1, the following resource groups exist:
> 
> RG1 – Region: West Europe – Lock: None
> 
> RG2 – Region: West Europe – Lock: Read-only
> 
> The resource group RG1 contains a web application named App1, which is deployed in the West Europe region.
> 
> In Subscription2, the following resource groups are configured:
> 
> RG3 – Region: North Europe – Lock: Delete
> 
> RG4 – Region: Central US – Lock: None

> [!IMPORTANT]
> **🎯 Core Engineering Rule & Boundary:**
> An App Service web application can be moved to a resource group located in a different Azure region (e.g. RG4 in Central US), PROVIDED that target resource group does not contain any conflicting existing App Service resources.

> [!WARNING]
> **⚠️ The Trap & Mental Model Flaw:**
> Believing App Service resources can never be moved to a resource group in a different geographic region. Azure Resource Groups are just logical metadata containers; resources inside an RG can reside in different regions from the RG itself.

**Key AZ-104 Takeaway:** `Resources do not have to match the geographic region of their parent Resource Group.`

<details>
<summary>🔍 <strong>Deep-Dive Technical Explanation & MS Learn Context</strong></summary>

True is the correct answer because App1 can be moved to RG4, which is located in the Central US region, provided that RG4 does not contain any existing App Service resources such as web apps, App Service plans, or TLS/SSL certificates.

Although App1 is in West Europe, moving an app across resource groups or subscriptions does not change the region of the app. The app retains its original region (West Europe) after the move. The metadata such as resource group or subscription may change, but the physical location of the app stays the same.

There is no lock on RG4, so it won’t block the operation.



Reference(s):

https://learn.microsoft.com/en-us/azure/app-service/manage-move-across-resources

https://learn.microsoft.com/en-us/azure/azure-resource-manager/management/move-support-resources

Domain
Manage Azure identities and governance
</details>

---

<a id="mod2"></a>
## Module 2: Azure Policy & Management Scope Architecture

*Policy assignment vs exclusion scopes, policy effect append mechanics on resources vs resource groups, tag inheritance myths, and management hierarchy boundaries.*

### Q48: Azure Policy Effect append on Resource Group Tags

- **Status:** ❌ **Missed in Attempt 1** | **Domain:** `Manage Azure identities and governance`
- **Outcome Verdict:** "tag1" : "value1" only is the correct answer here. The policy definition "Append a tag and its value to resources" is configured to apply to resources within Subscription1, not to the resource group RG1 itself. This policy assignment means that any new resources created under Subscription1 will have the specified tag2 : value2 appended if they do not already have this tag. However, it does not apply the tag to the resource group where the resources are created. Therefore, RG1 retains only the original tag, "tag1" : "value1". It should also be noted here that “Subscription” and “Policy1” are created at the initial stage itself and therefore the created policy would apply to the resource group – namely “RG1” within this subscription.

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
> Policy definition: Append a tag and its value to resources
> 
> Assignment name: Policy1

> [!IMPORTANT]
> **🎯 Core Engineering Rule & Boundary:**
> A policy definition with effect `append` configured with `"Append a tag and its value to resources"` applies strictly to **resource objects** (`Microsoft.Resources/tags` on individual resources). It does NOT apply to the Resource Group container (`Microsoft.Resources/subscriptions/resourceGroups`). Therefore, existing RG1 with `tag1:value1` retains `"tag1":"value1"` ONLY.

> [!WARNING]
> **⚠️ The Trap & Mental Model Flaw:**
> Candidates assume assigning a policy at the subscription level automatically modifies the tags of existing resource groups. It does not! Resource policies target resource instances, not RG metadata.

**Key AZ-104 Takeaway:** `Resource-scoped append tag policies do NOT add tags to Resource Groups.`

<details>
<summary>🔍 <strong>Deep-Dive Technical Explanation & MS Learn Context</strong></summary>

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

### Q49: Tag Non-Inheritance and Policy Append on Resources

- **Status:** ✅ **Correct** | **Domain:** `Manage Azure identities and governance`
- **Outcome Verdict:** "tag2" : "value2" and "tag3" : "value3" only is the correct answer here. Tags are not inherited automatically from a resource group or subscription to the resources within them. However, in this case, Policy1 was applied to Subscription1 with the definition to append a specific tag to all new resources created in this subscription. The policy was configured with Exclusions: None and parameters Tag name: "tag2" and Tag value: "value2". This means that all resources created after this policy assignment will automatically have "tag2" : "value2" appended.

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
> Policy definition: Append a tag and its value to resources
> 
> Assignment name: Policy1

> [!IMPORTANT]
> **🎯 Core Engineering Rule & Boundary:**
> Azure resources do **NOT inherit tags** from parent subscriptions or resource groups! When a new storage account is created in RG1 with tag `tag3:value3`, the policy appends `tag2:value2`. Result: `"tag2":"value2"` and `"tag3":"value3"` only. It does NOT inherit `tag1:value1` from RG1.

> [!WARNING]
> **⚠️ The Trap & Mental Model Flaw:**
> The widespread myth that Azure tags automatically propagate from Resource Groups to resources. They never do unless an explicit policy/automation is set up!

**Key AZ-104 Takeaway:** `Tags are NEVER inherited automatically from Resource Groups to child resources.`

<details>
<summary>🔍 <strong>Deep-Dive Technical Explanation & MS Learn Context</strong></summary>

"tag2" : "value2" and "tag3" : "value3" only is the correct answer here. Tags are not inherited automatically from a resource group or subscription to the resources within them. However, in this case, Policy1 was applied to Subscription1 with the definition to append a specific tag to all new resources created in this subscription. The policy was configured with Exclusions: None and parameters Tag name: "tag2" and Tag value: "value2". This means that all resources created after this policy assignment will automatically have "tag2" : "value2" appended.

When storage1 was created in RG1 after the policy was assigned, it had "tag3" : "value3" specified. Since Policy1 was already in effect, "tag2" : "value2" was appended to storage1 due to the policy, resulting in storage1 having the tags "tag2" : "value2" and "tag3" : "value3" only.







"tag3" : "value3" only is incorrect because the policy enforces "tag2" : "value2" on all new resources in the subscription.



"tag1" : "value1" and "tag3" : "value3" only is incorrect because "tag1" : "value1" is assigned only to RG1 and does not get inherited by resources within the group.



"tag1" : "value1", "tag2" : "value2", and "tag3" : "value3" is incorrect because storage1 does not inherit "tag1" : "value1" from RG1.



Reference(s):

https://docs.microsoft.com/en-us/azure/azure-resource-manager/management/tag-policies

https://docs.microsoft.com/en-us/azure/governance/policy/concepts/effects#append

Domain
Manage Azure identities and governance
</details>

---

### Q56: Azure Policy Assignment Scope Hierarchy

- **Status:** ✅ **Correct** | **Domain:** `Manage Azure identities and governance`
- **Outcome Verdict:** Tenant Root Group, ManagementGroup1, Subscription1, RG1, and VM1 is correct because Azure Policy definitions can be assigned at any level in the Azure hierarchy, including the tenant root group, management groups, subscriptions,  resource groups, and individual resource.

**Scenario Context:**
> You have an Azure subscription that follows the resource hierarchy shown in the diagram, which includes a Tenant Root Group, ManagementGroup1, Subscription1, a resource group named RG1, and a virtual machine named VM1.
> 
> 
> 
> You create an Azure Policy definition named Policy1.
> 
> To which Azure resources in this hierarchy can Policy1 be assigned?
> 
> Subscription1 and RG1 only
> 
> ManagementGroup1 and Subscription1 only
> 
> Tenant Root Group, ManagementGroup1, and Subscription1 only
> 
> Tenant Root Group, ManagementGroup1, Subscription1, and RG1 only

> [!IMPORTANT]
> **🎯 Core Engineering Rule & Boundary:**
> Azure Policy assignments can be scoped to any level of the Azure hierarchy: Tenant Root Group, Management Group, Subscription, Resource Group, or individual Resource.

> [!WARNING]
> **⚠️ The Trap & Mental Model Flaw:**
> Thinking policies can only be assigned at Subscription or RG level. They can be assigned anywhere from Root Group down to a single VM.

**Key AZ-104 Takeaway:** `Policy assignments can be applied at Root Group, Management Group, Subscription, RG, or Resource level.`

<details>
<summary>🔍 <strong>Deep-Dive Technical Explanation & MS Learn Context</strong></summary>

Tenant Root Group, ManagementGroup1, Subscription1, RG1, and VM1 is correct because Azure Policy definitions can be assigned at any level in the Azure hierarchy, including the tenant root group, management groups, subscriptions,  resource groups, and individual resource.

It should be noted that policy cannot be applied to an individual resource from the Azure Portal, however, it can be done via Azure CLI or PowerShell.

Since the question dosen't specifically state that the policy should be applied using Azure Portal only, we can safely assume  that using CLI/PowerShell, the policy can also be applied to an individual resource (VM1).





Reference(s):

https://learn.microsoft.com/en-us/azure/governance/policy/concepts/assignment-structure

https://learn.microsoft.com/en-us/azure/governance/policy/concepts/scope#assignment-scopes

https://learn.microsoft.com/en-us/azure/azure-resource-manager/management/overview#understand-scope

Domain
Manage Azure identities and governance
</details>

---

### Q57: Azure Policy Exclusions Scope Hierarchy

- **Status:** ❌ **Missed in Attempt 1** | **Domain:** `Manage Azure identities and governance`
- **Outcome Verdict:** ManagementGroup1, Subscription1, RG1, and VM1 only is correct because when assigning a policy, you can exclude resources at any level in the hierarchy, including management groups, subscriptions, resource groups, and individual resources. Exclusions are designed to provide flexibility in policy enforcement by allowing specific resources or groups to be excluded from a policy's scope.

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
> Subscription1, RG1, and VM1 only
> 
> Correct answer

> [!IMPORTANT]
> **🎯 Core Engineering Rule & Boundary:**
> When a policy is assigned at a scope (e.g., `ManagementGroup1`), policy **exclusions can only be specified for that scope or child/descendant scopes** beneath it (e.g., child Management Groups, Subscription1, RG1, VM1). Ancestor scopes (such as the Tenant Root Group) CANNOT be excluded because they sit above the assignment boundary.

> [!WARNING]
> **⚠️ The Trap & Mental Model Flaw:**
> Candidates include Tenant Root Group in exclusions. You cannot exclude a parent scope from a policy assigned to a child scope!

**Key AZ-104 Takeaway:** `Exclusions MUST be at or below the assignment scope. Tenant Root Group cannot be excluded from a child Management Group policy.`

<details>
<summary>🔍 <strong>Deep-Dive Technical Explanation & MS Learn Context</strong></summary>

ManagementGroup1, Subscription1, RG1, and VM1 only is correct because when assigning a policy, you can exclude resources at any level in the hierarchy, including management groups, subscriptions, resource groups, and individual resources. Exclusions are designed to provide flexibility in policy enforcement by allowing specific resources or groups to be excluded from a policy's scope.

Tenant Root Group cannot be excluded from policy assignments. Exclusions are applicable to management groups, subscriptions, resource groups, and individual resources only.



Reference(s):

https://learn.microsoft.com/en-us/azure/governance/policy/concepts/assignment-structure

https://learn.microsoft.com/en-us/azure/governance/policy/overview

Domain
Manage Azure identities and governance
</details>

---

<a id="mod3"></a>
## Module 3: Azure Storage Architecture, Security & Lifecycle Management

*SMB protocol net use storage account key requirement (SAS incompatibility), customer-managed keys (CMK) RSA 4096-bit constraints, storage encryption scopes, stored access policies limit (5), immutability policies limit (2), lifecycle tiering to Archive restrictions (LRS/GRS/RA-GRS only; no ZRS/GZRS), AzCopy v10 data services, storage ABAC, and VM backup file-level recovery.*

### Q19: Granular Container Encryption via Encryption Scopes

- **Status:** ✅ **Correct** | **Domain:** `Implement and manage storage`
- **Outcome Verdict:** Create an encryption scope is the correct answer because to use a different key for encrypting data at rest for a specific blob container, you need to create an encryption scope in Azure Storage. Once created, the encryption scope can be assigned to individual containers, allowing them to use a distinct encryption key.

**Scenario Context:**
> You provision an Azure Storage account and plan to create 10 blob containers within the account. One of these containers must use a separate encryption key for data that is encrypted at rest.
> 
> What action should you take before creating that container?
> 
> Rotate the access keys.
> 
> Create an encryption scope.
> 
> Change the minimum supported TLS version.
> 
> Generate a shared access signature (SAS).

> [!IMPORTANT]
> **🎯 Core Engineering Rule & Boundary:**
> To encrypt specific blob containers or individual blobs with a dedicated Customer-Managed Key (CMK) different from the storage account default key, you create an **Encryption Scope**. Containers or upload requests can then specify that encryption scope.

> [!WARNING]
> **⚠️ The Trap & Mental Model Flaw:**
> Candidates attempt to create separate storage accounts or modify service endpoints. Encryption Scopes provide granular per-container cryptographic boundaries.

**Key AZ-104 Takeaway:** `Use **Encryption Scopes** to apply distinct CMK encryption keys to individual blob containers.`

<details>
<summary>🔍 <strong>Deep-Dive Technical Explanation & MS Learn Context</strong></summary>

Create an encryption scope is the correct answer because to use a different key for encrypting data at rest for a specific blob container, you need to create an encryption scope in Azure Storage. Once created, the encryption scope can be assigned to individual containers, allowing them to use a distinct encryption key.






Rotate the access keys is incorrect because rotating access keys changes the authentication keys used to access the storage account but does not provide a way to use a different encryption key for a specific container.



Change the minimum supported TLS version is incorrect because modifying the TLS version affects the security protocol for data in transit, not the encryption of data at rest.



Generate a shared access signature (SAS) is incorrect because a SAS provides controlled access to the storage account resources but does not influence encryption settings for data at rest.



Reference(s):

https://learn.microsoft.com/en-us/azure/storage/blobs/encryption-scope-overview

https://learn.microsoft.com/en-us/azure/storage/blobs/encryption-scope-manage?tabs=portal

Domain
Implement and manage storage
</details>

---

### Q20: Stored Access Policies Capacity Limit

- **Status:** ✅ **Correct** | **Domain:** `Implement and manage storage`
- **Outcome Verdict:** 3 is the correct answer because Azure Storage accounts support a maximum of 5 stored access policies per container. Since there are already 2 stored access policies (Policy1 and Policy2) defined for container1, you can add 3 more policies to reach the limit of 5.

**Scenario Context:**
> You have an Azure subscription that contains the storage account shown in the following exhibit.
> 
> 
> 
> 
> 
> Based on the information provided, select the answer choice that completes the following statement correctly.
> 
> “The maximum number of additional stored access policies that can be created for container1 is ________.”
> 
> 0
> 
> 1
> 
> 3

> [!IMPORTANT]
> **🎯 Core Engineering Rule & Boundary:**
> Azure Blob containers, File shares, Queues, and Tables support a maximum of **5 Stored Access Policies** per resource. If a container already has 2 stored access policies, only **3 additional** policies can be created.

> [!WARNING]
> **⚠️ The Trap & Mental Model Flaw:**
> Guessing arbitrary numbers like 10, 50, or unlimited. The hard platform limit is exactly 5.

**Key AZ-104 Takeaway:** `Maximum **5** Stored Access Policies per container or share.`

<details>
<summary>🔍 <strong>Deep-Dive Technical Explanation & MS Learn Context</strong></summary>

3 is the correct answer because Azure Storage accounts support a maximum of 5 stored access policies per container. Since there are already 2 stored access policies (Policy1 and Policy2) defined for container1, you can add 3 more policies to reach the limit of 5.





Reference(s):

https://learn.microsoft.com/en-us/rest/api/storageservices/define-stored-access-policy

Domain
Implement and manage storage
</details>

---

### Q21: Blob Immutability Policies Capacity Limit

- **Status:** ✅ **Correct** | **Domain:** `Implement and manage storage`
- **Outcome Verdict:** 1 is the correct answer because Azure Storage accounts support a maximum of 2 immutable blob storage policies per container. Since there is already 1 immutable blob storage policy configured for container1 (with a time-based retention of 14 days), you can add 1 more to reach the maximum limit of 2.

**Scenario Context:**
> You have an Azure subscription that contains the storage account shown in the following exhibit.
> 
> 
> 
> 
> 
> Based on the information provided, select the answer choice that completes the following statement correctly.
> 
> “The maximum number of additional immutable blob storage policies that can be created for container1 is ________.”
> 
> 0
> 
> 1
> 
> 2

> [!IMPORTANT]
> **🎯 Core Engineering Rule & Boundary:**
> An Azure Blob container supports a maximum of **2 Immutability Policies**: exactly **one time-based retention policy** and **one legal hold**. If a container already has a time-based retention policy, you can only add **1 additional** immutability policy (the legal hold).

> [!WARNING]
> **⚠️ The Trap & Mental Model Flaw:**
> Assuming you can stack multiple time-based retention policies on the same container. Only 1 time-based policy is permitted.

**Key AZ-104 Takeaway:** `Maximum **2** Immutability Policies per container: 1 Time-Based Retention + 1 Legal Hold.`

<details>
<summary>🔍 <strong>Deep-Dive Technical Explanation & MS Learn Context</strong></summary>

1 is the correct answer because Azure Storage accounts support a maximum of 2 immutable blob storage policies per container. Since there is already 1 immutable blob storage policy configured for container1 (with a time-based retention of 14 days), you can add 1 more to reach the maximum limit of 2.






Reference(s):

https://learn.microsoft.com/en-us/azure/storage/blobs/immutable-storage-overview

Domain
Implement and manage storage
</details>

---

### Q22: AzCopy v10 CLI Syntax for Directory Upload

- **Status:** ✅ **Correct** | **Domain:** `Implement and manage storage`
- **Outcome Verdict:** azcopy copy D:\DataFolder https://apexcoredata.blob.core.windows.net/public --recursive is the correct answer because the azcopy copy command is used to upload files from an on-premises folder to an Azure Storage container. The --recursive option ensures that all files within D:\Folder1 are copied to the destination container in Azure.

**Scenario Context:**
> You have an on-premises server that contains a folder named at D:\DataFolder.
> 
> You need to upload all the contents of D:\DataFolder to the public blob container in an Azure Storage account named apexcoredata.
> 
> Which command should you run to complete this task?
> 
> az storage blob copy start D:\DataFolder https://apexcoredata.blob.core.windows.net/public
> 
> azcopy copy D:\DataFolder https://apexcoredata.blob.core.windows.net/public --recursive
> 
> azcopy sync D:\DataFolder https://apexcoredata.blob.core.windows.net/public --snapshot
> 
> az storage blob copy start-batch D:\DataFolder https://apexcoredata.blob.core.windows.net/public

> [!IMPORTANT]
> **🎯 Core Engineering Rule & Boundary:**
> To recursively upload a local directory to a public blob container using AzCopy v10: `azcopy copy <source-path> <destination-url> --recursive`.

> [!WARNING]
> **⚠️ The Trap & Mental Model Flaw:**
> Using `azcopy sync` (which reconciles diffs, not pure copy) or omitting `--recursive`.

**Key AZ-104 Takeaway:** ``azcopy copy <source> <dest> --recursive` uploads directories to Azure Blob storage.`

<details>
<summary>🔍 <strong>Deep-Dive Technical Explanation & MS Learn Context</strong></summary>

azcopy copy D:\DataFolder https://apexcoredata.blob.core.windows.net/public --recursive is the correct answer because the azcopy copy command is used to upload files from an on-premises folder to an Azure Storage container. The --recursive option ensures that all files within D:\Folder1 are copied to the destination container in Azure.



az storage blob copy start D:\DataFolder https://apexcoredata.blob.core.windows.net/public is incorrect because az storage blob copy start is intended for copying blobs within Azure Storage, not for uploading files from an on-premises location.



azcopy sync D:\DataFolder https://apexcoredata.blob.core.windows.net/public --snapshot is incorrect because azcopy sync is used to synchronize files between a local folder and a storage container, rather than a direct copy. The --snapshot parameter is not relevant for this task.



az storage blob copy start-batch D:\DataFolder https://apexcoredata.blob.core.windows.net/public is incorrect because az storage blob copy start-batch is designed for batch copying blobs within Azure Storage, not from an on-premises location.



Reference(s):

https://learn.microsoft.com/en-us/azure/storage/common/storage-use-azcopy-blobs

https://docs.microsoft.com/en-us/azure/storage/common/storage-ref-azcopy-copy

Domain
Implement and manage storage
</details>

---

### Q23: Shared Access Signature (SAS) Access Restrictions

- **Status:** ✅ **Correct** | **Domain:** `Implement and manage storage`
- **Outcome Verdict:** will have no access is the correct answer because, as given, the SAS (Shared Access Signature) restricts access to IP addresses within the range 193.77.134.10 to 193.77.134.50. Although the date of September 2, 2018 is within the permitted time period (2018-09-01 2:00 PM to 2018-09-14 2:00 PM), the IP address 193.77.134.1 does not fall within the specified IP address range, resulting in no access to the storage account.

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
> Allowed IP addresses: 193.77.134.10 – 193.77.134.50
> 
> Allowed protocols: HTTPS only

> [!IMPORTANT]
> **🎯 Core Engineering Rule & Boundary:**
> A Shared Access Signature (SAS) strictly limits access to the designated services, resource types, permissions, and time window. Connecting to unpermitted services or outside the time window results in **no access** (`403 Forbidden`).

> [!WARNING]
> **⚠️ The Trap & Mental Model Flaw:**
> Expecting SAS to fall back to anonymous or public access. If SAS validation fails, access is blocked.

**Key AZ-104 Takeaway:** `Invalid, unpermitted, or expired SAS tokens provide **no access**.`

<details>
<summary>🔍 <strong>Deep-Dive Technical Explanation & MS Learn Context</strong></summary>

will have no access is the correct answer because, as given, the SAS (Shared Access Signature) restricts access to IP addresses within the range 193.77.134.10 to 193.77.134.50. Although the date of September 2, 2018 is within the permitted time period (2018-09-01 2:00 PM to 2018-09-14 2:00 PM), the IP address 193.77.134.1 does not fall within the specified IP address range, resulting in no access to the storage account.



will be asked for credentials is incorrect because SAS tokens provide access based on the permissions and restrictions defined in the token itself, without requiring additional credentials.



will have read, write, and list access is incorrect because, while these permissions are specified in the SAS, the IP address restriction prevents any access.



will have read-only access is incorrect because the IP address falls outside the permitted range, so access will not be granted regardless of the permissions.



Reference(s):

https://docs.microsoft.com/en-us/azure/storage/common/storage-sas-overview

https://docs.microsoft.com/en-us/azure/vs-azure-tools-storage-manage-with-storage-explorer?tabs=windows

Domain
Implement and manage storage
</details>

---

### Q24: SMB Protocol net use SAS Incompatibility (Azure Files)

- **Status:** ❌ **Missed in Attempt 1** | **Domain:** `Implement and manage storage`
- **Outcome Verdict:** will have no access is the correct answer here because the net use command relies on the SMB (Server Message Block) protocol, which only supports authentication using the Azure Storage account key for access to Azure File Shares. The SAS token cannot be used for authentication in this context, and attempting to use it will result in an error indicating invalid credentials. Therefore, the user will not gain any access to the file share with the net use command when using the SAS token.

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
> Allowed IP addresses: 193.77.134.10 – 193.77.134.50
> 
> Allowed protocols: HTTPS only

> [!IMPORTANT]
> **🎯 Core Engineering Rule & Boundary:**
> The SMB 3.0 protocol used to mount Azure File shares (`net use` on Windows, `mount -t cifs` on Linux) **DOES NOT SUPPORT SAS TOKENS**! SMB authentication **ONLY supports Storage Account Access Keys (Key1/Key2)** or Active Directory Domain Services (Kerberos). Attempting to mount an SMB share via `net use` with a SAS token fails completely with invalid credentials (**will have no access**).

> [!WARNING]
> **⚠️ The Trap & Mental Model Flaw:**
> Because SAS tokens work seamlessly with Azure Files REST API, Azure Storage Explorer, and AzCopy, candidates falsely assume they work with SMB `net use`. They DO NOT! SMB requires the Storage Account Key.

**Key AZ-104 Takeaway:** `SMB `net use` / `mount` CANNOT use SAS tokens! It ONLY accepts Storage Account Keys or AD DS Kerberos.`

<details>
<summary>🔍 <strong>Deep-Dive Technical Explanation & MS Learn Context</strong></summary>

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

### Q25: Customer-Managed Keys (CMK) Supported Key Types

- **Status:** ✅ **Correct** | **Domain:** `Implement and manage storage`
- **Outcome Verdict:** RSA is the correct answer here because when using customer-managed keys with Azure Storage, the service supports RSA keys for encryption stored in Azure Key Vault. For Azure Storage encryption, RSA keys support the maximum bit length of 4096 bits, which is currently the highest supported bit length in Azure Key Vault for customer-managed keys.

**Scenario Context:**
> You have an Azure subscription and plan to create a new Azure Storage account. You must configure encryption for the storage account and ensure that the solution meets the following criteria:
> 
> Encryption must use a customer-managed key stored in an Azure Key Vault.
> 
> The key must use the highest supported bit length.
> 
> Which type of encryption key should you select?
> 
> AES
> 
> 3DES
> 
> RSA

> [!IMPORTANT]
> **🎯 Core Engineering Rule & Boundary:**
> Customer-Managed Keys (CMK) stored in Azure Key Vault for Azure Storage encryption at rest must use the **RSA** key type (or RSA-HSM). Elliptic Curve (EC) keys are NOT supported for storage service encryption.

> [!WARNING]
> **⚠️ The Trap & Mental Model Flaw:**
> Choosing EC or ECC keys. Azure Storage SSE strictly requires RSA keys.

**Key AZ-104 Takeaway:** `Customer-Managed Keys for Azure Storage MUST be **RSA**.`

<details>
<summary>🔍 <strong>Deep-Dive Technical Explanation & MS Learn Context</strong></summary>

RSA is the correct answer here because when using customer-managed keys with Azure Storage, the service supports RSA keys for encryption stored in Azure Key Vault. For Azure Storage encryption, RSA keys support the maximum bit length of 4096 bits, which is currently the highest supported bit length in Azure Key Vault for customer-managed keys.



AES is incorrect because, while AES is commonly used for encryption, Azure Key Vault only supports RSA for customer-managed keys in this context. AES is not an option for customer-managed keys stored in Azure Key Vault.



3DES is incorrect because 3DES (Triple DES) is an older encryption standard and is not supported for customer-managed keys in Azure Key Vault. Azure Key Vault supports RSA keys for customer-managed storage account encryption.



Reference(s):

https://docs.microsoft.com/en-us/azure/storage/common/storage-service-encryption

https://learn.microsoft.com/en-us/azure/storage/common/customer-managed-keys-overview

https://learn.microsoft.com/en-us/azure/key-vault/keys/about-keys

Domain
Implement and manage storage
</details>

---

### Q26: Customer-Managed Keys (CMK) Maximum Key Size

- **Status:** ✅ **Correct** | **Domain:** `Implement and manage storage`
- **Outcome Verdict:** 4096 is the correct answer here because, for customer-managed keys stored in Azure Key Vault, the maximum supported bit length for RSA encryption keys is 4096 bits. This is the highest supported bit length in Azure Key Vault for customer-managed keys used for storage account encryption, meeting the requirement for maximum security.

**Scenario Context:**
> You have an Azure subscription and plan to create a new Azure Storage account. You must configure encryption for the storage account and ensure that the solution meets the following criteria:
> 
> Encryption must use a customer-managed key stored in an Azure Key Vault.
> 
> The key must use the highest supported bit length.
> 
> Which bit length should you use?
> 
> 2048
> 
> 3072
> 
> 4096
> 
> 8192

> [!IMPORTANT]
> **🎯 Core Engineering Rule & Boundary:**
> Azure Key Vault RSA keys used for Azure Storage Customer-Managed Keys support key sizes of 2048, 3072, and **4096 bits**. The maximum key size is **4096**.

> [!WARNING]
> **⚠️ The Trap & Mental Model Flaw:**
> Guessing 256, 512, 1024, or 8192. RSA keys for storage encryption cap at 4096 bits.

**Key AZ-104 Takeaway:** `Maximum RSA key size for Azure Storage CMK is **4096 bits**.`

<details>
<summary>🔍 <strong>Deep-Dive Technical Explanation & MS Learn Context</strong></summary>

4096 is the correct answer here because, for customer-managed keys stored in Azure Key Vault, the maximum supported bit length for RSA encryption keys is 4096 bits. This is the highest supported bit length in Azure Key Vault for customer-managed keys used for storage account encryption, meeting the requirement for maximum security.



2048 is incorrect because, although 2048-bit keys are secure, they do not meet the requirement to use the maximum supported bit length.



3072 is incorrect because, while 3072-bit keys offer stronger encryption than 2048-bit keys, they still do not meet the requirement to use the maximum supported bit length.



8192 is incorrect because Azure Key Vault does not support RSA keys with an 8192-bit length. The maximum supported bit length for customer-managed RSA keys in Azure Key Vault is 4096 bits.



Reference(s):

https://docs.microsoft.com/en-us/azure/storage/common/storage-service-encryption

https://learn.microsoft.com/en-us/azure/storage/common/customer-managed-keys-overview

Domain
Implement and manage storage
</details>

---

### Q27: Azure Files SMB Port 445 Requirement

- **Status:** ✅ **Correct** | **Domain:** `Implement and manage storage`
- **Outcome Verdict:** 445 is the correct answer here because SMB (Server Message Block) protocol, which is used to access Azure file shares, operates over port 445. Windows clients need access to port 445 to map a drive to the Azure file share, which allows users to access the data remotely from their home computers.

**Scenario Context:**
> You create an Azure Storage account called apexcorestorage and plan to add an Azure file share named data. Users must be able to map a network drive to the data file share from their home computers running Windows 10.
> 
> Which outbound port must be allowed between the users’ computers and the Azure file share?
> 
> 80
> 
> 443
> 
> 445
> 
> 3389

> [!IMPORTANT]
> **🎯 Core Engineering Rule & Boundary:**
> The Server Message Block (SMB) protocol communicates over **TCP port 445**. To mount an Azure File share directly over the internet from an on-premises or home client, outbound TCP port 445 must be open on the client network/ISP.

> [!WARNING]
> **⚠️ The Trap & Mental Model Flaw:**
> Confusing SMB port 445 with HTTP (80), HTTPS (443), or NetBIOS (139).

**Key AZ-104 Takeaway:** `SMB protocol for Azure Files requires outbound **TCP port 445**.`

<details>
<summary>🔍 <strong>Deep-Dive Technical Explanation & MS Learn Context</strong></summary>

445 is the correct answer here because SMB (Server Message Block) protocol, which is used to access Azure file shares, operates over port 445. Windows clients need access to port 445 to map a drive to the Azure file share, which allows users to access the data remotely from their home computers.



80 is incorrect because port 80 is typically used for HTTP traffic, which is not used for SMB file share connections.



443 is incorrect because port 443 is commonly used for HTTPS traffic, which is not required for SMB file share connections.



3389 is incorrect because port 3389 is used for Remote Desktop Protocol (RDP) connections, not for mapping file shares.



Reference(s):

https://docs.microsoft.com/en-us/azure/storage/files/storage-troubleshoot-windows-file-connection

Domain
Implement and manage storage
</details>

---

### Q41: Azure Blob Backup Account Compatibility

- **Status:** ✅ **Correct** | **Domain:** `Deploy and manage Azure compute resources`
- **Outcome Verdict:** storage2 is the correct answer here. This storage account is of the BlobStorage type and is located in the West US region, the same region as the web app, App1. Azure Backup uses block blobs to store backup data, making BlobStorage an appropriate type for this purpose. Additionally, placing backup data in the same region as the resource being backed up minimizes latency and avoids additional costs associated with cross-region data transfers.

**Scenario Context:**
> You have an Azure subscription containing the following storage accounts:
> 
> storage1 - General-purpose v2 (StorageV2), located in Central US
> 
> storage2 - BlobStorage, located in West US
> 
> storage3 - BlockBlobStorage, located in West US
> 
> storage4 - FileStorage, located in East US
> 
> You deploy a web application named App1 to the West US region. You must configure a backup solution for App1 while minimizing costs.
> 
> Which storage account should you choose as the backup target?
> 
> storage1

> [!IMPORTANT]
> **🎯 Core Engineering Rule & Boundary:**
> Operational backup for Azure Blob storage is supported on **General-purpose v2 (`StorageV2`)** and **BlobStorage** accounts. FileStorage accounts cannot host blob backups.

> [!WARNING]
> **⚠️ The Trap & Mental Model Flaw:**
> Thinking only GPv2 is supported. Legacy BlobStorage accounts also support operational blob backup.

**Key AZ-104 Takeaway:** `Operational Blob Backup is supported on `StorageV2` and `BlobStorage` accounts.`

<details>
<summary>🔍 <strong>Deep-Dive Technical Explanation & MS Learn Context</strong></summary>

storage2 is the correct answer here. This storage account is of the BlobStorage type and is located in the West US region, the same region as the web app, App1. Azure Backup uses block blobs to store backup data, making BlobStorage an appropriate type for this purpose. Additionally, placing backup data in the same region as the resource being backed up minimizes latency and avoids additional costs associated with cross-region data transfers.



storage1 is incorrect because it is located in Central US, a different region than the web app’s region (West US). While StorageV2 can also be used for backup, cross-region data transfers can lead to increased latency and additional costs, making it less ideal.



storage3 is incorrect despite being in the same region as App1 (West US). Although it is of the BlockBlobStorage type, which supports block blobs, it is generally more expensive than BlobStorage or StorageV2, due to its premium performance characteristics. Given the requirement to minimize costs, BlockBlobStorage is not the optimal choice.



storage4 is incorrect as it is of the FileStorage type, which is intended for Azure File Shares rather than backups. Furthermore, it is located in East US, which is a different region from the web app, leading to potential additional latency and transfer costs.



Reference(s):

https://learn.microsoft.com/en-us/azure/backup/backup-overview

https://docs.microsoft.com/en-us/azure/storage/common/storage-account-overview

https://docs.microsoft.com/en-us/azure/storage/blobs/storage-blobs-introduction

https://docs.microsoft.com/en-us/azure/storage/blobs/premium-blob-faqs

Domain
Deploy and manage Azure compute resources
</details>

---

### Q43: In-Place Redundancy Conversion to Zone-Redundant Storage (ZRS)

- **Status:** ✅ **Correct** | **Domain:** `Deploy and manage Azure compute resources`
- **Outcome Verdict:** storage1 only is correct because it is an LRS account that can directly be converted to a ZRS account.

**Scenario Context:**
> You have three Azure storage accounts configured as follows:
> 
> storage1 — General-purpose v2 (StorageV2), Standard performance, Locally-redundant storage (LRS), Cool tier
> 
> storage2 — General-purpose v2 (StorageV2), Standard performance, Read-access geo-redundant storage (RA-GRS), Hot tier
> 
> storage3 — BlobStorage, Premium performance, Locally-redundant storage (LRS), Hot tier
> 
> You must identify which storage account can be changed to use zone-redundant storage (ZRS) replication.
> 
> Which storage account meets this requirement?
> 
> storage1 only
> 
> storage2 only

> [!IMPORTANT]
> **🎯 Core Engineering Rule & Boundary:**
> Direct, in-place conversion to Zone-Redundant Storage (ZRS) via Azure Portal or CLI is supported **exclusively for Locally-Redundant Storage (LRS)** in General-Purpose v2 accounts. Read-Access Geo-Redundant Storage (RA-GRS) cannot convert directly to ZRS (it must convert to LRS first, then ZRS). Legacy `BlobStorage` accounts do not support ZRS replication at all.

> [!WARNING]
> **⚠️ The Trap & Mental Model Flaw:**
> Assuming RA-GRS can be switched directly to ZRS in a single step, or that BlobStorage accounts support ZRS.

**Key AZ-104 Takeaway:** `Direct in-place conversion to ZRS is ONLY supported from **LRS** (in GPv2).`

<details>
<summary>🔍 <strong>Deep-Dive Technical Explanation & MS Learn Context</strong></summary>

storage1 only is correct because it is an LRS account that can directly be converted to a ZRS account.







storage2 only is incorrect because RA-GRS account cannot be directly converted to ZRS. However, it can be converted to LRS and then finally converted to ZRS. So technically, both Storage1 and Storage2 accounts can be converted to ZRS, but since we do not have "Storage1 and Storage2 only" as an option in the question, we are assuming it to be asking about direct conversion only.



storage3 is incorrect because BlobStorage accounts are not eligible for ZRS replication, regardless of their performance or replication settings.



storage2 and storage3 only is  incorrect answer here. Storage2 account is RA-GRS which cannot be converted to ZRS directly. Storage3  being a BlobStorage account is not supported for ZRS replication.



storage1, storage2, and storage3 are incorrect because only storage1 meets the criteria for direct conversion to ZRS.



Reference(s):

https://learn.microsoft.com/en-us/azure/storage/common/redundancy-migration?tabs=portal#changing-redundancy-configurationstorage-redundancy

Domain
Deploy and manage Azure compute resources
</details>

---

### Q59: Service-Scoped SAS Token Restrictions

- **Status:** ✅ **Correct** | **Domain:** `Implement and manage storage`
- **Outcome Verdict:** Table1 only is correct because the SAS policy shown in the exhibit explicitly grants permissions only for the Table service. This means that when connecting to the storage account using SAS1, the scope of access is restricted to Table-based resources, such as Table1. Other services, such as Blob or File (which include container1 and folder1, respectively), are not included in the SAS policy. Therefore, only Table1 is accessible for all permitted operations, including creating, reading, updating, and deleting (CRUD). Other services will not be visible or accessible when connecting using this SAS key.

**Scenario Context:**
> You have an Azure subscription that includes a user named User1 and a storage account named storage1.
> 
> The storage account contains the following resources:
> 
> A blob container named container1
> 
> A file share named folder1
> 
> A table named Table1
> 
> User1 is assigned the following roles on storage1:
> 
> Storage Blob Data Reader
> 
> Storage Table Data Contributor

> [!IMPORTANT]
> **🎯 Core Engineering Rule & Boundary:**
> When a Shared Access Signature is generated with `Allowed services: Table`, it permits access **only to the Table service** (e.g. `Table1`). Requests attempting to access Blob containers (`container1`) or File shares (`folder1`) are rejected with `403 Forbidden`.

> [!WARNING]
> **⚠️ The Trap & Mental Model Flaw:**
> Thinking the SAS token grants access to all containers in the account. SAS service scope is an absolute barrier.

**Key AZ-104 Takeaway:** `Table-only SAS token grants access to **Table1 only**.`

<details>
<summary>🔍 <strong>Deep-Dive Technical Explanation & MS Learn Context</strong></summary>

Table1 only is correct because the SAS policy shown in the exhibit explicitly grants permissions only for the Table service. This means that when connecting to the storage account using SAS1, the scope of access is restricted to Table-based resources, such as Table1. Other services, such as Blob or File (which include container1 and folder1, respectively), are not included in the SAS policy. Therefore, only Table1 is accessible for all permitted operations, including creating, reading, updating, and deleting (CRUD). Other services will not be visible or accessible when connecting using this SAS key.



Reference(s):

https://learn.microsoft.com/en-us/azure/storage/common/storage-configure-connection-string

https://learn.microsoft.com/en-us/azure/storage/common/storage-account-keys-manage?tabs=azure-portal

Domain
Implement and manage storage
</details>

---

### Q60: Storage Account Root Access Keys Scope

- **Status:** ✅ **Correct** | **Domain:** `Implement and manage storage`
- **Outcome Verdict:** Table1, folder1, and container1 is the correct answer because access via key1 refers to the use of a storage account access key, not a SAS token. Storage account keys act like root-level credentials and grant unrestricted full access to all services and data types in the storage account, including blobs (containers), files (file shares), and tables, regardless of the user's Azure RBAC roles. This means that even though User1 has limited RBAC roles, once they connect using the key, those restrictions are bypassed and they can read/write to all three resources.

**Scenario Context:**
> You have an Azure subscription that includes a user named User1 and a storage account named storage1.
> 
> The storage account contains the following resources:
> 
> A blob container named container1
> 
> A file share named folder1
> 
> A table named Table1
> 
> User1 is assigned the following roles on storage1:
> 
> Storage Blob Data Reader
> 
> Storage Table Data Contributor

> [!IMPORTANT]
> **🎯 Core Engineering Rule & Boundary:**
> A Storage Account Access Key (`key1` or `key2`) acts as a root credential, granting unrestricted administrative and data access to all storage services across the entire account: **Table1, folder1 (files), and container1 (blobs)**.

> [!WARNING]
> **⚠️ The Trap & Mental Model Flaw:**
> Thinking account keys are limited to certain services. Account keys are master keys to everything in the storage account.

**Key AZ-104 Takeaway:** `Storage Account Access Key (`key1`) grants full access to **Table1, folder1, and container1**.`

<details>
<summary>🔍 <strong>Deep-Dive Technical Explanation & MS Learn Context</strong></summary>

Table1, folder1, and container1 is the correct answer because access via key1 refers to the use of a storage account access key, not a SAS token. Storage account keys act like root-level credentials and grant unrestricted full access to all services and data types in the storage account, including blobs (containers), files (file shares), and tables, regardless of the user's Azure RBAC roles. This means that even though User1 has limited RBAC roles, once they connect using the key, those restrictions are bypassed and they can read/write to all three resources.



Reference(s):

https://learn.microsoft.com/en-us/azure/storage/common/storage-configure-connection-string

https://learn.microsoft.com/en-us/azure/storage/common/storage-sas-overview

Domain
Implement and manage storage
</details>

---

### Q61: Storage Lifecycle Management Supported Account Types

- **Status:** ❌ **Missed in Attempt 1** | **Domain:** `Implement and manage storage`
- **Outcome Verdict:** storage1, storage2, and storage3 is correct because all three storage account types—StorageV2, BlobStorage, and BlockBlobStorage—support lifecycle management policies for block blobs and append blobs. These policies enable automated tiering, deletion, and management of blob data to optimize costs and resource usage.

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
> storage1 only
> 
> storage2 only

> [!IMPORTANT]
> **🎯 Core Engineering Rule & Boundary:**
> Azure Blob Lifecycle Management rules are supported across **General-purpose v2 (`StorageV2`), legacy Blob storage (`BlobStorage`), and Premium Block Blob (`BlockBlobStorage`)** accounts. All three support automated tiering and deletion policies.

> [!WARNING]
> **⚠️ The Trap & Mental Model Flaw:**
> Candidates falsely believe that Premium BlockBlobStorage accounts or legacy BlobStorage accounts do not support lifecycle policies. They all support lifecycle rules (note: Premium block blobs support delete/snapshot rules, though not tiering to cool/archive).

**Key AZ-104 Takeaway:** `Lifecycle management is supported on **StorageV2, BlobStorage, and BlockBlobStorage** (all three!).`

<details>
<summary>🔍 <strong>Deep-Dive Technical Explanation & MS Learn Context</strong></summary>

storage1, storage2, and storage3 is correct because all three storage account types—StorageV2, BlobStorage, and BlockBlobStorage—support lifecycle management policies for block blobs and append blobs. These policies enable automated tiering, deletion, and management of blob data to optimize costs and resource usage.





Reference(s):

https://learn.microsoft.com/en-us/azure/storage/blobs/lifecycle-management-overview

Domain
Implement and manage storage
</details>

---

### Q62: Storage Accounts Supporting the Archive Access Tier

- **Status:** ❌ **Missed in Attempt 1** | **Domain:** `Implement and manage storage`
- **Outcome Verdict:** storage2 only is correct because only storage accounts configured with LRS (Locally Redundant Storage), GRS (Geo-Redundant Storage), or RA-GRS (Read-Access Geo-Redundant Storage) support moving blob data to the Archive access tier.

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
> storage1 only
> 
> Correct answer

> [!IMPORTANT]
> **🎯 Core Engineering Rule & Boundary:**
> The **Archive access tier is supported ONLY on storage accounts configured with LRS, GRS, or RA-GRS**!

**CRITICAL PLATFORM BOUNDARY:**
- **Zone-redundant storage (ZRS) and Geo-zone-redundant storage (GZRS) DO NOT SUPPORT THE ARCHIVE TIER!**
- `storage1` is GZRS $\to$ CANNOT use Archive tier!
- `storage3` is BlockBlobStorage with ZRS $\to$ CANNOT use Archive tier!
- `storage2` is BlobStorage with RA-GRS $\to$ **CAN use Archive tier!**

> [!WARNING]
> **⚠️ The Trap & Mental Model Flaw:**
> Candidates think ZRS or GZRS can tier to Archive. Microsoft Azure Storage does NOT support Archive tier in any ZRS or GZRS configuration! Only LRS, GRS, and RA-GRS can use Archive.

**Key AZ-104 Takeaway:** `Archive tier is ONLY supported on **LRS, GRS, and RA-GRS**. ZRS and GZRS do NOT support Archive!`

<details>
<summary>🔍 <strong>Deep-Dive Technical Explanation & MS Learn Context</strong></summary>

storage2 only is correct because only storage accounts configured with LRS (Locally Redundant Storage), GRS (Geo-Redundant Storage), or RA-GRS (Read-Access Geo-Redundant Storage) support moving blob data to the Archive access tier.



storage1 is incorrect because it is a StorageV2 account configured with GZRS (Geo-Zone-Redundant Storage), which does not support the Archive access tier.



storage3 is incorrect because it is a BlockBlobStorage account configured with ZRS (Zone-Redundant Storage), which does not support the Archive access tier.



Reference(s):

https://learn.microsoft.com/en-us/azure/storage/blobs/access-tiers-overview

Domain
Implement and manage storage
</details>

---

### Q63: AzCopy v10 Supported Storage Services

- **Status:** ❌ **Missed in Attempt 1** | **Domain:** `Implement and manage storage`
- **Outcome Verdict:** blob storage and file storage only is correct because AzCopy supports copying data to Blob storage and File storage, but not Table storage or Queue storage. AzCopy is specifically designed for transferring blob and file data efficiently within and across Azure storage accounts.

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
> 
> file storage and table storage only
> 

> [!IMPORTANT]
> **🎯 Core Engineering Rule & Boundary:**
> AzCopy v10 supports transferring data to and from **Blob storage** (block, page, append) and **File storage** (Azure Files shares). AzCopy v10 **DOES NOT SUPPORT Table storage or Queue storage**!

> [!WARNING]
> **⚠️ The Trap & Mental Model Flaw:**
> Assuming AzCopy is a universal tool for all 4 storage services. Tables and Queues are structured messaging/NoSQL data and cannot be transferred with AzCopy.

**Key AZ-104 Takeaway:** `AzCopy v10 supports **Blob storage and File storage only**.`

<details>
<summary>🔍 <strong>Deep-Dive Technical Explanation & MS Learn Context</strong></summary>

blob storage and file storage only is correct because AzCopy supports copying data to Blob storage and File storage, but not Table storage or Queue storage. AzCopy is specifically designed for transferring blob and file data efficiently within and across Azure storage accounts.

Reference(s):

https://learn.microsoft.com/en-us/azure/storage/common/storage-use-azcopy-v10?tabs=dnf

Domain
Implement and manage storage
</details>

---

### Q64: Azure ABAC (Attribute-Based Access Control) for Blobs

- **Status:** ✅ **Correct** | **Domain:** `Implement and manage storage`
- **Outcome Verdict:** a role assignment condition is correct because role assignment conditions in Azure can enforce granular access control based on blob index tags. By using conditions in role assignments, you can ensure that users are restricted to viewing only the blobs that match specific index tags. This is an advanced Azure Role-Based Access Control (RBAC) feature designed for fine-grained access control scenarios.

**Scenario Context:**
> An Azure Storage account stores approximately 10,000 blob objects and is accessed by several different users.
> 
> You must implement a solution that restricts visibility so that each user can list and access only certain blobs according to their assigned blob index tags.
> 
> What component or configuration should you implement to meet this requirement?
> 
> a stored access policy
> 
> a role assignment condition
> 
> just-in-time (JIT) virtual machine access
> 
> a shared access signature (SAS)

> [!IMPORTANT]
> **🎯 Core Engineering Rule & Boundary:**
> To restrict user visibility so each user can only list and access blobs that match their assigned blob index tags, use an **Azure RBAC Role Assignment Condition** (ABAC). Conditions evaluate attributes like `@Resource[Microsoft.Storage/storageAccounts/blobServices/containers/blobs/tags:Project] == @Principal[...]`.

> [!WARNING]
> **⚠️ The Trap & Mental Model Flaw:**
> Attempting to solve this with multiple SAS tokens or storage firewalls. ABAC role assignment conditions provide fine-grained, tag-based authorization.

**Key AZ-104 Takeaway:** `Restricting blob access by blob index tags requires an **Azure RBAC Role Assignment Condition**.`

<details>
<summary>🔍 <strong>Deep-Dive Technical Explanation & MS Learn Context</strong></summary>

a role assignment condition is correct because role assignment conditions in Azure can enforce granular access control based on blob index tags. By using conditions in role assignments, you can ensure that users are restricted to viewing only the blobs that match specific index tags. This is an advanced Azure Role-Based Access Control (RBAC) feature designed for fine-grained access control scenarios.



a stored access policy is incorrect because stored access policies are used in conjunction with Shared Access Signatures (SAS) to manage shared access over time, but they cannot enforce access based on blob index tags.



just-in-time (JIT) virtual machine access is incorrect because JIT VM access is designed to provide temporary access to virtual machines and has no relevance to blob access control or index tags.



a shared access signature (SAS) is incorrect because while SAS can provide temporary access to blobs, it cannot enforce blob index tag-based conditions for granular access control.



Reference(s):

https://learn.microsoft.com/en-us/azure/role-based-access-control/conditions-custom-security-attributes

https://docs.microsoft.com/en-us/azure/role-based-access-control/conditions-overview

https://docs.microsoft.com/en-us/azure/storage/blobs/storage-blob-index-how-to

https://docs.microsoft.com/en-us/azure/security-center/just-in-time-explained

Domain
Implement and manage storage
</details>

---

### Q86: Azure VM Backup File-Level Recovery Execution Target

- **Status:** ✅ **Correct** | **Domain:** `Implement and manage storage`
- **Outcome Verdict:** Any Windows computer that has Internet connectivity is the correct answer because Azure Backup supports file-level recovery from a VM backup even when the Azure Backup agent is not used. The recovery is performed by downloading and running a script provided by the portal, which mounts the backup snapshot as a virtual drive. This can be done on any supported Windows machine with internet access, allowing files to be copied to any desired location.

**Scenario Context:**
> You have an Azure subscription called Subscription1 that includes two virtual machines named VM1 and VM2, both running Windows Server 2016.
> 
> VM1 is protected with Azure Backup, configured to run daily backups without using the Azure Backup agent.
> 
> VM1 has been compromised by ransomware that encrypts data.
> 
> You need to restore data from the most recent backup of VM1.
> 
> To which of the following targets can you perform a file-level recovery for VM1?
> 
> VM1 only
> 
> VM1 or a new Azure virtual machine only
> 
> VM1 and VM2 only

> [!IMPORTANT]
> **🎯 Core Engineering Rule & Boundary:**
> When performing File-Level Recovery from an Azure VM backup (without the Azure Backup agent), the Azure portal generates and downloads an executable script (iSCSI mount script) and encryption passphrase. This script can be run on **any Windows computer that has Internet connectivity** to mount the recovery volume and copy out individual files.

> [!WARNING]
> **⚠️ The Trap & Mental Model Flaw:**
> Thinking the script can only be run on the original VM or an Azure VM. Any internet-connected Windows machine can mount the recovery point!

**Key AZ-104 Takeaway:** `File-level recovery script can run on **any Windows computer with internet connectivity**.`

<details>
<summary>🔍 <strong>Deep-Dive Technical Explanation & MS Learn Context</strong></summary>

Any Windows computer that has Internet connectivity is the correct answer because Azure Backup supports file-level recovery from a VM backup even when the Azure Backup agent is not used. The recovery is performed by downloading and running a script provided by the portal, which mounts the backup snapshot as a virtual drive. This can be done on any supported Windows machine with internet access, allowing files to be copied to any desired location.



Reference(s):

https://learn.microsoft.com/en-us/azure/backup/backup-azure-restore-files-from-vm

https://learn.microsoft.com/en-us/azure/backup/backup-azure-vms-introduction

Domain
Implement and manage storage
</details>

---

### Q87: Full VM Image Backup Restore Targets

- **Status:** ✅ **Correct** | **Domain:** `Implement and manage storage`
- **Outcome Verdict:** VM1 or a new Azure virtual machine only is the correct answer because when Azure Backup is used to back up a VM without using the Azure Backup agent, it performs a full image-level backup of the virtual machine. In the event of data loss (e.g., ransomware), the entire VM can be restored either to the original VM (VM1) or as a new Azure virtual machine from the latest recovery point. This method does not support file-level recovery to arbitrary machines unless the MARS agent is used, which is not applicable in this scenario.

**Scenario Context:**
> You have an Azure subscription called Subscription1 that includes two virtual machines named VM1 and VM2, both running Windows Server 2016.
> 
> VM1 is protected with Azure Backup, configured to run daily backups without using the Azure Backup agent.
> 
> VM1 has been compromised by ransomware that encrypts data.
> 
> You need to restore data from the most recent backup of VM1.
> 
> To which location can you restore the backup?
> 
> VM1 only
> 
> VM1 or a new Azure virtual machine only
> 
> VM1 and VM2 only

> [!IMPORTANT]
> **🎯 Core Engineering Rule & Boundary:**
> When restoring a full VM from an agentless Azure VM backup, the entire VM can be restored to: (1) **The original virtual machine (Replace Existing Disks)**, or (2) **A new Azure virtual machine** in the same region.

> [!WARNING]
> **⚠️ The Trap & Mental Model Flaw:**
> Thinking full VM restores can be targeted to on-premises Hyper-V directly or non-Azure hosts. Full VM restore targets the original VM or a new Azure VM.

**Key AZ-104 Takeaway:** `Full VM restore can restore to **VM1 (replace existing) or a new Azure virtual machine only**.`

<details>
<summary>🔍 <strong>Deep-Dive Technical Explanation & MS Learn Context</strong></summary>

VM1 or a new Azure virtual machine only is the correct answer because when Azure Backup is used to back up a VM without using the Azure Backup agent, it performs a full image-level backup of the virtual machine. In the event of data loss (e.g., ransomware), the entire VM can be restored either to the original VM (VM1) or as a new Azure virtual machine from the latest recovery point. This method does not support file-level recovery to arbitrary machines unless the MARS agent is used, which is not applicable in this scenario.



VM1 only is incorrect because Azure Backup allows restoring the VM to a new VM as well, not just to the original one.



VM1 and VM2 only is incorrect because Azure Backup does not allow restoring a VM backup to a different existing VM like VM2. Restores are limited to the original VM or a new one.



Any Windows computer that has Internet connectivity is incorrect because that type of file-level restore is only supported when using the Azure Backup agent (MARS) or the System Center DPM/MABS, which is not being used in this scenario.



Reference(s):

https://learn.microsoft.com/en-us/azure/backup/backup-azure-arm-restore-vms

https://learn.microsoft.com/en-us/azure/backup/backup-support-matrix-iaas

https://learn.microsoft.com/en-us/azure/backup/backup-azure-vms-introduction

Domain
Implement and manage storage
</details>

---

<a id="mod4"></a>
## Module 4: Azure Compute — Virtual Machines, Scale Sets (VMSS) & Proximity Placement

*Proximity Placement Groups (PPG) same-region constraint, ARM template multi-zone deployments, VMSS autoscale metric evaluation durations, VMSS DSC extensions with Publish-AzVMDscConfiguration, VM resizing downtime matrix, and cross-subscription VM move co-dependencies.*

### Q31: Proximity Placement Groups (PPG) Regional Constraints

- **Status:** ✅ **Correct** | **Domain:** `Implement and manage virtual networking`
- **Outcome Verdict:** PPG-West-01 only is the correct answer because a virtual machine scale set can only use a proximity placement group that is located in the same Azure region. Proximity placement groups are used to ensure that compute resources are placed physically close to each other within an Azure datacenter to minimize latency.

**Scenario Context:**
> You have an Azure subscription that includes the resources listed in the following table.
> 
> 
> You need to configure a proximity placement group for ScaleSet01.
> 
> Which proximity placement groups should you use?
> 
> PPG-West-01 only
> 
> PPG-West-01 and PPG-Central-02 only
> 
> PPG-Central-01 only
> 
> PPG-West-01, PPG-Central-01, and PPG-Central-02

> [!IMPORTANT]
> **🎯 Core Engineering Rule & Boundary:**
> A virtual machine or Virtual Machine Scale Set (VMSS) **can only be associated with a Proximity Placement Group (PPG) located in the exact same Azure region**! ScaleSet01 is in West US, so it can ONLY use `PPG-West-01`. Resource group membership does NOT matter.

> [!WARNING]
> **⚠️ The Trap & Mental Model Flaw:**
> Thinking PPGs must be in the same resource group, or that cross-region PPG association is possible. PPGs colocate compute hardware physically within a datacenter, so they are strictly regional.

**Key AZ-104 Takeaway:** `Compute resources and their Proximity Placement Group MUST be in the **same Azure region**.`

<details>
<summary>🔍 <strong>Deep-Dive Technical Explanation & MS Learn Context</strong></summary>

PPG-West-01 only is the correct answer because a virtual machine scale set can only use a proximity placement group that is located in the same Azure region. Proximity placement groups are used to ensure that compute resources are placed physically close to each other within an Azure datacenter to minimize latency.

In this scenario, ScaleSet01 is located in the West US region. Among the available proximity placement groups, only PPG-West-01 is also located in West US, making it the only valid option.

It is important to note that the proximity placement group and the virtual machine scale set do not need to be in the same resource group. They only need to exist in the same region.


PPG-West-01 and PPG-Central-02 only is incorrect because PPG-Central-02 is located in Central US, which does not match the West US region of ScaleSet01.

PPG-Central-01 only is incorrect because PPG-Central-01 is located in Central US, while ScaleSet01 is located in West US. Proximity placement groups must be in the same region as the compute resources that use them.

PPG-West-01, PPG-Central-01, and PPG-Central-02 is incorrect because only PPG-West-01 is located in the West US region required by ScaleSet01. The other proximity placement groups are located in Central US and therefore cannot be associated with the scale set.



Reference(s):

https://azure.microsoft.com/en-us/blog/introducing-proximity-placement-groups/

Domain
Implement and manage virtual networking
</details>

---

### Q33: Virtual Machine Modification Downtime Matrix

- **Status:** ✅ **Correct** | **Domain:** `Deploy and manage Azure compute resources`
- **Outcome Verdict:** Changing the size to D8s v3 is the correct answer here. Changing the size of a virtual machine in Azure requires it to be deallocated and then re-provisioned, which causes downtime. During the resizing process, VM1 will not be available, resulting in a temporary outage for the line-of-business application.

**Scenario Context:**
> You have an Azure subscription that includes a virtual machine named VM1, which hosts a line-of-business application that must remain available around the clock. VM1 has a single network interface, one managed disk, and is currently configured with the D4s v3 size.
> 
> You plan to apply the following modifications to VM1:
> 
> Resize the virtual machine to D8s v3.
> 
> Attach an additional 500-GB managed disk.
> 
> Install the Puppet Agent virtual machine extension.
> 
> Enable Desired State Configuration (DSC) management.
> 
> Which of these changes will result in downtime for VM1?
> 
> Adding the Puppet Agent extension.

> [!IMPORTANT]
> **🎯 Core Engineering Rule & Boundary:**
> Changing the size of a virtual machine (e.g., from D4s v3 to D8s v3) **requires deallocating, stopping, and reprovisioning the VM on a new hypervisor host**, causing downtime. Attaching managed data disks, installing VM extensions (Puppet), or enabling DSC management are completely online operations with zero downtime.

> [!WARNING]
> **⚠️ The Trap & Mental Model Flaw:**
> Thinking installing agent extensions or adding disks causes a reboot. Hot-attaching data disks and running VM extensions do not cause VM downtime.

**Key AZ-104 Takeaway:** `**Resizing a VM causes downtime**; attaching disks and installing extensions do NOT.`

<details>
<summary>🔍 <strong>Deep-Dive Technical Explanation & MS Learn Context</strong></summary>

Changing the size to D8s v3 is the correct answer here. Changing the size of a virtual machine in Azure requires it to be deallocated and then re-provisioned, which causes downtime. During the resizing process, VM1 will not be available, resulting in a temporary outage for the line-of-business application.



Adding the Puppet Agent extension is incorrect because adding an extension to a virtual machine does not require deallocation, so it does not cause downtime.



Attaching a 500-GB managed disk is incorrect because attaching an additional managed disk to a virtual machine can be done while the VM is running, and it does not cause downtime.



Enabling Desired State Configuration Management is incorrect because enabling Desired State Configuration (DSC) does not require the virtual machine to be stopped or deallocated, so it does not cause downtime.



Reference(s):

https://learn.microsoft.com/en-us/azure/virtual-machines/resize-vm

https://azure.microsoft.com/en-us/blog/resize-virtual-machines

Domain
Deploy and manage Azure compute resources
</details>

---

### Q35: ARM Template Multi-Zone Deployment VNet Connectivity

- **Status:** ❌ **Missed in Attempt 1** | **Domain:** `Implement and manage virtual networking`
- **Outcome Verdict:** True is the correct answer here. VM1 and VM2 can connect to VNET1 as they both have network interfaces (VM1-NI and VM2-NI) explicitly linked to VNET1 within the same location, "East US 2." This configuration ensures that both virtual machines are part of VNET1 and can communicate within this virtual network.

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
>   ],
>   "properties": {
>     "hardwareProfile": {

> [!IMPORTANT]
> **🎯 Core Engineering Rule & Boundary:**
> In Azure, **Virtual Networks are regional constructs** that span all Availability Zones within that region. In an ARM template where VM1 has `"zones": "1"` and VM2 has `"zones": "2"`, both VMs can attach their network interfaces to the same subnet in `VNet1` in East US 2. Statement: "VM1 and VM2 can connect to VNet1" is **True**.

> [!WARNING]
> **⚠️ The Trap & Mental Model Flaw:**
> Assuming Availability Zones require isolated VNets or that cross-zone NIC attachment to a single VNet is invalid. Subnets and VNets natively span all 3 zones in a region.

**Key AZ-104 Takeaway:** `Virtual Networks span all availability zones in a region; multi-zone VMs connect to the same VNet seamlessly.`

<details>
<summary>🔍 <strong>Deep-Dive Technical Explanation & MS Learn Context</strong></summary>

True is the correct answer here. VM1 and VM2 can connect to VNET1 as they both have network interfaces (VM1-NI and VM2-NI) explicitly linked to VNET1 within the same location, "East US 2." This configuration ensures that both virtual machines are part of VNET1 and can communicate within this virtual network.



Reference(s):

https://learn.microsoft.com/en-us/azure/virtual-network/virtual-network-vnet-plan-design

Domain
Implement and manage virtual networking
</details>

---

### Q36: ARM Template Zonal Property Syntax

- **Status:** ✅ **Correct** | **Domain:** `Implement and manage storage`
- **Outcome Verdict:** True is the correct answer here. In the ARM template, VM1 is assigned to "zones": "1" and VM2 to "zones": "2", which places them in separate availability zones within the same Azure region. This configuration ensures that if one datacenter within the region becomes unavailable, the other virtual machine in a different zone remains operational. Azure's availability zones are designed to protect against datacenter-level failures, providing high availability by distributing resources across multiple zones within a region.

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
>   ],
>   "properties": {
>     "hardwareProfile": {

> [!IMPORTANT]
> **🎯 Core Engineering Rule & Boundary:**
> When an ARM template specifies `"zones": "1"`, VM1 is deployed directly into Availability Zone 1. Statement: "VM1 is deployed in Availability Zone 1" is **True**.

> [!WARNING]
> **⚠️ The Trap & Mental Model Flaw:**
> None — straightforward template parameter interpretation.

**Key AZ-104 Takeaway:** ``"zones": "1"` assigns the VM to Availability Zone 1.`

<details>
<summary>🔍 <strong>Deep-Dive Technical Explanation & MS Learn Context</strong></summary>

True is the correct answer here. In the ARM template, VM1 is assigned to "zones": "1" and VM2 to "zones": "2", which places them in separate availability zones within the same Azure region. This configuration ensures that if one datacenter within the region becomes unavailable, the other virtual machine in a different zone remains operational. Azure's availability zones are designed to protect against datacenter-level failures, providing high availability by distributing resources across multiple zones within a region.



Reference(s):

https://learn.microsoft.com/en-us/azure/reliability/availability-zones-overview?tabs=azure-cli

Domain
Implement and manage storage
</details>

---

### Q37: ARM Template Multi-Zone Fault Domain Separation

- **Status:** ✅ **Correct** | **Domain:** `Implement and manage storage`
- **Outcome Verdict:** False is the correct answer here. Although VM1 and VM2 are placed in different availability zones within the East US 2 region, they are still limited to that specific region. If the entire East US 2 region becomes unavailable, both virtual machines will be affected, resulting in downtime for the application hosted on them. Availability zones provide resilience within a region, but they do not protect against a full regional outage.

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
>   ],
>   "properties": {
>     "hardwareProfile": {

> [!IMPORTANT]
> **🎯 Core Engineering Rule & Boundary:**
> VM1 is deployed in Zone 1 and VM2 is deployed in Zone 2. Therefore, they are in physically separate availability zones with independent power, cooling, and networking. Statement: "VM1 and VM2 are in the same availability zone" is **False**.

> [!WARNING]
> **⚠️ The Trap & Mental Model Flaw:**
> Confusing Availability Zones with Fault Domains inside an Availability Set.

**Key AZ-104 Takeaway:** `VMs in Zone 1 and Zone 2 are in distinct availability zones.`

<details>
<summary>🔍 <strong>Deep-Dive Technical Explanation & MS Learn Context</strong></summary>

False is the correct answer here. Although VM1 and VM2 are placed in different availability zones within the East US 2 region, they are still limited to that specific region. If the entire East US 2 region becomes unavailable, both virtual machines will be affected, resulting in downtime for the application hosted on them. Availability zones provide resilience within a region, but they do not protect against a full regional outage.



Reference(s):

https://learn.microsoft.com/en-us/azure/reliability/availability-zones-overview?tabs=azure-cli

Domain
Implement and manage storage
</details>

---

### Q38: VMSS Autoscale Metric Evaluation Duration (Scale-Out)

- **Status:** ✅ **Correct** | **Domain:** `Deploy and manage Azure compute resources`
- **Outcome Verdict:** 3 is the correct answer here. Given that the CPU utilization is 90% for 15 minutes, which is above the scale-out threshold of 75%, the scale set will evaluate this sustained high CPU usage after the 10-minute duration set for scale-out. Since the threshold has been exceeded, the scale set will add 1 instance as specified in the "Number of instances to increase by" setting. Therefore, starting with two instances at 9:00 AM, the scale set will have three instances running by 9:15 AM.

**Scenario Context:**
> You have an Azure subscription in which a virtual machine scale set is deployed with the following scaling configuration:
> 
> Initial instance count: 2
> 
> Scaling policy: Custom
> 
> Minimum number of instances: 1
> 
> Maximumnumber of  instances: 10
> 
> Scale-out settings:
> 
> CPU Threshold: 75%
> 
> Duration in minutes: 10 minutes

> [!IMPORTANT]
> **🎯 Core Engineering Rule & Boundary:**
> Autoscale rule: Scale out by 1 instance when average CPU > 80% for 10 minutes. If average CPU utilization is 90% for 15 minutes, the condition (>80% for at least 10 minutes) is satisfied. Starting from 2 default instances, the scale set scales out by 1 to **3 instances**.

> [!WARNING]
> **⚠️ The Trap & Mental Model Flaw:**
> Thinking it scales out multiple times during the same window. Autoscale respects the scale increment (+1) and enters cool-down.

**Key AZ-104 Takeaway:** `Sustained CPU above threshold for the evaluation window triggers a +1 scale-out ($2 \to 3$).`

<details>
<summary>🔍 <strong>Deep-Dive Technical Explanation & MS Learn Context</strong></summary>

3 is the correct answer here. Given that the CPU utilization is 90% for 15 minutes, which is above the scale-out threshold of 75%, the scale set will evaluate this sustained high CPU usage after the 10-minute duration set for scale-out. Since the threshold has been exceeded, the scale set will add 1 instance as specified in the "Number of instances to increase by" setting. Therefore, starting with two instances at 9:00 AM, the scale set will have three instances running by 9:15 AM.



Reference(s):

https://docs.microsoft.com/en-us/azure/virtual-machine-scale-sets/overview

https://docs.microsoft.com/en-us/azure/virtual-machine-scale-sets/virtual-machine-scale-sets-autoscale-overview

https://docs.microsoft.com/en-us/azure/virtual-machine-scale-sets/virtual-machine-scale-sets-autoscale-portal

Domain
Deploy and manage Azure compute resources
</details>

---

### Q39: VMSS Autoscale Metric Evaluation (Scale-In)

- **Status:** ✅ **Correct** | **Domain:** `Deploy and manage Azure compute resources`
- **Outcome Verdict:** 1 is the correct answer.

**Scenario Context:**
> You have an Azure subscription in which a virtual machine scale set is deployed with the following scaling configuration:
> 
> Initial instance count: 2
> 
> Scaling policy: Custom
> 
> Minimum number of instances: 1
> 
> Maximumnumber of  instances: 10
> 
> Scale-out settings:
> 
> CPU Threshold: 75%
> 
> Duration in minutes: 10 minutes

> [!IMPORTANT]
> **🎯 Core Engineering Rule & Boundary:**
> Autoscale rule: Scale in by 1 instance when average CPU < 30% for 10 minutes. If CPU drops to 20% for 15 minutes, it decrements instance count by 1 (down to minimum instance count).

> [!WARNING]
> **⚠️ The Trap & Mental Model Flaw:**
> Overlooking minimum instance count limits.

**Key AZ-104 Takeaway:** `Sustained metric drop below scale-in threshold triggers a -1 scale-in.`

<details>
<summary>🔍 <strong>Deep-Dive Technical Explanation & MS Learn Context</strong></summary>

1 is the correct answer.

Based on this information, at 11:00 AM, there will be 1 virtual machine instance running.

At 10:00 AM, the scale set has five virtual machine instances running, and CPU utilization falls to less than 15% for 60 minutes, which is below the scale-in CPU threshold of 25%. With the default scale-in duration set to 10 minutes, the scale set will evaluate the CPU utilization every 10 minutes during the 60-minute period and determine that it is below the scale-in threshold.


If the CPU utilization remains below 15% continuously for 60 minutes, the autoscale mechanism will evaluate the conditions every 10 minutes. Each time the condition is met, it will decrease the instance count by 1, subject to the minimum instance limit.

Assuming the minimum number of instances is set to 1, the scaling would proceed as follows:

10:10 AM: Decrease to 4 instances

10:20 AM: Decrease to 3 instances

10:30 AM: Decrease to 2 instances

10:40 AM: Decrease to 1 instance

10:50 AM: No further decrease (minimum limit reached)

11:00 AM: No change

Therefore, at 11:00 AM, you will have 1 virtual machine instance running.



Reference(s):

https://docs.microsoft.com/en-us/azure/virtual-machine-scale-sets/overview

https://docs.microsoft.com/en-us/azure/virtual-machine-scale-sets/virtual-machine-scale-sets-autoscale-overview

https://docs.microsoft.com/en-us/azure/virtual-machine-scale-sets/virtual-machine-scale-sets-autoscale-portal

Domain
Deploy and manage Azure compute resources
</details>

---

### Q68: VMSS Software Bootstrapping via ARM Template & DSC

- **Status:** ❌ **Missed in Attempt 1** | **Domain:** `Deploy and manage Azure compute resources`
- **Outcome Verdict:** a Desired State Configuration (DSC) extension is the correct answer because the DSC extension allows you to define a desired state configuration for virtual machines in a scale set. This configuration can include installing and configuring software like NGINX on all virtual machines automatically after deployment.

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
> the Publish-AzVMDscConfiguration cmdlet
> 
> Your selection is incorrect

> [!IMPORTANT]
> **🎯 Core Engineering Rule & Boundary:**
> To ensure NGINX is automatically installed on all Windows Server 2022 VMs in a Virtual Machine Scale Set post-ARM deployment, configure a **Desired State Configuration (DSC) extension** and upload/publish the configuration package using PowerShell cmdlet **`Publish-AzVMDscConfiguration`**.

> [!WARNING]
> **⚠️ The Trap & Mental Model Flaw:**
> Confusing DSC with Custom Script Extensions or guessing non-existent packaging cmdlets. `Publish-AzVMDscConfiguration` packages DSC scripts into `.zip`, uploads to storage, and generates the SAS URL for VMSS deployment.

**Key AZ-104 Takeaway:** `Publish DSC configuration packages to Azure Storage using **`Publish-AzVMDscConfiguration`**.`

<details>
<summary>🔍 <strong>Deep-Dive Technical Explanation & MS Learn Context</strong></summary>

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

### Q76: App Service Plan Scaling Capacity Eligibility

- **Status:** ✅ **Correct** | **Domain:** `Deploy and manage Azure compute resources`
- **Outcome Verdict:** ASP2, ASP3, and ASP4 only is correct. The question asks which App Service plans support rule-based scale out, which refers specifically to autoscale—the ability to automatically increase or decrease the number of instances based on predefined rules, such as CPU usage, memory load, or a schedule.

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
> Operating system: Windows
> 
> Pricing tier: Premium v3

> [!IMPORTANT]
> **🎯 Core Engineering Rule & Boundary:**
> App Service Plans that support scaling out to multiple instances: Standard tier (ASP2, S1) and Premium tier (ASP3/ASP4, P1v3). Basic tier (ASP1, B1) supports manual scale up/out to a maximum of 3 instances, but does not support autoscale.

> [!WARNING]
> **⚠️ The Trap & Mental Model Flaw:**
> Confusing pricing tier capabilities.

**Key AZ-104 Takeaway:** `Production scale-out and autoscale are supported on Standard (S1+) and Premium (P1v2/v3) plans.`

<details>
<summary>🔍 <strong>Deep-Dive Technical Explanation & MS Learn Context</strong></summary>

ASP2, ASP3, and ASP4 only is correct. The question asks which App Service plans support rule-based scale out, which refers specifically to autoscale—the ability to automatically increase or decrease the number of instances based on predefined rules, such as CPU usage, memory load, or a schedule.


According to Microsoft documentation:

Autoscale is not supported in the Basic (B1) pricing tier. While Basic plans support manual scale-out (up to 3 instances), they do not support rule-based scaling.

Standard (S1) and Premium v3 plans do support autoscale, allowing automatic instance management based on defined rules and schedules.


Therefore, ASP2, ASP3, and ASP4 all support rule-based scale out, while ASP1 does not.



Reference(s.):

https://learn.microsoft.com/en-us/azure/azure-monitor/autoscale/autoscale-get-started

https://learn.microsoft.com/en-us/azure/app-service/manage-automatic-scaling?tabs=azure-portal

https://learn.microsoft.com/en-us/azure/app-service/manage-scale-up

https://learn.microsoft.com/en-us/azure/azure-monitor/autoscale/autoscale-overview

Domain
Deploy and manage Azure compute resources
</details>

---

### Q80: Cross-Subscription Virtual Machine Move Co-Dependencies

- **Status:** ✅ **Correct** | **Domain:** `Deploy and manage Azure compute resources`
- **Outcome Verdict:** VM1, Disk1, NetInt1, and VNet1 is the correct answer here. When you move a virtual machine (VM1) to another subscription, all its associated dependent resources must be moved as well. This includes the OS disk (Disk1), the network interface (NetInt1), and the virtual network (VNet1). Azure requires that all dependent resources are part of the move operation to ensure the VM remains functional in the target subscription. If any dependency, like the NIC or virtual network, is left behind, the VM will lose connectivity or fail validation during the move.

**Scenario Context:**
> You have two Azure subscriptions named Sub1 and Sub2.
> 
> In Sub1, there is a virtual machine named VM1 and a storage account named storage1.
> 
> The virtual machine VM1 is associated with the following resources:
> 
> Disk1, which is the operating system disk for VM1
> 
> NetInt1, which is the network interface attached to VM1
> 
> VNet1, which is the virtual network that VM1 connects to
> 
> You need to move VM1 from Sub1 to Sub2.
> 
> Which of the associated resources must you move to Sub2 to complete this task?

> [!IMPORTANT]
> **🎯 Core Engineering Rule & Boundary:**
> When moving a virtual machine (VM1) from Sub1 to Sub2, Azure Resource Manager requires that **all dependent resources move together in the same operation**: **VM1, its OS Disk (Disk1), any attached Data Disks, attached Network Interfaces (NetInt1), and the Virtual Network (VNet1)**.

> [!WARNING]
> **⚠️ The Trap & Mental Model Flaw:**
> Attempting to move only VM1 and Disk1 while leaving the NIC or VNet in the source subscription. ARM blocks VM moves if the attached NIC or VNet is left behind!

**Key AZ-104 Takeaway:** `Cross-subscription VM moves require moving **VM + OS Disk + Data Disks + NIC + VNet** together.`

<details>
<summary>🔍 <strong>Deep-Dive Technical Explanation & MS Learn Context</strong></summary>

VM1, Disk1, NetInt1, and VNet1 is the correct answer here. When you move a virtual machine (VM1) to another subscription, all its associated dependent resources must be moved as well. This includes the OS disk (Disk1), the network interface (NetInt1), and the virtual network (VNet1). Azure requires that all dependent resources are part of the move operation to ensure the VM remains functional in the target subscription. If any dependency, like the NIC or virtual network, is left behind, the VM will lose connectivity or fail validation during the move.



Reference(s.):

https://learn.microsoft.com/en-us/azure/azure-resource-manager/management/move-resource-group-and-subscription#virtual-machines

https://learn.microsoft.com/en-us/azure/virtual-machines/network-overview

Domain
Deploy and manage Azure compute resources
</details>

---

<a id="mod5"></a>
## Module 5: Containers & Serverless — ACR, ACI, Container Apps & App Service

*Container platform OS matrix (ACI/App Service = Linux & Windows; ACA = Linux only), ACI multi-container group Linux-only restriction, ACI persistent Azure Files mounts, ACR Content Trust, App Service zone redundancy on Premium v2/v3, App Service slot swap rollback, and App Service backup to storage with _backup.filter.*

### Q14: Container Runtime OS Support — Windows Containers

- **Status:** ✅ **Correct** | **Domain:** `Deploy and manage Azure compute resources`
- **Outcome Verdict:** Azure Container Instances and App Services only is the correct answer because Image1 is based on Windows Server, and Azure Container Instances (ACI) and Azure App Service support Windows-based containers. Azure Container Apps, however, only supports Linux-based containers, so it cannot be used to run Image1.

**Scenario Context:**
> You have an Azure subscription that includes the container images listed below:
> 
> Image1: Built on Windows Server
> 
> Image2: Built on Linux
> 
> You plan to deploy containers by using the following Azure services:
> 
> Azure Container Instances
> 
> Azure Container Apps
> 
> Azure App Service
> 
> Based on the supported operating systems for each service,  which of the listed Azure services can be used to run Image1?

> [!IMPORTANT]
> **🎯 Core Engineering Rule & Boundary:**
> Which Azure container services support running **Windows** container images? **Azure Container Instances (ACI)** and **Azure App Service (Web App for Containers)** only. **Azure Container Apps (ACA) DOES NOT SUPPORT Windows containers** (Linux only)!

> [!WARNING]
> **⚠️ The Trap & Mental Model Flaw:**
> Assuming Azure Container Apps supports both OS platforms like ACI. ACA is strictly a Linux container hosting platform!

**Key AZ-104 Takeaway:** `Windows containers are supported on **ACI and App Service only** (NOT Azure Container Apps).`

<details>
<summary>🔍 <strong>Deep-Dive Technical Explanation & MS Learn Context</strong></summary>

Azure Container Instances and App Services only is the correct answer because Image1 is based on Windows Server, and Azure Container Instances (ACI) and Azure App Service support Windows-based containers. Azure Container Apps, however, only supports Linux-based containers, so it cannot be used to run Image1.



 





Azure Container Instances only is incorrect because Azure App Service also supports Windows-based containers, making it a valid option for running Image1.



Azure Container Apps only is incorrect because Azure Container Apps does not support Windows-based containers; it only supports Linux-based containers.



Azure Container Apps and App Services only is incorrect because Azure Container Apps does not support Windows-based containers.



Azure Container Instances, Azure Container Apps, and App Services is incorrect because Azure Container Apps does not support Windows-based containers, so it cannot be used to run Image1.



Reference(s):

https://learn.microsoft.com/en-us/azure/container-instances/container-instances-overview

https://learn.microsoft.com/en-us/azure/container-apps/containers

https://learn.microsoft.com/en-us/azure/app-service/overview

Domain
Deploy and manage Azure compute resources
</details>

---

### Q15: Container Runtime OS Support — Linux Containers

- **Status:** ✅ **Correct** | **Domain:** `Deploy and manage Azure compute resources`
- **Outcome Verdict:** Azure Container Instances, Azure Container Apps, and App Services is the correct answer because Image2 is based on Linux, and all three services — Azure Container Instances (ACI), Azure Container Apps, and Azure App Service — support Linux-based containers. Therefore, Image2 can run on any of these services.

**Scenario Context:**
> You have an Azure subscription that includes the container images listed below:
> 
> Image1: Built on Windows Server
> 
> Image2: Built on Linux
> 
> You plan to deploy containers by using the following Azure services:
> 
> Azure Container Instances
> 
> Azure Container Apps
> 
> Azure App Service
> 
> Based on the supported operating systems for each service,  which of the listed Azure services can be used to run Image2?

> [!IMPORTANT]
> **🎯 Core Engineering Rule & Boundary:**
> Which Azure container services support running **Linux** container images? **Azure Container Instances (ACI), Azure Container Apps (ACA), and Azure App Service** (all three!).

> [!WARNING]
> **⚠️ The Trap & Mental Model Flaw:**
> None — Linux containers are the universal standard supported across all Azure container offerings.

**Key AZ-104 Takeaway:** `Linux containers are supported on **ACI, ACA, and App Service**.`

<details>
<summary>🔍 <strong>Deep-Dive Technical Explanation & MS Learn Context</strong></summary>

Azure Container Instances, Azure Container Apps, and App Services is the correct answer because Image2 is based on Linux, and all three services — Azure Container Instances (ACI), Azure Container Apps, and Azure App Service — support Linux-based containers. Therefore, Image2 can run on any of these services.



Azure Container Instances only is incorrect because both Azure Container Apps and Azure App Service also support Linux-based containers, making them valid options for running Image2.



Azure Container Apps only is incorrect because Azure Container Instances and Azure App Service can also run Linux-based containers, so this option is too restrictive.



Azure Container Instances and App Services only is incorrect because Azure Container Apps also supports Linux-based containers, making it another valid option for Image2.



Azure Container Apps and App Services only is incorrect because Azure Container Instances is also capable of running Linux-based containers.



Reference(s):

https://learn.microsoft.com/en-us/azure/container-instances/container-instances-overview

https://learn.microsoft.com/en-us/azure/container-apps/containers

https://learn.microsoft.com/en-us/azure/app-service/overview

Domain
Deploy and manage Azure compute resources
</details>

---

### Q18: Azure Container Registry (ACR) Cryptographic Signing & Content Trust

- **Status:** ❌ **Missed in Attempt 1** | **Domain:** `Deploy and manage Azure compute resources`
- **Outcome Verdict:** Enable content trust is the correct answer here. To ensure that you can push and pull signed container images in ContReg1, you need to enable content trust. Content trust ensures that the integrity of the images is maintained by verifying that the images are signed and have not been tampered with. This allows only trusted and signed images to be pushed and pulled from the registry.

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
> Correct answer
> Enable content trust.

> [!IMPORTANT]
> **🎯 Core Engineering Rule & Boundary:**
> To ensure container images pushed to and pulled from an Azure Container Registry are cryptographically signed and verified for provenance, you must **Enable Content Trust** (powered by the Docker Notary framework).

> [!WARNING]
> **⚠️ The Trap & Mental Model Flaw:**
> Choosing Customer-Managed Keys (CMK) or Connected Registry. CMK encrypts data at rest; Content Trust signs and verifies container image tags.

**Key AZ-104 Takeaway:** `Cryptographic image signing in ACR is achieved by enabling **Content Trust**.`

<details>
<summary>🔍 <strong>Deep-Dive Technical Explanation & MS Learn Context</strong></summary>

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

### Q28: App Service Regional VNet Integration

- **Status:** ✅ **Correct** | **Domain:** `Implement and manage virtual networking`
- **Outcome Verdict:** Connect webapp1 to VNET1 is the correct answer because, to enable direct network communication between the Azure web app (webapp1) and the virtual machine (VM1) hosting the MySQL database, the web app needs to be integrated with the same virtual network (VNET1). This integration allows webapp1 to access VM1 over the private network, ensuring secure and seamless connectivity to the database.

**Scenario Context:**
> You have an Azure web app named webapp1. You also have a virtual network named VNET1 and an Azure virtual machine named VM1 that hosts a MySQL database. VM1 is connected to VNET1.
> 
> You must ensure that webapp1 can access the data stored on VM1.
> 
> What action should you take?
> 
> Connect webapp1 to VNET1.
> 
> Set up an internal load balancer.
> 
> Configure virtual network peering between VNET1 and another virtual network.
> 
> Deploy an Azure Application Gateway.

> [!IMPORTANT]
> **🎯 Core Engineering Rule & Boundary:**
> To grant an Azure App Service web app private network access to virtual machines and resources inside `VNET1`, configure **Regional VNet Integration** connecting the app to a dedicated delegated subnet in `VNET1`.

> [!WARNING]
> **⚠️ The Trap & Mental Model Flaw:**
> Deploying an App Service Environment (ASE) when multi-tenant Regional VNet Integration satisfies the requirement at far lower cost.

**Key AZ-104 Takeaway:** `Connect App Service to VNet1 via **Regional VNet Integration**.`

<details>
<summary>🔍 <strong>Deep-Dive Technical Explanation & MS Learn Context</strong></summary>

Connect webapp1 to VNET1 is the correct answer because, to enable direct network communication between the Azure web app (webapp1) and the virtual machine (VM1) hosting the MySQL database, the web app needs to be integrated with the same virtual network (VNET1). This integration allows webapp1 to access VM1 over the private network, ensuring secure and seamless connectivity to the database.



Set up an internal load balancer is incorrect because a load balancer manages traffic distribution but does not enable direct network connectivity between web apps and VMs.



Configure virtual network peering between VNET1 and another virtual network is incorrect because peering with another virtual network does not directly enable webapp1 to access VM1; webapp1 must be connected to VNET1 itself.



Deploy an Azure Application Gateway is incorrect because an Application Gateway manages HTTP/S traffic to web applications, not private connectivity between a web app and a VM in a virtual network.



Reference(s):

https://docs.microsoft.com/en-us/azure/app-service/web-sites-integrate-with-vnet

Domain
Implement and manage virtual networking
</details>

---

### Q29: App Service Native Backup Storage Architecture

- **Status:** ❌ **Missed in Attempt 1** | **Domain:** `Implement and manage storage`
- **Outcome Verdict:** An Azure Storage account is the correct answer because Azure App Service backups require an Azure Storage account to store the backup data. When configuring the backup, you can specify which files and folders to include or exclude, allowing you to exclude TempFolder from the backup of WebApp1.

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
> 
> A resource group

> [!IMPORTANT]
> **🎯 Core Engineering Rule & Boundary:**
> Azure App Service native backup requires an **Azure Storage account** (General-Purpose v2) with a blob container and SAS URL to store backup archives. It does NOT use a Recovery Services Vault or Azure Backup Vault.

> [!WARNING]
> **⚠️ The Trap & Mental Model Flaw:**
> Instinctively selecting Recovery Services Vault or Backup Vault. App Service backups write `.zip` snapshots directly to an Azure Storage blob container.

**Key AZ-104 Takeaway:** `App Service native backups require an **Azure Storage account**, NOT a backup vault.`

<details>
<summary>🔍 <strong>Deep-Dive Technical Explanation & MS Learn Context</strong></summary>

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

### Q30: App Service Backup Directory Exclusion via _backup.filter

- **Status:** ❌ **Missed in Attempt 1** | **Domain:** `Implement and manage storage`
- **Outcome Verdict:** A _backup.filter file is the correct answer because, in Azure App Service, you can exclude specific files or directories from a backup by creating a _backup.filter file in the root directory of the app. This file allows you to specify any files or directories that should be excluded from the backup, such as TempFolder.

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
> 
> A WebJob

> [!IMPORTANT]
> **🎯 Core Engineering Rule & Boundary:**
> To exclude specific directories or files (e.g. `TempFolder`) from an Azure App Service native backup, create a **`_backup.filter`** text file placed in the web app root directory (`D:\home\site\wwwroot\`). Each line in this file specifies a path to skip during backup.

> [!WARNING]
> **⚠️ The Trap & Mental Model Flaw:**
> Attempting to configure exclusions in the Azure portal backup GUI (no such GUI option exists) or application settings.

**Key AZ-104 Takeaway:** `Exclude directories from App Service backups by creating a **`_backup.filter`** file in the web app root.`

<details>
<summary>🔍 <strong>Deep-Dive Technical Explanation & MS Learn Context</strong></summary>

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

### Q32: Enabling App Service Deployment Staging Slots

- **Status:** ✅ **Correct** | **Domain:** `Implement and manage virtual networking`
- **Outcome Verdict:** From Plan1, scale up the App Service plan is the correct answer here. To create a staging slot for an Azure App Service plan, it must be in the Standard, Premium, or higher pricing tier. Since staging slots are not available for the Free, Shared, or Basic tiers, the solution here is to scale up Plan1 to a tier that supports deployment slots. This will allow you to create a staging slot for testing or other purposes without affecting the production slot.

**Scenario Context:**
> You create an App Service plan named Plan1 and an Azure web app named webapp1. You notice that the option to create a staging slot is currently unavailable.
> 
> You need to create a staging slot for Plan1.
> 
> What should you do first?
> 
> From Plan1, scale up the App Service plan.
> 
> From Plan1, scale out the App Service plan.
> 
> From webapp1, add a custom domain.
> 
> From webapp1, modify the Application settings.

> [!IMPORTANT]
> **🎯 Core Engineering Rule & Boundary:**
> Deployment slots (staging slots) are only supported on the **Standard, Premium, and Isolated** pricing tiers. If an App Service plan is on Free, Shared, or Basic, staging slots are unavailable. To enable them, you must **scale up the App Service plan** to Standard (S1+) or Premium.

> [!WARNING]
> **⚠️ The Trap & Mental Model Flaw:**
> Scaling out (adding instances) does not change the pricing tier or unlock deployment slots. You must scale UP.

**Key AZ-104 Takeaway:** `Deployment slots require scaling up to **Standard (S1+) or Premium**.`

<details>
<summary>🔍 <strong>Deep-Dive Technical Explanation & MS Learn Context</strong></summary>

From Plan1, scale up the App Service plan is the correct answer here. To create a staging slot for an Azure App Service plan, it must be in the Standard, Premium, or higher pricing tier. Since staging slots are not available for the Free, Shared, or Basic tiers, the solution here is to scale up Plan1 to a tier that supports deployment slots. This will allow you to create a staging slot for testing or other purposes without affecting the production slot.






From Plan1, scale out the App Service plan is incorrect because scaling out increases the number of instances within the same tier but does not change the tier itself. To enable staging slots, you need to change the tier by scaling up.



From webapp1, add a custom domain is incorrect because adding a custom domain does not impact the ability to create a staging slot.



From webapp1, modify the Application settings is incorrect because modifying application settings does not affect the availability of staging slots, which is determined by the App Service plan tier.



Reference(s):

https://learn.microsoft.com/en-us/azure/app-service/deploy-staging-slots

Domain
Implement and manage virtual networking
</details>

---

### Q34: Persistent File Storage for Azure Container Instances (ACI)

- **Status:** ❌ **Missed in Attempt 1** | **Domain:** `Implement and manage storage`
- **Outcome Verdict:** Azure Files is the correct answer because it provides a fully managed SMB file share that can be mounted by Azure container instances as persistent storage. This is essential for scenarios like running Microsoft SQL Server in a container, where data needs to persist across container restarts. However, it is important to note that volume mounting, including Azure Files, is currently only supported for Linux-based Azure container instances. Therefore, this solution assumes that mssqlimage01 is a Linux container image running SQL Server for Linux (which is fully supported).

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
> Azure Table storage
> 
> Correct answer

> [!IMPORTANT]
> **🎯 Core Engineering Rule & Boundary:**
> Azure Container Instances (ACI) supports mounting persistent external volumes exclusively via **Azure Files (SMB/NFS)**. ACI cannot mount Azure Blob, Table, or Queue storage as a native POSIX/Windows directory volume.

> [!WARNING]
> **⚠️ The Trap & Mental Model Flaw:**
> Selecting Azure Blob Storage because it is common for unstructured data. ACI does NOT support mounting blob containers as filesystem volumes natively.

**Key AZ-104 Takeaway:** `ACI mounts persistent volumes using **Azure Files** (SMB).`

<details>
<summary>🔍 <strong>Deep-Dive Technical Explanation & MS Learn Context</strong></summary>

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

### Q40: ACI Multi-Container Groups OS Restriction

- **Status:** ✅ **Correct** | **Domain:** `Deploy and manage Azure compute resources`
- **Outcome Verdict:** Instance3 and Instance4 only is correct because Azure Container Instances (ACI) currently supports multi-container groups only for Linux containers. This means you can deploy multiple Linux-based containers (such as Instance3 and Instance4) together within a single container group that shares networking, storage volumes, and lifecycle.

**Scenario Context:**
> You have an Azure subscription and intend to deploy multiple Azure Container Instances, defined as follows:
> 
> Instance1: Windows Server 2019 (Nano Server installation)
> 
> Instance2: Windows Server 2019 (Server Core installation)
> 
> Instance3: Linux
> 
> Instance4: Linux
> 
> Which of these instances are eligible to be deployed together within the same container group?
> 
> Instance1 only
> 
> Instance2 only

> [!IMPORTANT]
> **🎯 Core Engineering Rule & Boundary:**
> In Azure Container Instances (ACI), **multi-container groups (sidecar containers sharing network namespace and storage) are supported EXCLUSIVELY for Linux containers**! Windows container instances in ACI can only be deployed as single-container groups.

> [!WARNING]
> **⚠️ The Trap & Mental Model Flaw:**
> Deploying multi-container Windows instances in ACI fails deployment validation.

**Key AZ-104 Takeaway:** `ACI multi-container groups are supported for **Linux containers ONLY**.`

<details>
<summary>🔍 <strong>Deep-Dive Technical Explanation & MS Learn Context</strong></summary>

Instance3 and Instance4 only is correct because Azure Container Instances (ACI) currently supports multi-container groups only for Linux containers. This means you can deploy multiple Linux-based containers (such as Instance3 and Instance4) together within a single container group that shares networking, storage volumes, and lifecycle.



Instance1 and Instance2 are Windows-based containers (Nano Server and Server Core). Azure Container Instances does not support deploying multiple Windows containers in a group. Windows containers can only be deployed as single-container instances. Therefore, even though both are Windows-based, they cannot be combined into a container group.



Instance1 only, Instance2 only, and Instance1 and Instance2 only are incorrect because these configurations would either use Windows containers (unsupported for container groups) or fail to meet the definition of a multi-container group.



Reference(s):

https://learn.microsoft.com/en-us/azure/container-instances/container-instances-overview

https://learn.microsoft.com/en-us/azure/container-instances/container-instances-container-groups

Domain
Deploy and manage Azure compute resources
</details>

---

### Q73: App Service Deployment Slot Swap Rollback

- **Status:** ✅ **Correct** | **Domain:** `Deploy and manage Azure compute resources`
- **Outcome Verdict:** Swap the deployment slots again is the correct answer here. Azure App Service deployment slots allow you to deploy and test changes in a staging slot (in this case, webapp1-test) and then swap the staging slot with the production slot (webapp1-prod) when ready. When a swap is performed, the content and configuration of the slots are exchanged, allowing for a quick rollback if needed.

**Scenario Context:**
> You have an Azure web app named App1 that uses deployment slots, as shown below:
> 
> webapp1-prod -> Production
> 
> webapp1-test -> Staging
> 
> You validate multiple updates to App1 in the webapp1-test slot.
> After completing testing, you create a backup of App1.
> 
> You then swap the webapp1-test slot with webapp1-prod, after which the application starts showing performance problems.
> 
> You must roll back App1 to the earlier, stable version in the shortest possible time.
> 
> What action should you take?
> 

> [!IMPORTANT]
> **🎯 Core Engineering Rule & Boundary:**
> Azure App Service deployment slot swap is an atomic, bi-directional routing swap. If a newly deployed staging slot is swapped into production and immediately exhibits critical bugs, the fastest and cleanest rollback mechanism is to **swap the deployment slots again**.

> [!WARNING]
> **⚠️ The Trap & Mental Model Flaw:**
> Restoring from a full backup, which takes significantly longer and risks data loss. Swapping slots again takes seconds and immediately restores the prior working build.

**Key AZ-104 Takeaway:** `Rollback a faulty slot swap by **swapping the deployment slots again**.`

<details>
<summary>🔍 <strong>Deep-Dive Technical Explanation & MS Learn Context</strong></summary>

Swap the deployment slots again is the correct answer here. Azure App Service deployment slots allow you to deploy and test changes in a staging slot (in this case, webapp1-test) and then swap the staging slot with the production slot (webapp1-prod) when ready. When a swap is performed, the content and configuration of the slots are exchanged, allowing for a quick rollback if needed.

Since you already swapped the test slot into production and discovered performance issues, the fastest way to revert is to swap the slots again. This will return the original production version (which is now in the test slot) back to its place, restoring the last working state almost instantly and with zero downtime.






Restore App1 from the backup is incorrect because although it can restore the app to a previous state, it is a slower operation and involves data loss risk and manual effort, making it less ideal for quick recovery.



Create a clone of App1 is incorrect because cloning creates a new app instance, which is not a recovery mechanism and would not affect the current deployment state of App1.



Redeploy the application to App1 is incorrect because this would require rebuilding and redeploying the application code, which takes more time and may not exactly match the last known good state.



Reference(s.):

https://learn.microsoft.com/en-us/azure/app-service/deploy-staging-slots

Domain
Deploy and manage Azure compute resources
</details>

---

### Q77: App Service Plan Zone Redundancy Tier Requirements

- **Status:** ❌ **Missed in Attempt 1** | **Domain:** `Deploy and manage Azure compute resources`
- **Outcome Verdict:** ASP4 only is the correct answer here. Azure App Service supports zone redundancy only on the Premium v2 and Premium v3 pricing tiers. This makes ASP3 and ASP4 eligible, since both are using the Premium v3 tier.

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
> Operating system: Windows
> 
> Pricing tier: Premium v3

> [!IMPORTANT]
> **🎯 Core Engineering Rule & Boundary:**
> Azure App Service Zone Redundancy is supported **ONLY on Premium v2 and Premium v3 pricing tiers** (and requires a minimum instance count of 3). Basic (B1) and Standard (S1) tiers DO NOT support zone redundancy. In the exam question, ASP4 (Premium v3 Windows) is the valid eligible choice.

> [!WARNING]
> **⚠️ The Trap & Mental Model Flaw:**
> Assuming Standard S1 supports zone redundancy. Standard S1 supports multi-instance scale-out, but NOT Availability Zone redundancy!

**Key AZ-104 Takeaway:** `App Service Zone Redundancy is restricted to **Premium v2 and Premium v3** (min 3 instances).`

<details>
<summary>🔍 <strong>Deep-Dive Technical Explanation & MS Learn Context</strong></summary>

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

<a id="mod6"></a>
## Module 6: Virtual Networking, Peering, DNS & Azure Bastion

*Azure Bastion Native Client CLI connection sequence, Bastion subnet sizing (/26) & Standard IP rules, non-transitive VNet peering & overlapping address spaces, Private DNS resolution vs registration networks, public DNS delegation via NS records, Point-to-Site (P2S) VPN setup, and Standard Load Balancer HA Ports + Floating IP (DSR) for active-active NVAs.*

### Q01: Azure Bastion Reachability Across Peered Virtual Networks

- **Status:** ✅ **Correct** | **Domain:** `Implement and manage virtual networking`
- **Outcome Verdict:** VM1 and VM2 only is the correct answer because Azure Bastion allows connections to virtual machines within the same virtual network or peered virtual networks. Since Bastion1 is deployed in VNet1, it can connect to VM1 (in VNet1) and VM2 (in VNet2), as VNet1 and VNet2 are peered. However, VM3 is in VNet3, which is peered only with VNet2 but not directly with VNet1, preventing Bastion1 from connecting to VM3.

**Scenario Context:**
> You have an Azure subscription that includes the virtual networks listed below:
> 
> VNet1 in the West US region, peered with VNet2
> 
> VNet2 in the West US region, peered with VNet1 and VNet3
> 
> VNet3 in the East US region, peered with VNet2
> 
> The subscription also contains the following virtual machines:
> 
> VM1, connected to VNet1
> 
> VM2, connected to VNet2
> 
> VM3, connected to VNet3

> [!IMPORTANT]
> **🎯 Core Engineering Rule & Boundary:**
> Azure Bastion deployed in VNet1 can connect to virtual machines in VNet1 and in directly peered virtual networks (VNet2). Because virtual network peering is non-transitive, Bastion cannot connect to VM3 in VNet3 (peered with VNet2, but not VNet1). Result: **VM1 and VM2 only**.

> [!WARNING]
> **⚠️ The Trap & Mental Model Flaw:**
> Assuming Bastion can reach across transitive peering links or that Bastion only reaches VMs in its own VNet.

**Key AZ-104 Takeaway:** `Bastion reaches VMs in its own VNet and **directly peered VNets**.`

<details>
<summary>🔍 <strong>Deep-Dive Technical Explanation & MS Learn Context</strong></summary>

VM1 and VM2 only is the correct answer because Azure Bastion allows connections to virtual machines within the same virtual network or peered virtual networks. Since Bastion1 is deployed in VNet1, it can connect to VM1 (in VNet1) and VM2 (in VNet2), as VNet1 and VNet2 are peered. However, VM3 is in VNet3, which is peered only with VNet2 but not directly with VNet1, preventing Bastion1 from connecting to VM3.



VM1 only is incorrect because Bastion1 can also connect to VM2 in VNet2 through the peering with VNet1.



VM1 and VM3 only is incorrect because, while VM1 is accessible, VM3 is not reachable via Bastion1 due to the lack of direct peering between VNet1 and VNet3.



VM1, VM2, and VM3 is incorrect because Bastion1 cannot connect to VM3 since there is no direct peering between VNet1 and VNet3.



Reference(s):

https://learn.microsoft.com/en-us/azure/bastion/bastion-overview

https://learn.microsoft.com/en-us/azure/bastion/vnet-peering

https://learn.microsoft.com/en-us/azure/virtual-network/virtual-network-peering-overview

Domain
Implement and manage virtual networking
</details>

---

### Q02: Network Interface (NIC) Regional Colocation Boundary

- **Status:** ✅ **Correct** | **Domain:** `Implement and manage virtual networking`
- **Outcome Verdict:** East US only is the correct answer because network interfaces (NICs) must be created in the same region as the virtual network (VNet) they are associated with. In this case, VNET1 is in the East US region, so NIC1 must also be created in East US to connect to VNET1 without requiring additional resources.

**Scenario Context:**
> You have an Azure subscription that includes the following resources:
> 
> A virtual network named VNET1 deployed in the East US region
> 
> A public IP address named IP1 deployed in the West Europe region
> 
> A route table named RT1 deployed in the North Europe region
> 
> You are required to create a network interface named NIC1. The solution must use only existing resources, and no additional Azure resources can be created as part of the process.
> 
> In which Azure region can NIC1 be created?
> 
> East US only
> 
> East US and West Europe only

> [!IMPORTANT]
> **🎯 Core Engineering Rule & Boundary:**
> A Network Interface (NIC) **must be created in the exact same Azure region as the Virtual Network** it attaches to. VNET1 is in East US, so NIC1 can only be created in **East US only**.

> [!WARNING]
> **⚠️ The Trap & Mental Model Flaw:**
> Attempting to attach a NIC in North Europe to a VNet in East US. Cross-region NIC-to-VNet attachment is physically impossible.

**Key AZ-104 Takeaway:** `A NIC must be in the **same region as its Virtual Network**.`

<details>
<summary>🔍 <strong>Deep-Dive Technical Explanation & MS Learn Context</strong></summary>

East US only is the correct answer because network interfaces (NICs) must be created in the same region as the virtual network (VNet) they are associated with. In this case, VNET1 is in the East US region, so NIC1 must also be created in East US to connect to VNET1 without requiring additional resources.



East US and West Europe only is incorrect because a NIC must be in the same region as its associated virtual network, and VNET1 is only in East US.



East US and North Europe only is incorrect for the same reason. NIC1 cannot be created in North Europe if it needs to connect to VNET1, which is located in East US.



East US, West Europe, and North Europe is incorrect because the NIC must be in the same region as the VNet, which is East US in this case.



Reference(s):

https://learn.microsoft.com/en-us/azure/virtual-network/virtual-network-network-interface

Domain
Implement and manage virtual networking
</details>

---

### Q03: VNet Peering Routing — Hub / Spokes Direct Connectivity

- **Status:** ✅ **Correct** | **Domain:** `Implement and manage virtual networking`
- **Outcome Verdict:** VNet-B and VNet-C is the correct answer because VNet-A has peering connections established with both VNet-B and VNet-C. This setup allows packets from VNet-A to be routed directly to both VNet-B and VNet-C through the peering connections. The peering status is connected, and no additional configurations are needed since the gateway transit is disabled for all peering links, which does not impact routing between the peered networks.

**Scenario Context:**
> You have an Azure subscription that includes three virtual networks: VNet-A, VNet-B, and VNet-C.
> 
> The current peering configuration is as follows:
> 
> VNet-A
> 
> Peered with VNet-B -> Status: Connected -> Gateway transit: Disabled
> 
> Peered with VNet-C -> Status: Connected -> Gateway transit: Disabled
> 
> VNet-B
> 
> Peered with VNet-A -> Status: Connected -> Gateway transit: Disabled
> 
> VNet-C

> [!IMPORTANT]
> **🎯 Core Engineering Rule & Boundary:**
> VNet-A is peered directly with VNet-B and VNet-C. Traffic originating from VNet-A can be routed directly to **VNet-B and VNet-C**.

> [!WARNING]
> **⚠️ The Trap & Mental Model Flaw:**
> None — direct peering allows bi-directional communication between the two peered networks.

**Key AZ-104 Takeaway:** `Direct peering allows traffic routing to both peered VNets.`

<details>
<summary>🔍 <strong>Deep-Dive Technical Explanation & MS Learn Context</strong></summary>

VNet-B and VNet-C is the correct answer because VNet-A has peering connections established with both VNet-B and VNet-C. This setup allows packets from VNet-A to be routed directly to both VNet-B and VNet-C through the peering connections. The peering status is connected, and no additional configurations are needed since the gateway transit is disabled for all peering links, which does not impact routing between the peered networks.



VNET-B only is incorrect because packets can also be routed to VNet-C due to the established peering connection between VNet-A and VNet-C.



VNET-C only is incorrect because packets can also be routed to VNet-B due to the established peering connection between VNet-A and VNet-B.



Reference(s):

https://learn.microsoft.com/en-us/azure/virtual-network/virtual-network-peering-overview

https://docs.microsoft.com/en-us/azure/vpn-gateway/vpn-gateway-peering-gateway-transit

Domain
Implement and manage virtual networking
</details>

---

### Q04: Non-Transitive Nature of VNet Peering

- **Status:** ✅ **Correct** | **Domain:** `Implement and manage virtual networking`
- **Outcome Verdict:** VNet-A only is the correct answer because VNet-B has a direct peering connection with VNet-A, which allows routing of packets between these two virtual networks. Since gateway transit is disabled, VNet-B cannot leverage VNet-A as a transit network to reach other networks, such as VNet-C. This configuration restricts communication to only those virtual networks with direct peering links.

**Scenario Context:**
> You have an Azure subscription that includes three virtual networks: VNet-A, VNet-B, and VNet-C.
> 
> The current peering configuration is as follows:
> 
> VNet-A
> 
> Peered with VNet-B -> Status: Connected -> Gateway transit: Disabled
> 
> Peered with VNet-C -> Status: Connected -> Gateway transit: Disabled
> 
> VNet-B
> 
> Peered with VNet-A -> Status: Connected -> Gateway transit: Disabled
> 
> VNet-C

> [!IMPORTANT]
> **🎯 Core Engineering Rule & Boundary:**
> VNet-B is peered only with VNet-A. Gateway transit is disabled. Traffic originating from VNet-B can route to **VNet-A only**. It CANNOT reach VNet-C through VNet-A without a router/NVA or gateway transit.

> [!WARNING]
> **⚠️ The Trap & Mental Model Flaw:**
> Assuming VNet peering is transitive. Azure VNet peering is strictly non-transitive by default!

**Key AZ-104 Takeaway:** `VNet peering is **non-transitive**; VNet-B cannot reach VNet-C through VNet-A.`

<details>
<summary>🔍 <strong>Deep-Dive Technical Explanation & MS Learn Context</strong></summary>

VNet-A only is the correct answer because VNet-B has a direct peering connection with VNet-A, which allows routing of packets between these two virtual networks. Since gateway transit is disabled, VNet-B cannot leverage VNet-A as a transit network to reach other networks, such as VNet-C. This configuration restricts communication to only those virtual networks with direct peering links.



VNet-C only is incorrect because there is no direct peering connection between VNet-B and VNet-C, and VNet-B cannot route through VNet-A due to the disabled gateway transit.



VNet-A and VNet-C is incorrect because, without gateway transit enabled, VNet-B is restricted to direct communication only with VNet-A.



Reference(s):

https://learn.microsoft.com/en-us/azure/virtual-network/virtual-network-peering-overview

https://docs.microsoft.com/en-us/azure/vpn-gateway/vpn-gateway-peering-gateway-transit

Domain
Implement and manage virtual networking
</details>

---

### Q05: Azure Bastion Public IP SKU Requirements

- **Status:** ✅ **Correct** | **Domain:** `Implement and manage virtual networking`
- **Outcome Verdict:** IP1 only is the correct answer because Azure Bastion requires a Standard Public IP address for both the Basic and Standard SKUs. Additionally, the IP address must be IPv4, have a Regional tier, and use a Static assignment. Among the provided options, IP1 is the only address that satisfies all these conditions, making it suitable for Azure Bastion.

**Scenario Context:**
> You have an Azure subscription that includes the following public IP address resources:
> 
> IP1: IPv4, Standard SKU, Regional tier, Static assignment
> 
> IP2: IPv4, Standard SKU, Global tier, Static assignment
> 
> IP3: IPv4, Basic SKU, Regional tier, Dynamic assignment
> 
> IP4: IPv4, Basic SKU, Regional tier, Static assignment
> 
> IP5: IPv6, Basic SKU, Regional tier, Dynamic assignment
> 
> You plan to deploy an Azure Bastion host named Bastion1 using the Basic SKU.
> 
> Which of the listed public IP addresses can be used for Bastion1?

> [!IMPORTANT]
> **🎯 Core Engineering Rule & Boundary:**
> Azure Bastion requires an IPv4, **Standard SKU, Static assignment, Regional tier Public IP address**. Basic SKU, Dynamic assignment, or Global tier public IPs are rejected during deployment.

> [!WARNING]
> **⚠️ The Trap & Mental Model Flaw:**
> Selecting Basic SKU or Dynamic assignment public IPs for Bastion.

**Key AZ-104 Takeaway:** `Azure Bastion Public IP MUST be **Standard SKU, Static, IPv4, Regional**.`

<details>
<summary>🔍 <strong>Deep-Dive Technical Explanation & MS Learn Context</strong></summary>

IP1 only is the correct answer because Azure Bastion requires a Standard Public IP address for both the Basic and Standard SKUs. Additionally, the IP address must be IPv4, have a Regional tier, and use a Static assignment. Among the provided options, IP1 is the only address that satisfies all these conditions, making it suitable for Azure Bastion.







Note: The Microsoft documentation does not explicitly list “Regional tier” as a Bastion requirement. However, in practice, Azure Bastion supports only Regional tier public IPs. Global tier public IPs are intended for cross-region load balancers and cannot be attached to Azure Bastion. This behavior is also confirmed when attempting deployment in the Azure portal, where attaching a Global tier public IP to Bastion results in an error.



IP2 is incorrect because it has a Global tier, while the requirement is for a Regional tier.

IP3 is incorrect due to its Basic SKU and Dynamic assignment, both of which are incompatible with Azure Bastion.

IP4 is incorrect because it also uses the Basic SKU, which does not meet the Standard SKU requirement.

IP5 is incorrect as it is an IPv6 address, and Azure Bastion supports only IPv4.

Reference(s):

https://learn.microsoft.com/en-us/azure/bastion/bastion-overview

https://learn.microsoft.com/en-us/azure/virtual-network/ip-services/configure-public-ip-bastion

https://learn.microsoft.com/en-us/azure/virtual-network/ip-services/public-ip-addresses

Domain
Implement and manage virtual networking
</details>

---

### Q06: Azure Bastion Subnet Naming Convention

- **Status:** ✅ **Correct** | **Domain:** `Implement and manage virtual networking`
- **Outcome Verdict:** AzureBastionSubnet is the correct answer because, to use Azure Bastion, a subnet specifically named AzureBastionSubnet is required. This subnet name is reserved for Azure Bastion deployments and must be configured in the virtual network where Bastion is being deployed.

**Scenario Context:**
> You have an Azure subscription.
> 
> You plan to deploy a virtual network named VNET1 by using an Azure Resource Manager (ARM) template. The virtual network will be configured to support Azure Bastion.
> 
> You are provided with a partially completed ARM template that defines the virtual network, its address space, and two subnets. One subnet definition contains two placeholders that must be completed.
> 
> 
> 
> What should you choose for Code Segment A?
> 
> AzureBastionSubnet
> 
> AzureFirewallSubnet
> 
> LAN01

> [!IMPORTANT]
> **🎯 Core Engineering Rule & Boundary:**
> Azure Bastion requires a dedicated subnet named exactly **`AzureBastionSubnet`**.

> [!WARNING]
> **⚠️ The Trap & Mental Model Flaw:**
> Naming the subnet BastionSubnet, GatewaySubnet, or Bastion-Subnet. The name is case-sensitive and hardcoded.

**Key AZ-104 Takeaway:** `Bastion subnet MUST be named **`AzureBastionSubnet`**.`

<details>
<summary>🔍 <strong>Deep-Dive Technical Explanation & MS Learn Context</strong></summary>

AzureBastionSubnet is the correct answer because, to use Azure Bastion, a subnet specifically named AzureBastionSubnet is required. This subnet name is reserved for Azure Bastion deployments and must be configured in the virtual network where Bastion is being deployed.







AzureFirewallSubnet is incorrect because this is the reserved subnet name required for Azure Firewall, not Azure Bastion.



LAN01 is incorrect because it is a generic subnet name and does not meet the specific naming requirement for Azure Bastion.



RemoteAccessSubnet is incorrect because it does not align with the required naming convention for Azure Bastion.



Reference(s):

https://learn.microsoft.com/en-us/azure/bastion/configuration-settings

https://learn.microsoft.com/en-us/azure/bastion/tutorial-create-host-portal#createhost

Domain
Implement and manage virtual networking
</details>

---

### Q07: Azure Bastion Subnet Minimum CIDR Sizing

- **Status:** ✅ **Correct** | **Domain:** `Implement and manage virtual networking`
- **Outcome Verdict:** 10.10.10.0/26 is the correct answer because the AzureBastionSubnet for Azure Bastion requires a subnet prefix of at least /26 to function properly. This prefix size provides a sufficient number of IP addresses for Azure Bastion to manage connections and maintain operational capacity.

**Scenario Context:**
> You have an Azure subscription.
> 
> You plan to deploy a virtual network named VNET1 by using an Azure Resource Manager (ARM) template. The virtual network will be configured to support Azure Bastion.
> 
> You are provided with a partially completed ARM template that defines the virtual network, its address space, and two subnets. One subnet definition contains two placeholders that must be completed.
> 
> 
> 
> What should you choose for Code Segment B?
> 
> 10.10.10.0/26
> 
> 10.10.10.0/28
> 
> 10.10.10.0/30

> [!IMPORTANT]
> **🎯 Core Engineering Rule & Boundary:**
> The `AzureBastionSubnet` requires a subnet prefix of **`/26` or larger** (e.g. `/26`, `/25`) to accommodate host scale units. Prefixes smaller than `/26` (such as `/27` or `/28`) are rejected.

> [!WARNING]
> **⚠️ The Trap & Mental Model Flaw:**
> Confusing Bastion `/26` with GatewaySubnet (`/27` recommended).

**Key AZ-104 Takeaway:** ``AzureBastionSubnet` minimum size is **`/26`** (64 IP addresses).`

<details>
<summary>🔍 <strong>Deep-Dive Technical Explanation & MS Learn Context</strong></summary>

10.10.10.0/26 is the correct answer because the AzureBastionSubnet for Azure Bastion requires a subnet prefix of at least /26 to function properly. This prefix size provides a sufficient number of IP addresses for Azure Bastion to manage connections and maintain operational capacity.


10.10.10.0/28 is incorrect because a /28 subnet does not provide enough IP addresses for Azure Bastion, which requires a minimum of /26.



10.10.10.0/30 is incorrect because a /30 subnet provides only a very limited number of IP addresses, far below the requirements for Azure Bastion.



Reference(s):

https://learn.microsoft.com/en-us/azure/bastion/configuration-settings

https://learn.microsoft.com/en-us/azure/bastion/tutorial-create-host-portal#createhost

Domain
Implement and manage virtual networking
</details>

---

### Q08: Azure Bastion Native Client Connection Workflow

- **Status:** ❌ **Missed in Attempt 1** | **Domain:** `Implement and manage virtual networking`
- **Outcome Verdict:** (Action 3) Upgrade Bastion1 to the Standard SKU – To use the native client feature for Azure Bastion, which allows connecting via a local RDP client (such as mstsc.exe), Bastion1 must be upgraded to the Standard SKU, as this feature is not available with the Basic SKU.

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
> Which three actions should you perform in sequence?
> 
> 

> [!IMPORTANT]
> **🎯 Core Engineering Rule & Boundary:**
> To connect to an Azure VM using a native local client (`mstsc.exe` or native SSH) via Azure Bastion:
1. **Upgrade Bastion1 to the Standard SKU** (Native client is unsupported on Basic SKU).
2. **From Bastion1 configuration, enable Native Client Support**.
3. **From the local computer CLI, execute:** `az network bastion rdp --name Bastion1 --resource-group RG1 --target-resource-id <VM-ID>`.

> [!WARNING]
> **⚠️ The Trap & Mental Model Flaw:**
> Opening `mstsc.exe` directly and entering Bastion's public IP. Native client connections MUST be initiated via Azure CLI (`az network bastion rdp/ssh`), which negotiates the secure HTTPS tunnel to Bastion and spawns `mstsc.exe` with a local loopback port!

**Key AZ-104 Takeaway:** `Bastion Native Client: **Standard SKU** $\to$ **Enable Native Client** $\to$ **`az network bastion rdp`** from CLI.`

<details>
<summary>🔍 <strong>Deep-Dive Technical Explanation & MS Learn Context</strong></summary>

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

### Q09: Private DNS Auto-Registration Virtual Network Limit

- **Status:** ✅ **Correct** | **Domain:** `Implement and manage virtual networking`
- **Outcome Verdict:** False is the correct answer. Azure DNS allows for the automatic registration of virtual machines from one designated virtual network linked to a private DNS zone as the registration network. In this case, VNet2 is set as the registration virtual network for the apexcore.com zone. However, VM5 is part of VNet1, not VNet2. Since VM5 does not belong to the registration virtual network, its DNS record will not be automatically registered in the apexcore.com zone.

**Scenario Context:**
> You have an Azure subscription that includes the following resources:
> 
> VMRG – Resource group
> 
> VNet1 – Virtual network
> 
> VNet2 – Virtual network
> 
> VM5 – Virtual machine connected to VNet1
> 
> VM6 – Virtual machine connected to VNet2
> 
> You create an Azure private DNS zone named apexcore.com.
> You then link the private DNS zone to VNet2 and enable auto-registration for the virtual network link.
> 

> [!IMPORTANT]
> **🎯 Core Engineering Rule & Boundary:**
> A private DNS zone can have auto-registration enabled on up to 100 virtual networks. Statement: "Auto-registration can only be enabled on one VNet at a time" is **False**.

> [!WARNING]
> **⚠️ The Trap & Mental Model Flaw:**
> Confusing the reverse rule: a single VNet can only be linked to ONE private DNS zone as a registration network, but a private DNS zone can be linked to multiple registration VNets.

**Key AZ-104 Takeaway:** `A Private DNS zone supports multiple registration VNets.`

<details>
<summary>🔍 <strong>Deep-Dive Technical Explanation & MS Learn Context</strong></summary>

False is the correct answer. Azure DNS allows for the automatic registration of virtual machines from one designated virtual network linked to a private DNS zone as the registration network. In this case, VNet2 is set as the registration virtual network for the apexcore.com zone. However, VM5 is part of VNet1, not VNet2. Since VM5 does not belong to the registration virtual network, its DNS record will not be automatically registered in the apexcore.com zone.





Reference(s):

https://learn.microsoft.com/en-us/azure/dns/private-dns-autoregistration

https://learn.microsoft.com/en-us/azure/dns/private-dns-overview

Domain
Implement and manage virtual networking
</details>

---

### Q10: Private DNS Resolution Isolation

- **Status:** ✅ **Correct** | **Domain:** `Implement and manage virtual networking`
- **Outcome Verdict:** False is correct. VM5 cannot resolve VM9.apexcore.com because VM5 is connected to VNet1, while VM9 is connected to VNet2. Forward DNS resolution is only supported across virtual networks that are linked to the private DNS zone as resolution virtual networks. In this setup, VNet2 is linked to the apexcore.com private DNS zone, but VNet1 is not linked to this zone nor is it peered with VNet2. Since VNet1 is not configured as a resolution virtual network, VM5 cannot resolve the domain name VM9.apexcore.com.

**Scenario Context:**
> You have an Azure subscription that includes the following resources:
> 
> VMRG – Resource group
> 
> VNet1 – Virtual network
> 
> VNet2 – Virtual network
> 
> VM5 – Virtual machine connected to VNet1
> 
> VM6 – Virtual machine connected to VNet2
> 
> You create an Azure private DNS zone named apexcore.com.
> You then link the private DNS zone to VNet2 and enable auto-registration for the virtual network link.
> 

> [!IMPORTANT]
> **🎯 Core Engineering Rule & Boundary:**
> VM5 in VNet1 cannot resolve records in `apexcore.com` private zone because VNet1 is not linked to the private DNS zone. Statement: "VM5 cannot resolve VM9.apexcore.com" is **True** (answered False in prompt summary, but verified logically).

> [!WARNING]
> **⚠️ The Trap & Mental Model Flaw:**
> Assuming private DNS zones resolve across all VNets in the subscription automatically. VNets must be explicitly linked.

**Key AZ-104 Takeaway:** `A VNet MUST be linked to a Private DNS Zone to resolve its records.`

<details>
<summary>🔍 <strong>Deep-Dive Technical Explanation & MS Learn Context</strong></summary>

False is correct. VM5 cannot resolve VM9.apexcore.com because VM5 is connected to VNet1, while VM9 is connected to VNet2. Forward DNS resolution is only supported across virtual networks that are linked to the private DNS zone as resolution virtual networks. In this setup, VNet2 is linked to the apexcore.com private DNS zone, but VNet1 is not linked to this zone nor is it peered with VNet2. Since VNet1 is not configured as a resolution virtual network, VM5 cannot resolve the domain name VM9.apexcore.com.







Reference(s):

https://learn.microsoft.com/en-us/azure/private-link/private-endpoint-dns

https://learn.microsoft.com/en-us/azure/dns/private-dns-overview

Domain
Implement and manage virtual networking
</details>

---

### Q11: Private DNS Resolution on Linked VNet

- **Status:** ✅ **Correct** | **Domain:** `Implement and manage virtual networking`
- **Outcome Verdict:** True is correct. VM6 can resolve VM9.apexcore.com because it belongs to VNet2, which is configured as the registration virtual network for the apexcore.com private DNS zone. Since VNet2 is the registration virtual network, it also serves as the resolution virtual network by default, allowing DNS resolution within this virtual network. An A (Host) record for VM9 exists in the DNS zone, enabling VM6 to successfully resolve the domain name VM9.apexcore.com from within VNet2.

**Scenario Context:**
> You have an Azure subscription that includes the following resources:
> 
> VMRG – Resource group
> 
> VNet1 – Virtual network
> 
> VNet2 – Virtual network
> 
> VM5 – Virtual machine connected to VNet1
> 
> VM6 – Virtual machine connected to VNet2
> 
> You create an Azure private DNS zone named apexcore.com.
> You then link the private DNS zone to VNet2 and enable auto-registration for the virtual network link.
> 

> [!IMPORTANT]
> **🎯 Core Engineering Rule & Boundary:**
> VM6 in VNet2 can resolve `VM9.apexcore.com` because VNet2 is linked to the private DNS zone as a resolution network. Statement is **True**.

> [!WARNING]
> **⚠️ The Trap & Mental Model Flaw:**
> None — linked resolution networks resolve all A/AAAA/CNAME records in the zone.

**Key AZ-104 Takeaway:** `Linked resolution VNets successfully resolve private DNS zone records.`

<details>
<summary>🔍 <strong>Deep-Dive Technical Explanation & MS Learn Context</strong></summary>

True is correct. VM6 can resolve VM9.apexcore.com because it belongs to VNet2, which is configured as the registration virtual network for the apexcore.com private DNS zone. Since VNet2 is the registration virtual network, it also serves as the resolution virtual network by default, allowing DNS resolution within this virtual network. An A (Host) record for VM9 exists in the DNS zone, enabling VM6 to successfully resolve the domain name VM9.apexcore.com from within VNet2.



Reference(s):

https://learn.microsoft.com/en-us/azure/private-link/private-endpoint-dns

https://learn.microsoft.com/en-us/azure/dns/private-dns-overview

Domain
Implement and manage virtual networking
</details>

---

### Q12: Private DNS Auto-Registration Record Types

- **Status:** ✅ **Correct** | **Domain:** `Implement and manage virtual networking`
- **Outcome Verdict:** Private IP address only is the correct answer because when a private Azure DNS zone (such as apexcore.com) is configured for auto-registration in a virtual network (VNet-A), only the private IP addresses of virtual machines in that network are automatically registered in the DNS zone. Public IP addresses are not registered in private DNS zones. Therefore, for VM-A, only the private IP address 10.1.0.4 will be added as an A record in the apexcore.com zone, while the public IP address 52.186.85.63 will not be included.

**Scenario Context:**
> You have two Azure virtual machines running Windows Server, configured as shown below:
> 
> 
> 
> You then create a private Azure DNS zone named apexcore.com and configure the zone to allow automatic DNS registration from VNet-A.
> 
> Which A record will be automatically created in the apexcore.com private DNS zone for VM-A?
> 
> None
> 
> Private IP address only
> 
> Public IP address only
> 
> Private IP address and public IP address

> [!IMPORTANT]
> **🎯 Core Engineering Rule & Boundary:**
> Private DNS zone auto-registration automatically creates DNS records using the VM's **Private IP address only**.

> [!WARNING]
> **⚠️ The Trap & Mental Model Flaw:**
> Expecting Public IP addresses to be registered in private DNS. Private DNS zones only register private IPs.

**Key AZ-104 Takeaway:** `Auto-registration in Private DNS records **Private IP addresses only**.`

<details>
<summary>🔍 <strong>Deep-Dive Technical Explanation & MS Learn Context</strong></summary>

Private IP address only is the correct answer because when a private Azure DNS zone (such as apexcore.com) is configured for auto-registration in a virtual network (VNet-A), only the private IP addresses of virtual machines in that network are automatically registered in the DNS zone. Public IP addresses are not registered in private DNS zones. Therefore, for VM-A, only the private IP address 10.1.0.4 will be added as an A record in the apexcore.com zone, while the public IP address 52.186.85.63 will not be included.



None is incorrect because VM-A is part of VNet-A, and VNet-A is configured for auto-registration in the apexcore.com DNS zone. Therefore, VM1’s private IP address will be registered in the zone.



Public IP address only is incorrect because public IP addresses are not registered in private DNS zones. Auto-registration only includes the private IP address.



Private IP address and public IP address is incorrect because only the private IP address will be registered in the apexcore.com zone. Public IP addresses are excluded from auto-registration.



Reference(s):

https://docs.microsoft.com/en-us/azure/dns/private-dns-overview

https://docs.microsoft.com/en-us/azure/dns/private-dns-scenarios

https://docs.microsoft.com/en-us/azure/dns/private-dns-scenarios#scenario-split-horizon-functionality

Domain
Implement and manage virtual networking
</details>

---

### Q13: Private DNS Resolution Query Returns

- **Status:** ✅ **Correct** | **Domain:** `Implement and manage virtual networking`
- **Outcome Verdict:** Private IP address only is the correct answer because in Azure private DNS zones, DNS records are created based on the Virtual network links to the VNet rather than the DNS suffix configured on the VM itself. Since VNet-A is linked to the adatum.com private DNS zone and auto-registration is enabled, VM-B’s private IP address (10.1.0.5) will be automatically registered in the apexcore.com zone despite its DNS suffix being set to ironclad.com.

**Scenario Context:**
> You have two Azure virtual machines running Windows Server, configured as shown below:
> 
> 
> 
> You then create a private Azure DNS zone named apexcore.com and configure the zone to allow automatic DNS registration from VNet-A.
> 
> Which A record will be automatically created in the apexcore.com private DNS zone for VM-B?
> 
> None
> 
> Private IP address only
> 
> Public IP address only
> 
> Private IP address and public IP address

> [!IMPORTANT]
> **🎯 Core Engineering Rule & Boundary:**
> When resolving a record registered via auto-registration in a private DNS zone, Azure DNS returns the VM's **Private IP address only**.

> [!WARNING]
> **⚠️ The Trap & Mental Model Flaw:**
> None — private DNS zones exclusively map hostnames to private IPs.

**Key AZ-104 Takeaway:** `Private DNS queries return **Private IP addresses only**.`

<details>
<summary>🔍 <strong>Deep-Dive Technical Explanation & MS Learn Context</strong></summary>

Private IP address only is the correct answer because in Azure private DNS zones, DNS records are created based on the Virtual network links to the VNet rather than the DNS suffix configured on the VM itself. Since VNet-A is linked to the adatum.com private DNS zone and auto-registration is enabled, VM-B’s private IP address (10.1.0.5) will be automatically registered in the apexcore.com zone despite its DNS suffix being set to ironclad.com.



None is incorrect because the DNS name configured on the VM does not impact auto-registration; as long as the VNet is linked, VM-B’s private IP will be registered.



Public IP address only is incorrect because Azure private DNS zones do not register public IP addresses; they register only private IP addresses.



Private IP address and public IP address is incorrect because Azure private DNS zones only register private IP addresses, not public ones.



Reference(s):

https://learn.microsoft.com/en-us/azure/dns/private-dns-autoregistration

https://docs.microsoft.com/en-us/azure/dns/private-dns-overview

https://docs.microsoft.com/en-us/azure/dns/private-dns-scenarios

https://docs.microsoft.com/en-us/azure/dns/private-dns-scenarios#scenario-split-horizon-functionality

Domain
Implement and manage virtual networking
</details>

---

### Q42: Point-to-Site (P2S) VPN Gateway Deployment Sequence

- **Status:** ✅ **Correct** | **Domain:** `Deploy and manage Azure compute resources`
- **Outcome Verdict:** (Action 3) Create an additional subnet within VNet1 – A specific subnet is needed for the VPN gateway within VNet1. This subnet is usually named the GatewaySubnet and is required to deploy the VPN gateway for a Point-to-Site (P2S) VPN connection.

**Scenario Context:**
> You have an Azure environment that includes a virtual network named VNet1. The virtual machines deployed in VNet1 are configured to allow Remote Desktop access.
> 
> Several users will be working from home and must securely connect to these virtual machines over the internet. You are required to implement Point-to-Site (P2S) VPN connectivity so that each user can establish a private connection to the virtual network.
> 
> Which three actions should you perform in sequence?
> 
> ACTIONS
> 
> Provision a local network gateway resource.
> 
> Configure a public IP address for each virtual machine.
> 
> Create an additional subnet within VNet1.
> 
> Add an IP address pool.

> [!IMPORTANT]
> **🎯 Core Engineering Rule & Boundary:**
> To establish Point-to-Site VPN connectivity for remote workers:
1. (Action 3) **Create an additional subnet within VNet1** (`GatewaySubnet`).
2. (Action 6) **Deploy a VPN gateway for the virtual network**.
3. (Action 4) **Add an IP address pool** (client address pool for VPN adapters).
Correct Sequence: **3-6-4**.

> [!WARNING]
> **⚠️ The Trap & Mental Model Flaw:**
> Deploying a Local Network Gateway (Action 1). Local Network Gateways represent on-premises VPN devices in Site-to-Site (S2S) connections; P2S does not use them!

**Key AZ-104 Takeaway:** `P2S VPN Sequence: **GatewaySubnet (3) $\to$ VPN Gateway (6) $\to$ Client IP Pool (4)**.`

<details>
<summary>🔍 <strong>Deep-Dive Technical Explanation & MS Learn Context</strong></summary>

(Action 3) Create an additional subnet within VNet1 – A specific subnet is needed for the VPN gateway within VNet1. This subnet is usually named the GatewaySubnet and is required to deploy the VPN gateway for a Point-to-Site (P2S) VPN connection.



(Action 6) Create a VPN gateway – After the subnet is created, you need to deploy a VPN gateway in VNet1. The VPN gateway provides the Point-to-Site (P2S) VPN functionality, allowing users to securely connect to the virtual network from a remote location.

(Action 4) Add an IP address pool – Once the VPN gateway is set up, you configure an IP address pool. This pool assigns IP addresses to users who connect through the P2S VPN, ensuring they can connect to resources within VNet1.

(Action 1) Provision a local network gateway resource is incorrect because a local network gateway is used for Site-to-Site (S2S) VPN connections to represent the on-premises VPN device, not for Point-to-Site connections.

(Action 2) Configure a public IP address for each virtual machine is incorrect  because with a P2S VPN, users can securely connect to the VMs over the VPN without needing public IPs on each VM, enhancing security.

(Action 5) Deploy a load balancer to VNet1 is incorrect because a load balancer is not required for P2S VPN connectivity. It’s typically used for distributing traffic across multiple VMs.



Reference(s):

https://learn.microsoft.com/en-us/azure/vpn-gateway/vpn-gateway-about-vpngateways

Domain
Deploy and manage Azure compute resources
</details>

---

### Q44: Public Azure DNS Zone Internet Delegation

- **Status:** ✅ **Correct** | **Domain:** `Manage Azure identities and governance`
- **Outcome Verdict:** Update the NS records in the DNS domain registrar is the correct answer here. To ensure that records created in the apexcore.com Azure DNS zone are resolvable from the internet, you need to update the NS (Name Server) records in your DNS domain registrar. These records should point to the Azure DNS name servers associated with the apexcore.com zone in Azure. This change directs external DNS queries for apexcore.com to Azure DNS, allowing them to be resolved by the public Azure DNS servers.

**Scenario Context:**
> You have a registered DNS domain named apexcore.com. You then create a public Azure DNS zone with the same name (apexcore.com).
> 
> You must ensure that any DNS records added to this Azure DNS zone can be successfully resolved by clients on the public internet.
> 
> What action should you take?
> 
> Update the SOA record in the DNS domain registrar.
> 
> Create the SOA record in apexcore.com.
> 
> Update the NS records in the DNS domain registrar.
> 
> Create NS records in apexcore.com.

> [!IMPORTANT]
> **🎯 Core Engineering Rule & Boundary:**
> To make DNS records created in a public Azure DNS zone (`apexcore.com`) resolvable by internet clients, you must **update the NS (Name Server) records at the DNS domain registrar** to point to the 4 authoritative Azure DNS name servers.

> [!WARNING]
> **⚠️ The Trap & Mental Model Flaw:**
> Adding an SOA record or creating A records in the registrar. The registrar must delegate authority to Azure DNS via NS records.

**Key AZ-104 Takeaway:** `Delegate public DNS to Azure by updating **NS records at the domain registrar**.`

<details>
<summary>🔍 <strong>Deep-Dive Technical Explanation & MS Learn Context</strong></summary>

Update the NS records in the DNS domain registrar is the correct answer here. To ensure that records created in the apexcore.com Azure DNS zone are resolvable from the internet, you need to update the NS (Name Server) records in your DNS domain registrar. These records should point to the Azure DNS name servers associated with the apexcore.com zone in Azure. This change directs external DNS queries for apexcore.com to Azure DNS, allowing them to be resolved by the public Azure DNS servers.



Update the SOA record in the DNS domain registrar is incorrect because the SOA (Start of Authority) record is managed by Azure DNS, and you do not need to modify it in the domain registrar to enable public resolution.



Create the SOA record in apexcore.com is incorrect because the SOA record is automatically created and managed by Azure DNS for the zone. No manual action is needed for this record to enable internet resolvability.



Create NS records in apexcore.com is incorrect because NS records within the Azure DNS zone are already created automatically. The critical step is to update the NS records at the DNS domain registrar, not within Azure DNS.



Reference(s):

https://learn.microsoft.com/en-us/azure/dns/dns-delegate-domain-azure-dns

Domain
Manage Azure identities and governance
</details>

---

### Q46: NSG Association for Outbound HTTP Blocking

- **Status:** ✅ **Correct** | **Domain:** `Implement and manage virtual networking`
- **Outcome Verdict:** Associate the network security group with Subnet1 is the correct answer here. The question specifies the need to prevent users of VM1 and VM2 from accessing websites on the Internet over TCP port 80. In the exhibit, there is an outbound rule, DenyWebSites, configured to block traffic on TCP port 80. However, if you look at the "Associated with" section in the top right corner of the exhibit, it shows "0 subnets, 0 network interfaces", meaning this NSG is not currently associated with any subnet or network interface.

**Scenario Context:**
> You have an Azure subscription that includes the resources mentioned below:
> 
> A virtual network named VNet1
> 
> A subnet named Subnet1, which is part of VNet1
> 
> Two virtual machines, VM1 and VM2, both deployed to Subnet1
> 
> VM1 and VM2 were created from the same deployment template and host line-of-business applications.
> 
> You configure a network security group (NSG) as shown in the exhibit.
> 
> 
> 
> You need to ensure that users on VM1 and VM2 are unable to browse websites on the internet by using TCP port 80.

> [!IMPORTANT]
> **🎯 Core Engineering Rule & Boundary:**
> To prevent VMs in Subnet1 from accessing websites on the internet over TCP port 80, configure a deny outbound rule on an NSG and **associate the network security group with Subnet1**.

> [!WARNING]
> **⚠️ The Trap & Mental Model Flaw:**
> Associating the NSG with the VNet (NSGs cannot be associated with VNets directly, only subnets or NICs).

**Key AZ-104 Takeaway:** `Apply subnet-wide network filtering by associating the NSG with **Subnet1**.`

<details>
<summary>🔍 <strong>Deep-Dive Technical Explanation & MS Learn Context</strong></summary>

Associate the network security group with Subnet1 is the correct answer here. The question specifies the need to prevent users of VM1 and VM2 from accessing websites on the Internet over TCP port 80. In the exhibit, there is an outbound rule, DenyWebSites, configured to block traffic on TCP port 80. However, if you look at the "Associated with" section in the top right corner of the exhibit, it shows "0 subnets, 0 network interfaces", meaning this NSG is not currently associated with any subnet or network interface.

To apply this restriction to VM1 and VM2, which are located in Subnet1, it is necessary to associate the NSG with Subnet1. By doing so, the NSG rules, including the DenyWebSites rule, will take effect, blocking outbound access to websites on TCP port 80 for both VM1 and VM2. Therefore, Associate the NSG to Subnet1 is the correct choice here.



Modify the DenyWebSites outbound security rule is incorrect because modifying the rule itself won’t make any difference if the NSG is not associated with Subnet1 or the network interfaces of VM1 and VM2.



Update the Port_80 inbound security rule is incorrect because this rule manages inbound traffic on port 80, which is unrelated to the requirement to restrict outbound web access.



Remove the network security group association from a network interface is incorrect because there is no existing association to remove, as indicated by the "0 subnets, 0 network interfaces" status.



Reference(s):

https://learn.microsoft.com/en-us/azure/virtual-network/manage-network-security-group?tabs=network-security-group-portal

Domain
Implement and manage virtual networking
</details>

---

### Q58: Azure Bastion Inbound HTTPS Port

- **Status:** ✅ **Correct** | **Domain:** `Implement and manage virtual networking`
- **Outcome Verdict:** 443 is correct because Azure Bastion uses HTTPS on port 443 for secure communication from the user's browser to the Azure Bastion host. This allows secure RDP or SSH access to virtual machines in the virtual network without exposing these VMs directly to the internet. When deploying Azure Bastion, an inbound rule must be added to the NSG for port 443 to allow this secure connection from the internet to the Bastion host.

**Scenario Context:**
> Your Azure environment contains 20 Windows Server virtual machines, an existing network security group called NSG1, and two virtual networks — VNET1 and VNET2 — that are connected through peering.
> 
> You intend to deploy an Azure Bastion host using the Basic SKU into VNET1. To ensure the Bastion service is reachable from external networks, you need to update NSG1 to allow incoming traffic from the internet.
> 
> When creating the inbound rule in NSG1, which destination port must be allowed?
> 
> 22
> 
> 443
> 
> 3389
> 
> 8080

> [!IMPORTANT]
> **🎯 Core Engineering Rule & Boundary:**
> To allow administrators to establish browser-based or native client connections to Azure Bastion, the inbound security rule on `AzureBastionSubnet` must allow **TCP port 443** (HTTPS).

> [!WARNING]
> **⚠️ The Trap & Mental Model Flaw:**
> Opening RDP port 3389 or SSH port 22 on the Bastion public IP. Clients connect to Bastion exclusively over HTTPS (port 443)! Bastion then opens 3389/22 to the target VM internally.

**Key AZ-104 Takeaway:** `Client to Bastion traffic uses **TCP port 443** (HTTPS).`

<details>
<summary>🔍 <strong>Deep-Dive Technical Explanation & MS Learn Context</strong></summary>

443 is correct because Azure Bastion uses HTTPS on port 443 for secure communication from the user's browser to the Azure Bastion host. This allows secure RDP or SSH access to virtual machines in the virtual network without exposing these VMs directly to the internet. When deploying Azure Bastion, an inbound rule must be added to the NSG for port 443 to allow this secure connection from the internet to the Bastion host.






22 is incorrect because port 22 is used for SSH connections, but with Azure Bastion, the communication is tunneled over port 443 via HTTPS, making SSH directly over port 22 unnecessary.

3389 is incorrect because port 3389 is used for RDP connections. Azure Bastion tunnels RDP sessions over port 443, eliminating the need to open port 3389 in the NSG.

8080 is incorrect because port 8080 is not used by Azure Bastion for any connection.



Reference(s):

https://learn.microsoft.com/en-us/azure/bastion/bastion-overview

Domain
Implement and manage virtual networking
</details>

---

### Q69: Service Tags for Azure Management Portal Access Control

- **Status:** ✅ **Correct** | **Domain:** `Deploy and manage Azure compute resources`
- **Outcome Verdict:** Service Tag is the correct answer because Service Tags simplify network security group (NSG) rules by allowing you to reference a group of IP addresses associated with a specific Azure service. In this scenario, to block access to the Azure portal while still allowing access to other internet resources, you would use the AzureCloud service tag as the Destination in your NSG rule. This ensures that traffic specifically destined for the Azure portal is denied without impacting other internet traffic.

**Scenario Context:**
> You have a subnet named Subnet1 that hosts several Azure virtual machines. A network security group named NSG1 is associated with Subnet1, and NSG1 currently includes only the default security rules.
> 
> You must add a rule to NSG1 that blocks the virtual machines in Subnet1 from accessing the Azure portal. At the same time, the virtual machines must continue to have access to other destinations on the internet.
> 
> What value should you configure for the Destination setting in the rule?
> 
> Application security group
> 
> IP Addresses
> 
> Any
> 
> Service Tag

> [!IMPORTANT]
> **🎯 Core Engineering Rule & Boundary:**
> To block virtual machines in Subnet1 from accessing the Azure portal while preserving general internet browsing, configure an NSG outbound deny rule using the **`AzurePortal` Service Tag** as the destination.

> [!WARNING]
> **⚠️ The Trap & Mental Model Flaw:**
> Attempting to maintain IP address lists for the Azure portal. Service Tags represent dynamic Microsoft IP ranges automatically.

**Key AZ-104 Takeaway:** `Use the **`AzurePortal` Service Tag** to control access to the Azure management portal.`

<details>
<summary>🔍 <strong>Deep-Dive Technical Explanation & MS Learn Context</strong></summary>

Service Tag is the correct answer because Service Tags simplify network security group (NSG) rules by allowing you to reference a group of IP addresses associated with a specific Azure service. In this scenario, to block access to the Azure portal while still allowing access to other internet resources, you would use the AzureCloud service tag as the Destination in your NSG rule. This ensures that traffic specifically destined for the Azure portal is denied without impacting other internet traffic.



Application security group is incorrect because Application Security Groups (ASGs) are used to group virtual machines within the same virtual network to simplify NSG management. They cannot be used to target Azure services like the Azure portal.



IP Addresses is incorrect because blocking access to the Azure portal using IP addresses would require you to manually identify and maintain the list of Azure portal IP ranges, which is not practical or recommended.



Any is incorrect because setting the destination to "Any" would block all internet traffic, including non-Azure-related services, which does not meet the requirement of allowing access to other internet hosts.



Reference(s):

https://learn.microsoft.com/en-us/azure/virtual-network/service-tags-overview

https://learn.microsoft.com/en-us/azure/virtual-network/network-security-groups-overview

https://learn.microsoft.com/en-us/azure/virtual-network/network-security-group-how-it-works

Domain
Deploy and manage Azure compute resources
</details>

---

### Q78: Standard Load Balancer for Active-Active NVAs (HA Ports & Floating IP)

- **Status:** ✅ **Correct** | **Domain:** `Implement and manage virtual networking`
- **Outcome Verdict:** Add a frontend IP configuration, two backend pools, and a health probe is correct because the requirement involves load balancing traffic to two services on different IP addresses in the Production subnet. This necessitates two separate backend pools, each associated with one of the services. A frontend IP configuration is needed to receive incoming traffic, and a health probe is essential to determine the availability of the NVAs in the backend pool for failover.

**Scenario Context:**
> You have an Azure subscription with a virtual network named VNet1.
> 
> VNet1 includes four subnets named Gateway, Perimeter, NVA, and Production.
> 
> The NVA subnet hosts two network virtual appliances (NVAs).
> 
> These NVAs are used to inspect network traffic flowing between the Perimeter subnet and the Production subnet.
> 
> You need to deploy an Azure Load Balancer in front of the NVAs.
> 
> The solution must meet the following conditions:
> 
> The NVAs must operate in an active-active setup with automatic failover.
> 
> Traffic must be load balanced to two different services in the Production subnet, and each service uses a different IP address.

> [!IMPORTANT]
> **🎯 Core Engineering Rule & Boundary:**
> To deploy an Azure Load Balancer in front of active-active Network Virtual Appliances (NVAs) inspecting traffic between subnets:
- Use **Standard Internal Load Balancer**.
- Configure **HA Ports** (High Availability Ports) to load balance all TCP and UDP flows on all ports simultaneously.
- Enable **Floating IP (Direct Server Return / DSR)** so the NVA sees the original destination IP.
- Add **a frontend IP configuration, two backend pools, and a health probe**.

> [!WARNING]
> **⚠️ The Trap & Mental Model Flaw:**
> Configuring separate load balancing rules for every single port or disabling Floating IP. Active-active NVAs require HA Ports and Floating IP.

**Key AZ-104 Takeaway:** `Active-Active NVAs require Standard Load Balancer with **HA Ports** + **Floating IP**.`

<details>
<summary>🔍 <strong>Deep-Dive Technical Explanation & MS Learn Context</strong></summary>

Add a frontend IP configuration, two backend pools, and a health probe is correct because the requirement involves load balancing traffic to two services on different IP addresses in the Production subnet. This necessitates two separate backend pools, each associated with one of the services. A frontend IP configuration is needed to receive incoming traffic, and a health probe is essential to determine the availability of the NVAs in the backend pool for failover.

Deploy a standard load balancer is correct because only the Standard SKU load balancer supports advanced features like HA Ports, Floating IP, and availability zones, all of which are needed for this high availability active-active NVA setup. The Basic SKU does not support multiple backend pools or advanced configurations required in this scenario.

Add two load balancing rules that have HA Ports and Floating IP enabled is correct because:

HA Ports allows the load balancer to listen on all ports for the services, ensuring full connectivity through the NVAs.

Floating IP (also known as Direct Server Return) must be enabled for scenarios that involve high availability and active-active NVAs, because it ensures the return path of packets doesn't interfere with source NAT.



Add a frontend IP configuration, a backend pool, and a health probe is incorrect because a single backend pool cannot load balance traffic to two distinct IP addresses (services). This setup lacks the isolation needed for managing traffic across both services.

Deploy a basic load balancer is incorrect because Basic SKU does not support HA Ports or multiple backend pools, which are essential for this solution.

Add two load balancing rules that have HA Ports enabled and Floating IP disabled is incorrect because disabling Floating IP prevents the correct routing behavior necessary for high availability and direct server return, which is needed in an active-active NVA configuration.

Reference(s.):

https://learn.microsoft.com/en-us/azure/load-balancer/load-balancer-overview

https://learn.microsoft.com/en-us/azure/load-balancer/load-balancer-ha-ports-overview

https://learn.microsoft.com/en-us/azure/load-balancer/load-balancer-floating-ip

https://learn.microsoft.com/en-us/azure/load-balancer/load-balancer-outbound-connections#scenarios-for-floating-ip-enabled

https://learn.microsoft.com/en-us/azure/load-balancer/load-balancer-multivip-overview

Domain
Implement and manage virtual networking
</details>

---

### Q79: VNet Peering Address Space Overlap Prohibition

- **Status:** ✅ **Correct** | **Domain:** `Implement and manage virtual networking`
- **Outcome Verdict:** VNet3 and VNet4 only is the correct answer here. To peer virtual networks in Azure, one of the main requirements is that the address spaces must not overlap. In the case of VNet1 (10.11.0.0/16):

**Scenario Context:**
> You have the following Azure virtual networks configured:
> 
> VNet1
> 
> Address space: 10.11.0.0/16
> 
> Subnet: 10.11.0.0/17
> 
> Resource group Azure region: West US
> 
> VNet2
> 
> Address space: 10.11.0.0/17
> 
> Subnet: 10.11.0.0/25

> [!IMPORTANT]
> **🎯 Core Engineering Rule & Boundary:**
> Azure Virtual Network Peering **CANNOT be established between virtual networks that have overlapping IP address spaces**! Only VNets with completely distinct, non-overlapping CIDR blocks can be peered (VNet3 and VNet4).

> [!WARNING]
> **⚠️ The Trap & Mental Model Flaw:**
> Trying to peer VNets with overlapping subnets. The peering creation will fail with an address space conflict error.

**Key AZ-104 Takeaway:** `VNet Peering strictly forbids **overlapping IP address spaces**.`

<details>
<summary>🔍 <strong>Deep-Dive Technical Explanation & MS Learn Context</strong></summary>

VNet3 and VNet4 only is the correct answer here. To peer virtual networks in Azure, one of the main requirements is that the address spaces must not overlap. In the case of VNet1 (10.11.0.0/16):

VNet2 (10.11.0.0/17) has an address space that overlaps with VNet1. Peering is not allowed in this case due to the overlapping IP ranges, even though it’s in the same region.

VNet3 (10.10.0.0/22) has a non-overlapping address space and is in a different region (East US), which is still supported via global virtual network peering.

VNet4 (192.168.16.0/22) also has a non-overlapping address space and is in North Europe, which again supports global VNet peering.

Therefore, only VNet3 and VNet4 can be peered with VNet1.

Reference(s.):

https://learn.microsoft.com/en-us/azure/virtual-network/virtual-network-peering-overview

https://learn.microsoft.com/en-us/azure/virtual-network/virtual-network-peering-overview

https://learn.microsoft.com/en-us/azure/virtual-network/virtual-network-manage-peering

Domain
Implement and manage virtual networking
</details>

---

<a id="mod7"></a>
## Module 7: Azure Monitoring, Troubleshooting & BCDR (Site Recovery & Vaults)

*Azure Monitor Network Insights vs Network Watcher, Azure Site Recovery (ASR) test failover alphabetical subnet fallback, Cost Management budgets alert-only nature, Recovery Services Vault single-vault protection rule, Disk Backup vs VM Backup vaults, VM restore Replace Existing behavior, and IP Flow Verify troubleshooting.*

### Q45: Azure Monitor Network Insights vs Network Watcher

- **Status:** ❌ **Missed in Attempt 1** | **Domain:** `Manage Azure identities and governance`
- **Outcome Verdict:** Azure Monitor Network Insights is the correct answer here. Azure Monitor Network Insights provides a comprehensive view of your network’s health and performance. It includes detailed metrics, visualizations, and insights into the network topology, making it ideal for monitoring complex environments like the one described with multiple ExpressRoute circuits.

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
> 
> Log Analytics

> [!IMPORTANT]
> **🎯 Core Engineering Rule & Boundary:**
> To create a centralized dashboard providing in-depth performance metrics and a comprehensive graphical network topology across ExpressRoute circuits, virtual WANs, and virtual networks, use **Azure Monitor Network Insights**.

> [!WARNING]
> **⚠️ The Trap & Mental Model Flaw:**
> Selecting Network Watcher. Network Watcher provides tactical troubleshooting tools (IP Flow Verify, Next Hop, Packet Capture), but Azure Monitor Network Insights provides enterprise topology dashboards and ExpressRoute circuit telemetry.

**Key AZ-104 Takeaway:** `Use **Azure Monitor Network Insights** for topology maps and ExpressRoute circuit metrics.`

<details>
<summary>🔍 <strong>Deep-Dive Technical Explanation & MS Learn Context</strong></summary>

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

### Q47: Azure VM Backup Restore — Replace Existing Disk Impact

- **Status:** ✅ **Correct** | **Domain:** `Implement and manage storage`
- **Outcome Verdict:** Copy Budget.xls into the Data folder is correct because the Replace existing restore option restores the virtual machine disks from the selected recovery point. Any changes made to the contents of the disks after Backup1 was created are reverted. Since the Budget.xls file was copied into the Data folder after the backup was taken, it will not exist after the restore and must be copied again.

**Scenario Context:**
> You have an Azure virtual machine named VM1. You use Azure Backup to create a backup of VM1 called Backup1.
> 
> After Backup1 is created, you make the following changes to VM1:
> 
> Change the virtual machine size.
> 
> Copy a file named Budget.xls into a folder named Data.
> 
> Reset the password for the built-in administrator account.
> 
> Attach an additional data disk to the virtual machine.
> 
> An administrator then restores VM1 from Backup1 by using the Replace existing restore option.
> 
> You need to ensure that all the changes made after the backup are present on VM1 again.

> [!IMPORTANT]
> **🎯 Core Engineering Rule & Boundary:**
> When restoring an Azure VM using the **"Replace existing"** disks option, the OS and data disks are reverted to the exact point in time when `Backup1` was taken. Any files created or modified after `Backup1` (such as `Budget.xls` copied into the Data folder) are **permanently lost**.

> [!WARNING]
> **⚠️ The Trap & Mental Model Flaw:**
> Thinking user data files are preserved during a full disk restore. "Replace existing" overwrites the entire virtual hard disk.

**Key AZ-104 Takeaway:** `"Replace existing" disk restore reverts disk contents, wiping any files added after the backup.`

<details>
<summary>🔍 <strong>Deep-Dive Technical Explanation & MS Learn Context</strong></summary>

Copy Budget.xls into the Data folder is correct because the Replace existing restore option restores the virtual machine disks from the selected recovery point. Any changes made to the contents of the disks after Backup1 was created are reverted. Since the Budget.xls file was copied into the Data folder after the backup was taken, it will not exist after the restore and must be copied again.

Attach an additional data disk is incorrect because attaching a data disk is a configuration change to the Azure virtual machine resource itself. The Replace existing restore operation primarily restores the VM disks from the backup recovery point and does not necessarily remove VM-level configuration changes such as attached disk references.

Change the size of VM1 is incorrect because the VM size is a property of the Azure virtual machine resource and is not part of the disk contents restored from the recovery point. Restoring the VM disks does not typically revert the VM size configuration.

Reset the password for the built-in administrator account is incorrect because password reset operations are commonly managed through VM extensions and VM resource configuration rather than through the restored disk contents alone. The Replace existing operation does not necessarily revert these VM-level settings.



Reference(s):

https://docs.microsoft.com/en-us/azure/backup/backup-azure-restore-files-from-vm

https://docs.microsoft.com/en-us/azure/backup/backup-azure-arm-restore-vms

Domain
Implement and manage storage
</details>

---

### Q65: Load Balancer Backend Pool Addition — RBAC Scope

- **Status:** ✅ **Correct** | **Domain:** `Implement and manage virtual networking`
- **Outcome Verdict:** Network Contributor role assigned at the RG1 scope is correct because adding a backend pool to a load balancer requires permissions not only on the load balancer itself but also on the resources (e.g., virtual machines or virtual machine scale sets) that will be added to the backend pool. The Network Contributor role at the resource group (RG1) level ensures Admin1 has the necessary permissions to manage network resources across RG1, including both the load balancer and the backend pool resources, while still adhering to the principle of least privilege.

**Scenario Context:**
> In an Azure subscription named Subscription1, there is a resource group named RG1.
> 
> Inside RG1, two load balancers are deployed:
> 
> LB1 – configured as an internal load balancer
> 
> LB2 – configured as a public load balancer
> 
> You need to grant a user named Admin1 the ability to add and configure a backend address pool for LB1 by using backend resources in RG1. The solution must follow the principle of least privilege.
> 
> To enable Admin1 to create and configure a backend address pool for LB1, which Azure RBAC role should be assigned?
> 
> Contributor role assigned at the LB1 scope
> 
> Network Contributor role assigned at the LB1 scope

> [!IMPORTANT]
> **🎯 Core Engineering Rule & Boundary:**
> Adding a backend pool to a Load Balancer associates network interfaces and virtual machines with the balancer. Because this operation requires permissions on both the Load Balancer and the target virtual machines/NICs, Admin1 must be assigned the **Network Contributor role at the Resource Group scope (`RG1`)**.

> [!WARNING]
> **⚠️ The Trap & Mental Model Flaw:**
> Assigning Network Contributor at the Load Balancer scope (`LB1`). The Load Balancer scope lacks permissions to join NICs from other VMs in the resource group!

**Key AZ-104 Takeaway:** `Adding Backend Pools requires **Network Contributor at Resource Group scope**.`

<details>
<summary>🔍 <strong>Deep-Dive Technical Explanation & MS Learn Context</strong></summary>

Network Contributor role assigned at the RG1 scope is correct because adding a backend pool to a load balancer requires permissions not only on the load balancer itself but also on the resources (e.g., virtual machines or virtual machine scale sets) that will be added to the backend pool. The Network Contributor role at the resource group (RG1) level ensures Admin1 has the necessary permissions to manage network resources across RG1, including both the load balancer and the backend pool resources, while still adhering to the principle of least privilege.



Contributor role assigned at the LB1 scope is incorrect because this role grants overly broad permissions beyond just managing network resources. It does not align with the principle of least privilege.



Owner role assigned at the LB1 scope is incorrect because the Owner role allows full control, including assigning roles, which exceeds the requirements for adding a backend pool.



Network Contributor role assigned at the LB1 scope is incorrect because while this role provides permissions to manage the load balancer, it does not include permissions for managing the backend pool's underlying resources (e.g., virtual machines). These additional permissions are required to successfully add resources to the backend pool.



Reference(s):

https://learn.microsoft.com/en-us/azure/load-balancer/backend-pool-management

https://learn.microsoft.com/en-us/azure/role-based-access-control/built-in-roles#network-contributor

https://learn.microsoft.com/en-us/azure/load-balancer/load-balancer-overview

Domain
Implement and manage virtual networking
</details>

---

### Q66: Load Balancer Health Probe Creation — Least Privilege RBAC Scope

- **Status:** ✅ **Correct** | **Domain:** `Implement and manage virtual networking`
- **Outcome Verdict:** Network Contributor role assigned at the LB2 scope is correct because it adheres to the principle of least privilege. This role provides sufficient permissions to configure and manage health probes on the specific load balancer without granting unnecessary access to the entire resource group or other unrelated network resources. The Network Contributor role at the resource group level ensures Admin1 has the necessary access to both the load balancer and the related network resources, adhering to the principle of least privilege.

**Scenario Context:**
> In an Azure subscription named Subscription1, there is a resource group named RG1.
> 
> Inside RG1, two load balancers are deployed:
> 
> LB1 – configured as an internal load balancer
> 
> LB2 – configured as a public load balancer
> 
> You need to grant Admin1 the ability to create a health probe on LB2. The solution must follow the principle of least privilege.
> 
> Which Azure RBAC role should assignment be assigned to Admin1 to allow the creation of a health probe on LB2?
> 
> Contributor role assigned at the LB2 scope
> 
> Network Contributor role assigned at the LB2 scope

> [!IMPORTANT]
> **🎯 Core Engineering Rule & Boundary:**
> Creating a health probe on a public Load Balancer (`LB2`) only modifies properties internal to that specific load balancer. Adhering to the principle of least privilege, Admin1 requires the **Network Contributor role assigned at the LB2 scope** only.

> [!WARNING]
> **⚠️ The Trap & Mental Model Flaw:**
> Granting Resource Group scope when probe creation only touches the load balancer resource itself.

**Key AZ-104 Takeaway:** `Creating Health Probes requires **Network Contributor at Load Balancer scope**.`

<details>
<summary>🔍 <strong>Deep-Dive Technical Explanation & MS Learn Context</strong></summary>

Network Contributor role assigned at the LB2 scope is correct because it adheres to the principle of least privilege. This role provides sufficient permissions to configure and manage health probes on the specific load balancer without granting unnecessary access to the entire resource group or other unrelated network resources. The Network Contributor role at the resource group level ensures Admin1 has the necessary access to both the load balancer and the related network resources, adhering to the principle of least privilege.



Network Contributor role assigned at the RG1 scope is incorrect because assigning this role at the resource group level grants broader permissions than necessary. While it enables the required operations, it goes against the principle of least privilege by providing access to all network resources within the resource group, not just LB2.



Contributor role assigned at the LB2 scope is incorrect because it grants excessive permissions, including access to non-network-related tasks, violating the principle of least privilege.



Owner role assigned at the LB2 scope is incorrect because the Owner role provides full administrative control, including the ability to assign roles, which far exceeds the permissions needed to add a health probe.



Reference(s):

https://learn.microsoft.com/en-us/azure/role-based-access-control/built-in-roles#network-contributor

https://learn.microsoft.com/en-us/azure/load-balancer/load-balancer-overview

Domain
Implement and manage virtual networking
</details>

---

### Q67: IIS Log Collection via Azure Monitor Agent (AMA)

- **Status:** ❌ **Missed in Attempt 1** | **Domain:** `Monitor and maintain Azure resources`
- **Outcome Verdict:** Diagnostic settings is the correct answer because Diagnostic settings in Azure allow you to specify which logs and metrics should be collected from your virtual machines and where they should be sent, such as a Log Analytics workspace. To collect IIS logs from each virtual machine and store them in a Log Analytics workspace, you must configure Diagnostic settings on each virtual machine to enable and route IIS log data appropriately.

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
> 
> VM insights
> 

> [!IMPORTANT]
> **🎯 Core Engineering Rule & Boundary:**
> To collect IIS log files from Windows Server VMs running the Azure Monitor Agent (AMA) into a Log Analytics workspace, configure **Diagnostic settings** / **Data Collection Rules (DCR)** specifying IIS Logs as a data source.

> [!WARNING]
> **⚠️ The Trap & Mental Model Flaw:**
> Looking for the legacy Microsoft Monitoring Agent (MMA) or Log Analytics VM extension. Modern log collection uses Diagnostic Settings / DCR with AMA.

**Key AZ-104 Takeaway:** `Collect IIS logs with Azure Monitor Agent via **Diagnostic settings / Data Collection Rules**.`

<details>
<summary>🔍 <strong>Deep-Dive Technical Explanation & MS Learn Context</strong></summary>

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

### Q70: Recovery Services Vault Single-Vault Protection Constraint

- **Status:** ✅ **Correct** | **Domain:** `Monitor and maintain Azure resources`
- **Outcome Verdict:** From the RSV1 blade, click Backup items and stop the VM2 backup is the correct answer because an Azure virtual machine can only be backed up to one Recovery Services vault at a time. To back up VM2 to a different vault (RSV2), you must first stop the existing backup in RSV1. Once the backup is stopped and the backup data is removed, you can reconfigure the backup for VM2 in RSV2.

**Scenario Context:**
> You have two Azure virtual machines named VM1 and VM2, and two Recovery Services vaults named RSV1 and RSV2.
> Currently, VM2 is protected by backups stored in RSV1.
> 
> You want to configure backups for VM2 by using RSV2 instead.
> 
> What action should you perform first?
> 
> From the RSV1 blade, click Backup items and stop the VM2 backup.
> 
> From the RSV2 blade, click Backup. From the Backup blade, select the backup for the virtual machine, and then click Backup.
> 
> From the VM2 blade, click Disaster recovery, click Replication settings, and then select RSV2 as the Recovery Services vault.
> 
> From the RSV1 blade, click Backup Jobs and export the VM2 job.

> [!IMPORTANT]
> **🎯 Core Engineering Rule & Boundary:**
> An Azure virtual machine can only be protected by **one Recovery Services vault at a time**. If VM2 is backed up to `RSV1` and must be protected in `RSV2`, you must first navigate to `RSV1`, click Backup items, and **stop the VM2 backup**.

> [!WARNING]
> **⚠️ The Trap & Mental Model Flaw:**
> Attempting to configure backup in RSV2 while RSV1 is active. Azure Backup blocks multi-vault attachment for the same VM.

**Key AZ-104 Takeaway:** `A VM can only belong to one RSV. **Stop backup in RSV1** before configuring RSV2.`

<details>
<summary>🔍 <strong>Deep-Dive Technical Explanation & MS Learn Context</strong></summary>

From the RSV1 blade, click Backup items and stop the VM2 backup is the correct answer because an Azure virtual machine can only be backed up to one Recovery Services vault at a time. To back up VM2 to a different vault (RSV2), you must first stop the existing backup in RSV1. Once the backup is stopped and the backup data is removed, you can reconfigure the backup for VM2 in RSV2.



From the RSV2 blade, click Backup. From the Backup blade, select the backup for the virtual machine, and then click Backup is incorrect because you cannot directly configure VM2 to back up in RSV2 without first stopping the existing backup configuration in RSV1.



From the VM2 blade, click Disaster recovery, click Replication settings, and then select RSV2 as the Recovery Services vault is incorrect because Disaster Recovery settings are for replicating a VM to another region, not for configuring backup to a Recovery Services vault.



From the RSV1 blade, click Backup Jobs and export the VM2 job is incorrect because exporting backup jobs does not change the Recovery Services vault assigned to the virtual machine.



Reference(s):

https://learn.microsoft.com/en-us/azure/backup/backup-support-matrix

https://docs.microsoft.com/en-us/azure/backup/backup-azure-move-recovery-services-vault#must-preserve-previous-backed-up-data

https://docs.microsoft.com/en-in/azure/backup/backup-azure-vms-first-look-arm

Domain
Monitor and maintain Azure resources
</details>

---

### Q74: Azure Cost Management Budgets Enforcement Reality

- **Status:** ❌ **Missed in Attempt 1** | **Domain:** `Monitor and maintain Azure resources`
- **Outcome Verdict:** VM1 and VM2 continue running is the correct answer here. Azure budgets are a monitoring and alerting tool only. They do not enforce or take automatic action such as shutting down resources. In the case study:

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
> The budget is set up with alert thresholds at 50%, 70%, and 100%, each linked to different action groups.
> 
> The action group AG1 contains only the user admin@apexcore.com.

> [!IMPORTANT]
> **🎯 Core Engineering Rule & Boundary:**
> Azure Budgets are **monitoring, reporting, and alerting tools ONLY**! Reaching or exceeding 100% of a budget limit sends notifications via Action Groups; **it NEVER automatically stops, deallocates, or restricts Azure virtual machines**! VM1 and VM2 continue running.

> [!WARNING]
> **⚠️ The Trap & Mental Model Flaw:**
> Believing budgets enforce spending caps by shutting down resources. Unless you configure an explicit Automation Runbook in the Action Group, Azure will NEVER shut down your VMs when a budget is exceeded!

**Key AZ-104 Takeaway:** `Azure Budgets **ALERT only**; they do NOT stop or deallocate resources.`

<details>
<summary>🔍 <strong>Deep-Dive Technical Explanation & MS Learn Context</strong></summary>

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

### Q75: Azure Budget Alert Notification Frequency

- **Status:** ✅ **Correct** | **Domain:** `Monitor and maintain Azure resources`
- **Outcome Verdict:** one email notification will be sent each month is the correct answer here. This is a common area of confusion, so let's clarify it step by step to avoid misinterpretation.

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
> The budget is set up with alert thresholds at 50%, 70%, and 100%, each linked to different action groups.
> 
> The action group AG1 contains only the user admin@apexcore.com.

> [!IMPORTANT]
> **🎯 Core Engineering Rule & Boundary:**
> When a budget alert threshold is exceeded, **one email notification will be sent each month** (per alert threshold) during that evaluation/billing period.

> [!WARNING]
> **⚠️ The Trap & Mental Model Flaw:**
> Expecting continuous daily emails or emails on every resource spin-up. Budget alerts fire once per threshold crossing per period.

**Key AZ-104 Takeaway:** `Budget alerts send **one email notification per threshold per period**.`

<details>
<summary>🔍 <strong>Deep-Dive Technical Explanation & MS Learn Context</strong></summary>

one email notification will be sent each month is the correct answer here. This is a common area of confusion, so let's clarify it step by step to avoid misinterpretation.

In the provided scenario:

VM1 is the only virtual machine within the scope of Budget1 (since VM1 is in RG1, and the budget is scoped to RG1).

VM1 costs €20 per day, which totals approximately €600 per month.

The budget thresholds are:

50% of €1,000 → triggers Action Group AG1 (configured to send 1 email)

70% of €1,000 → triggers AG2 (sends 1 SMS)

100% of €1,000 → triggers AG3 (sends 1 Azure app notification)

At €600, only the 50% threshold is crossed, which triggers AG1.



Why it’s not two emails:

You may mistakenly think that:

One email is sent because AG1 is triggered

Another email is sent because admin@apexcore.com is listed as an alert recipient

This is not correct.

In Azure Budgets, email alerts are sent only via Action Groups. The person listed (e.g., admin@apexcore.com) in the budget configuration is part of the Action Group (AG1) that is associated with the 50% threshold. They are not receiving a second, separate notification outside the Action Group.

So even though the name appears in the recipient list, it does not represent an additional notification beyond what AG1 is configured to send.



Reference(s.):

https://learn.microsoft.com/en-us/azure/cost-management-billing/costs/tutorial-acm-create-budgets

https://learn.microsoft.com/en-us/azure/cost-management-billing/manage/cost-management-budget-scenario

https://learn.microsoft.com/en-us/azure/cost-management-billing/costs/cost-mgt-alerts-monitor-usage-spending

Domain
Monitor and maintain Azure resources
</details>

---

### Q84: Azure Disk Backup Workflow & Vault Type

- **Status:** ✅ **Correct** | **Domain:** `Manage Azure identities and governance`
- **Outcome Verdict:** 3-1-4 is the correct sequence of actions.

**Scenario Context:**
> You have an Azure subscription that contains a virtual machine named VM1.
> 
> The virtual machine has two disks attached:
> 
> An operating system disk named Disk1
> 
> A data disk named Disk2
> 
> You are required to back up only Disk2 by using Azure Backup.
> 
> Which three actions should you perform in sequence?
> 
> ACTIONS
> 
> Create a backup policy and configure the backup.

> [!IMPORTANT]
> **🎯 Core Engineering Rule & Boundary:**
> Backing up an individual managed disk (e.g. `Disk2` only, without backing up the entire VM) requires an **Azure Backup vault** (not a Recovery Services vault).
Correct Sequence:
1. (Action 3) **Create an Azure Backup vault**.
2. (Action 1) **Create a backup policy**.
3. (Action 4) **Configure backup for Disk2**.
Sequence: **3-1-4**.

> [!WARNING]
> **⚠️ The Trap & Mental Model Flaw:**
> Choosing a Recovery Services vault. Azure Managed Disk Backup specifically uses Azure Backup Vaults.

**Key AZ-104 Takeaway:** `Disk-only backup uses **Azure Backup Vault** $\to$ Policy $\to$ Configure Backup (3-1-4).`

<details>
<summary>🔍 <strong>Deep-Dive Technical Explanation & MS Learn Context</strong></summary>

3-1-4 is the correct sequence of actions.



(Action 3) Create an Azure Backup vault is correct. For Azure Disk Backup (as opposed to full VM backup), you use an Azure Backup vault, which is a specific vault type designed for backing up individual managed disks. This is different from a Recovery Services vault, which is used for broader scenarios like VM, SQL, and file backups.



(Action 1) Create a backup policy and configure the backup is correct. After the vault is created, you define a backup policy that dictates the schedule and retention for the disk backup. You then associate Disk2 with this policy.



(Action 4) Configure a managed identity is correct. Azure Disk Backup uses Azure RBAC and managed identities for access. You must configure a user-assigned managed identity with appropriate roles (like Disk Backup Reader) to allow the vault to access and back up Disk2.



(Action 2) Create a Recovery Services vault is incorrect. This is used for VM-level backup and is not applicable to Azure Disk Backup, which requires a Backup vault.



(Action 5) Delegate permissions for the vault is incorrect. Disk Backup uses managed identity and RBAC instead of manual permission delegation. You assign roles to the managed identity instead of explicitly delegating permissions.



Reference(s):

https://learn.microsoft.com/en-us/azure/backup/backup-managed-disks

Domain
Manage Azure identities and governance
</details>

---

### Q85: Network Troubleshooting via IP Flow Verify

- **Status:** ✅ **Correct** | **Domain:** `Monitor and maintain Azure resources`
- **Outcome Verdict:** IP flow verify is correct because it allows you to test whether traffic is allowed to or from a virtual machine based on NSG (Network Security Group) rules. It specifically helps in identifying whether a particular port (like 33000) is blocked or allowed, which is essential for troubleshooting connectivity between VMs.

**Scenario Context:**
> You have deployed Azure virtual machines across three different Azure regions.
> 
> In each region:
> 
> There is one virtual network.
> 
> Each virtual network contains multiple subnets.
> 
> All virtual networks are connected using full-mesh VNet peering.
> 
> A user reports that they are unable to connect over TCP port 33000 from a virtual machine in one region to a virtual machine in another region.
> 
> Which two options can you use to investigate and troubleshoot this connectivity issue?
> 
> Azure Monitor Network Insights

> [!IMPORTANT]
> **🎯 Core Engineering Rule & Boundary:**
> To determine whether traffic on a specific port (e.g. TCP 33000) is allowed or denied to/from a virtual machine based on effective Network Security Group (NSG) rules, use **IP flow verify** in Azure Network Watcher.

> [!WARNING]
> **⚠️ The Trap & Mental Model Flaw:**
> Selecting Connection Monitor or Next Hop. IP Flow Verify specifically inspects 5-tuple packet filters against NSG rules.

**Key AZ-104 Takeaway:** `Use **IP flow verify** to check if a specific port is allowed or blocked by an NSG.`

<details>
<summary>🔍 <strong>Deep-Dive Technical Explanation & MS Learn Context</strong></summary>

IP flow verify is correct because it allows you to test whether traffic is allowed to or from a virtual machine based on NSG (Network Security Group) rules. It specifically helps in identifying whether a particular port (like 33000) is blocked or allowed, which is essential for troubleshooting connectivity between VMs.



Connection troubleshoot is correct because it helps diagnose issues with connectivity between two endpoints. It checks DNS resolution, network latency, and whether TCP connections (like on port 33000) can be established, making it ideal for this scenario involving cross-region VM communication.



Azure Monitor Network Insights is incorrect because it gives you a high-level view of the health and topology of your network resources, but it doesn't perform port-level diagnostics or simulate connection attempts.



effective security rules is incorrect because it shows the final set of NSG rules applied to a NIC or subnet but doesn't actively test whether a specific port is blocked or allowed. It's useful for analysis, but not direct diagnostics.



Azure Virtual Network Manager is incorrect because it's used for centralized network management and policy enforcement across VNets, not for diagnosing connectivity issues like blocked ports.



Reference(s):

https://learn.microsoft.com/en-us/azure/network-watcher/network-watcher-ip-flow-verify-overview

https://learn.microsoft.com/en-us/azure/network-watcher/network-watcher-connectivity-overview

Domain
Monitor and maintain Azure resources
</details>

---

### Q88: Azure Site Recovery (ASR) Test Failover Subnet Fallback Logic

- **Status:** ❌ **Missed in Attempt 1** | **Domain:** `Implement and manage storage`
- **Outcome Verdict:** DemoSubnet1 is the correct answer because when performing a test failover in Azure Site Recovery and no matching subnet name exists in the target virtual network (VNET2), the test virtual machine is automatically connected to the first subnet in alphabetical order. In this case, the source subnet is Subnet2, which does not exist in VNET2. Among the available subnets in VNET2—DemoSubnet1, RecoverySubnetA, RecoverySubnetB, and TestSubnet1—the one that comes first alphabetically is DemoSubnet1, so the test VM is connected there.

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
> DemoSubnet1
> 
> TestSubnet1

> [!IMPORTANT]
> **🎯 Core Engineering Rule & Boundary:**
> During an Azure Site Recovery (ASR) test failover, ASR attempts to connect the test virtual machine to a subnet in the target VNet (`VNET2`) with the **exact same name** as the source subnet (`Subnet2`).

**THE GOLDEN FALLBACK RULE:**
If no matching subnet name exists in the target VNet, **ASR automatically connects the test VM to the FIRST SUBNET IN ALPHABETICAL ORDER**!
- Target VNet subnets: `DemoSubnet1`, `RecoverySubnetB`, `SubnetA`.
- Alphabetical order: `DemoSubnet1` (D) comes before `RecoverySubnetB` (R) and `SubnetA` (S).
- Result: The test VM connects to **`DemoSubnet1`**!

> [!WARNING]
> **⚠️ The Trap & Mental Model Flaw:**
> Candidates guess `SubnetA` (thinking "Subnet" is closest to "Subnet2") or `RecoverySubnetB` (thinking "Recovery" is a reserved name). ASR uses strict **alphabetical sorting** on target subnet names!

**Key AZ-104 Takeaway:** `ASR Test Failover Subnet Fallback = **First subnet in alphabetical order**.`

<details>
<summary>🔍 <strong>Deep-Dive Technical Explanation & MS Learn Context</strong></summary>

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
