import json, re, os, html

with open('/home/actual/projects/az-104/parsed_exam3_questions.json') as f:
    e3 = json.load(f)
with open('/home/actual/projects/az-104/parsed_exam4_questions.json') as f:
    e4 = json.load(f)

from build_combined_master_error_guide import q_meta

e3_errs = [8, 16, 17, 18, 24, 29, 30, 34, 35, 45, 48, 53, 57, 61, 62, 63, 67, 68, 71, 74, 77, 88]
e4_errs = [7, 9, 12, 15, 20, 22, 27, 29, 31, 32, 33, 37, 38, 43, 48, 54, 57, 61, 73, 75, 77, 79, 84, 86, 87, 89]

all_missed = [(3, qid) for qid in e3_errs] + [(4, qid) for qid in e4_errs]

def extract_ms_learn_url(exp):
    urls = re.findall(r'https?://[^\s]+', exp)
    for u in urls:
        if 'learn.microsoft.com' in u or 'docs.microsoft.com' in u:
            return u
    return urls[0] if urls else 'https://learn.microsoft.com/azure/'

def get_domain_info(domain_str):
    d_lower = domain_str.lower()
    if 'identities' in d_lower or 'governance' in d_lower:
        return 'Domain 1: Manage Azure identities and governance', 1
    if 'storage' in d_lower:
        return 'Domain 2: Implement and manage storage', 2
    if 'compute' in d_lower:
        return 'Domain 3: Deploy and manage Azure compute resources', 3
    if 'network' in d_lower:
        return 'Domain 4: Implement and manage virtual networking', 4
    if 'monitor' in d_lower:
        return 'Domain 5: Monitor and maintain Azure resources', 5
    return 'Domain 1: Manage Azure identities and governance', 1

# Deep dive HTML snippets
DEEP_DIVES = {
    'bastion_native': """
<div style="margin: 0.85rem 0; padding: 0.85rem; background: #eff6ff; border: 1px solid #bfdbfe; border-radius: 6px;">
  <strong style="color: #1e40af; font-size: 0.9rem;">📌 First-Principles Deep-Dive: Azure Bastion Native Client Architecture</strong>
  <ul style="margin-left: 1.25rem; font-size: 0.8rem; color: #1e3a8a; line-height: 1.4; margin-top: 0.35rem;">
    <li><strong>SKU Requirement:</strong> The Native Client feature (connecting via local RDP/SSH client) strictly requires the <strong>Standard SKU</strong> (or Premium). Basic SKU only supports browser-based sessions! Bastion must first be upgraded to Standard SKU.</li>
    <li><strong>Feature Enablement:</strong> In the Azure portal under Bastion Configuration, check <strong>"Native client support"</strong>.</li>
    <li><strong>Tunnel Command:</strong> Connections must be initiated via Azure CLI:
      <br><code>az network bastion rdp --name Bastion1 --resource-group RG1 --target-resource-id &lt;VM1-ResourceId&gt;</code>
    </li>
    <li><strong>Why NOT run mstsc.exe directly?</strong> Bastion endpoints do not accept direct public RDP traffic. The Azure CLI authenticates to Entra ID, establishes a secure HTTPS tunnel to Bastion, and automatically launches <code>mstsc.exe</code> pointed to a local loopback port!</li>
    <li><strong>Sequence of Actions:</strong> (Action 3) Upgrade Bastion to Standard SKU &rarr; (Action 1) Select Native Client Support &rarr; (Action 6) Run <code>az network bastion rdp</code> from Azure CLI.</li>
  </ul>
</div>
""",
    'mail_security': """
<div style="margin: 0.85rem 0; padding: 0.85rem; background: #f0fdf4; border: 1px solid #bbf7d0; border-radius: 6px;">
  <strong style="color: #166534; font-size: 0.9rem;">📌 First-Principles Deep-Dive: The 4 Entra Group Types & SSPR Support</strong>
  <table style="width: 100%; border-collapse: collapse; margin-top: 0.5rem; font-size: 0.8rem; background: #fff;">
    <thead>
      <tr style="background: #f8fafc; border-bottom: 2px solid #e2e8f0; text-align: left;">
        <th style="padding: 4px 6px;">Group Type</th>
        <th style="padding: 4px 6px;">Email?</th>
        <th style="padding: 4px 6px;">Security SID?</th>
        <th style="padding: 4px 6px;">RBAC?</th>
        <th style="padding: 4px 6px;">Group Licensing?</th>
        <th style="padding: 4px 6px;">SSPR Target?</th>
      </tr>
    </thead>
    <tbody>
      <tr style="border-bottom: 1px solid #f1f5f9;"><td style="padding: 4px 6px;"><strong>Security Group</strong></td><td>❌ No</td><td>✅ Yes</td><td>✅ Yes</td><td>✅ Yes</td><td style="color:#16a34a; font-weight:700;">✅ YES</td></tr>
      <tr style="border-bottom: 1px solid #f1f5f9; background: #fef2f2;"><td style="padding: 4px 6px;"><strong>Mail-Enabled Security</strong></td><td>✅ Yes</td><td>✅ Yes</td><td>✅ Yes</td><td>✅ Yes</td><td style="color:#dc2626; font-weight:700;">❌ NO (Forbidden!)</td></tr>
      <tr style="border-bottom: 1px solid #f1f5f9;"><td style="padding: 4px 6px;"><strong>Microsoft 365 Group</strong></td><td>✅ Yes</td><td>✅ Yes</td><td>✅ Yes</td><td>✅ Yes</td><td style="color:#16a34a; font-weight:700;">✅ YES</td></tr>
      <tr><td style="padding: 4px 6px;"><strong>Distribution Group</strong></td><td>✅ Yes</td><td>❌ No</td><td>❌ No</td><td>❌ No</td><td>❌ No</td></tr>
    </tbody>
  </table>
  <div style="margin-top: 0.4rem; font-size: 0.78rem; color: #166534;">
    <strong>The Golden Rule:</strong> Group-based licensing supports Mail-Enabled Security groups, but SSPR <strong>strictly excludes</strong> them!
  </div>
</div>
""",
    'admin_sspr': """
<div style="margin: 0.85rem 0; padding: 0.85rem; background: #eff6ff; border: 1px solid #bfdbfe; border-radius: 6px;">
  <strong style="color: #1e40af; font-size: 0.9rem;">📌 First-Principles Deep-Dive: Hardcoded Administrator SSPR Policy</strong>
  <p style="margin: 0.35rem 0; font-size: 0.825rem; color: #1e3a8a;">
    Microsoft enforces a hardcoded platform rule for any account assigned an administrative directory role:
  </p>
  <ul style="margin-left: 1.25rem; font-size: 0.8rem; color: #1e3a8a; line-height: 1.4;">
    <li><strong>Admins ALWAYS Require 2 Verification Methods:</strong> Single-method reset is never allowed for admins.</li>
    <li><strong>Security Questions are Strictly FORBIDDEN for Admins:</strong> Microsoft deems security questions too weak against social engineering. Even if security questions are turned on tenant-wide, admins CANNOT use them!</li>
    <li><strong>Permitted Admin Methods:</strong> Mobile App Notification, Mobile App Code (OATH), SMS, Phone Call, Email, FIDO2.</li>
    <li><strong>User Administrator Boundary:</strong> User Admin can reset non-admin passwords, but CANNOT configure tenant-wide SSPR or modify authentication methods. Only <strong>Global Admin</strong> or <strong>Authentication Policy Admin</strong> can configure tenant SSPR policies!</li>
  </ul>
</div>
""",
    'reserved_ips': """
<div style="margin: 0.85rem 0; padding: 0.85rem; background: #fff7ed; border: 1px solid #fed7aa; border-radius: 6px;">
  <strong style="color: #9a3412; font-size: 0.9rem;">📌 First-Principles Deep-Dive: Azure Reserved IP Addresses (First 4 + Last 1)</strong>
  <p style="margin: 0.35rem 0; font-size: 0.825rem; color: #7c2d12;">
    In every Azure virtual network subnet (e.g. <code>10.0.1.0/24</code>), Azure reserves 5 IP addresses that CANNOT be assigned to any NIC:
  </p>
  <ul style="margin-left: 1.25rem; font-size: 0.8rem; color: #7c2d12; line-height: 1.4;">
    <li><code>.0</code>: Network address</li>
    <li><code>.1</code>: Default Gateway (Azure virtual router)</li>
    <li><code>.2</code> &amp; <code>.3</code>: Azure DNS mapping to VNet space</li>
    <li><code>.255</code>: Subnet broadcast address (broadcast is dropped in Azure)</li>
    <li><strong>First usable IP address is ALWAYS <code>.4</code>!</strong> (e.g., <code>10.0.1.4</code>)</li>
  </ul>
</div>
""",
    'storage_tiers': """
<div style="margin: 0.85rem 0; padding: 0.85rem; background: #f8fafc; border: 1px solid #cbd5e1; border-radius: 6px;">
  <strong style="color: #334155; font-size: 0.9rem;">📌 First-Principles Deep-Dive: Storage Access Tiers & Early Deletion Math</strong>
  <table style="width: 100%; border-collapse: collapse; margin-top: 0.5rem; font-size: 0.8rem; background: #fff;">
    <thead>
      <tr style="background: #f1f5f9; border-bottom: 2px solid #cbd5e1; text-align: left;">
        <th style="padding: 4px 6px;">Access Tier</th>
        <th style="padding: 4px 6px;">Min. Retention</th>
        <th style="padding: 4px 6px;">Early Deletion Penalty Behavior</th>
        <th style="padding: 4px 6px;">Supported Redundancy</th>
      </tr>
    </thead>
    <tbody>
      <tr style="border-bottom: 1px solid #f1f5f9;"><td style="padding: 4px 6px;"><strong>Hot</strong></td><td>0 Days</td><td>None. Delete/move anytime without fee.</td><td>LRS, ZRS, GRS, GZRS</td></tr>
      <tr style="border-bottom: 1px solid #f1f5f9; background: #eff6ff;"><td style="padding: 4px 6px;"><strong>Cool</strong></td><td><strong>30 Days</strong></td><td>Prorated fee if deleted or moved before 30 days.</td><td>LRS, ZRS, GRS, GZRS</td></tr>
      <tr style="border-bottom: 1px solid #f1f5f9;"><td style="padding: 4px 6px;"><strong>Cold</strong></td><td><strong>90 Days</strong></td><td>Prorated fee if deleted or moved before 90 days.</td><td>LRS, ZRS, GRS, GZRS</td></tr>
      <tr style="background: #fef2f2;"><td style="padding: 4px 6px;"><strong>Archive</strong></td><td><strong>180 Days</strong></td><td>Prorated fee if rehydrated/moved before 180 days.</td><td><strong>LRS, GRS, RA-GRS ONLY</strong> (No ZRS/GZRS!)</td></tr>
    </tbody>
  </table>
</div>
""",
    'lb_sku': """
<div style="margin: 0.85rem 0; padding: 0.85rem; background: #faf5ff; border: 1px solid #e9d5ff; border-radius: 6px;">
  <strong style="color: #6b21a8; font-size: 0.9rem;">📌 First-Principles Deep-Dive: Standard vs Basic Load Balancers</strong>
  <ul style="margin-left: 1.25rem; font-size: 0.8rem; color: #581c87; line-height: 1.4; margin-top: 0.35rem;">
    <li><strong>Security Posture:</strong> Basic LB is open by default (allows traffic without NSG). Standard LB is <strong>secure-by-default (closed)</strong>; incoming traffic is DROPPED unless an NSG explicitly permits it!</li>
    <li><strong>Backend Pool Composition:</strong> Basic LB can ONLY contain VMs within a <strong>single Availability Set</strong> (or single VMSS). Standard LB can contain any VMs across the entire VNet, multiple Availability Sets, and multiple Availability Zones!</li>
    <li><strong>Public IP SKU Alignment:</strong> Standard LB requires backend VMs to have <strong>Standard SKU Public IPs or NO Public IP</strong>. Mixing Basic and Standard Public IPs is strictly forbidden!</li>
  </ul>
</div>
""",
    'app_service_backup': """
<div style="margin: 0.85rem 0; padding: 0.85rem; background: #f0fdfa; border: 1px solid #99f6e4; border-radius: 6px;">
  <strong style="color: #115e59; font-size: 0.9rem;">📌 First-Principles Deep-Dive: App Service Native Backup Architecture</strong>
  <ul style="margin-left: 1.25rem; font-size: 0.8rem; color: #134e4a; line-height: 1.4; margin-top: 0.35rem;">
    <li><strong>Storage Target:</strong> Native App Service backup writes zip archives directly to a <strong>Standard Azure Storage account blob container</strong> via SAS URL. It does NOT use a Recovery Services Vault or Azure Backup Vault!</li>
    <li><strong>Directory Exclusions:</strong> To exclude folders (e.g. <code>TempFolder</code>), place a <code>_backup.filter</code> file in the web app root directory (<code>D:\\home\\site\\wwwroot\\</code>).</li>
    <li><strong>Retention 0 Days = Indefinite:</strong> In App Service backup configuration, <strong>0 days retention means backups are retained INDEFINITELY</strong> (never automatically purged)!</li>
    <li><strong>Deployment Slot Isolation:</strong> Backups configured on production <strong>DO NOT back up deployment slots</strong> (e.g. staging/test). Slots are isolated and require separate backup configurations.</li>
  </ul>
</div>
"""
}

def parse_question_clean(ex, qid):
    q = (e3 if ex == 3 else e4)[str(qid)]
    raw = q['q_body'].strip()
    exp = q['explanation'].strip()
    
    lines = [l.strip() for l in raw.split('\n') if l.strip()]
    idx = 0
    if lines[0].startswith('Question '):
        idx += 1
        if idx < len(lines) and lines[idx] in ('Incorrect', 'Correct'):
            idx += 1
    lines = lines[idx:]
    
    # 1. SPECIAL CASE: Ex3-Q8 (Sequenced Actions)
    if ex == 3 and qid == 8:
        scenario = (
            "You have a Windows 11 computer named Device1 and an Azure subscription that includes the following resources:\n\n"
            "- A virtual network named VNET1\n"
            "- A virtual machine named VM1 that runs Windows Server 2022, has no public IP address, and is connected to VNET1\n"
            "- An Azure Bastion Basic SKU host named Bastion1 that is connected to VNET1\n\n"
            "Device1 has both Azure PowerShell and the Azure CLI installed.\n\n"
            "You need to establish a Remote Desktop (RDP) connection from Device1 to VM1.\n\n"
            "Which three actions should you perform in sequence?\n\n"
            "**ACTIONS AVAILABLE:**\n"
            "- **Action 1:** From Bastion1, select Native Client Support.\n"
            "- **Action 2:** On Device1, run mstsc.exe.\n"
            "- **Action 3:** Upgrade Bastion1 to the Standard SKU.\n"
            "- **Action 4:** From Bastion1, enable Kerberos authentication.\n"
            "- **Action 5:** From VM1, enable just-in-time (JIT) VM access.\n"
            "- **Action 6:** From Azure CLI on Device1, run az network bastion rdp."
        )
        options = [
            {'id': 'A', 'text': 'Action 3 → Action 6 → Action 1 (Upgrade to Standard SKU → Run az network bastion rdp → Select Native Client Support)'},
            {'id': 'B', 'text': 'Action 3 → Action 4 → Action 1 (Upgrade to Standard SKU → Enable Kerberos authentication → Select Native Client Support)'},
            {'id': 'C', 'text': 'Action 3 → Action 2 → Action 6 (Upgrade to Standard SKU → Run mstsc.exe → Run az network bastion rdp)'},
            {'id': 'D', 'text': 'Action 3 → Action 1 → Action 6 (Upgrade to Standard SKU → Select Native Client Support → Run az network bastion rdp)'}
        ]
        return scenario, options, 'D', 'single'

    # 2. Multi-select Ex3-Q68
    if ex == 3 and qid == 68:
        scenario = "\n\n".join(lines[:3])
        options = [
            {'id': 'A', 'text': 'a Desired State Configuration (DSC) extension'},
            {'id': 'B', 'text': 'Azure Application Insights'},
            {'id': 'C', 'text': 'the Publish-AzVMDscConfiguration cmdlet'},
            {'id': 'D', 'text': 'the New-AzConfigurationAssignment cmdlet'}
        ]
        return scenario, options, ['A', 'C'], 'multiple'
        
    # 3. Multi-select Ex4-Q48
    if ex == 4 and qid == 48:
        scenario = "\n\n".join(lines[:7])
        options = [
            {'id': 'A', 'text': 'File'},
            {'id': 'B', 'text': 'Container'},
            {'id': 'C', 'text': 'Object'},
            {'id': 'D', 'text': 'Read'},
            {'id': 'E', 'text': 'List'},
            {'id': 'F', 'text': 'Filter'}
        ]
        return scenario, options, ['B', 'D', 'E'], 'multiple'

    # 4. True/False
    tf_idx = -1
    for i, line in enumerate(lines):
        if line.lower() == 'true or false:':
            tf_idx = i
            break
    if tf_idx != -1:
        statement = lines[tf_idx+1]
        scenario = "\n\n".join(lines[:tf_idx]) + f"\n\n**True or False:**\n> {statement}"
        rem = lines[tf_idx+2:]
        correct_ans = 'A'
        for i, l in enumerate(rem):
            if l == 'Correct answer':
                target = rem[i+1]
                correct_ans = 'A' if target.lower() == 'true' else 'B'
        options = [
            {'id': 'A', 'text': 'True'},
            {'id': 'B', 'text': 'False'}
        ]
        return scenario, options, correct_ans, 'single'

    # 5. Yes/No
    yn_idx = -1
    for i, line in enumerate(lines):
        if line.lower() in ('does this solution meet the requirement?', 'does this solution satisfy the requirement?'):
            yn_idx = i
            break
    if yn_idx != -1:
        scenario = "\n\n".join(lines[:yn_idx+1])
        rem = lines[yn_idx+1:]
        correct_ans = 'A'
        for i, l in enumerate(rem):
            if l == 'Correct answer':
                target = rem[i+1]
                correct_ans = 'A' if target.lower() == 'yes' else 'B'
        options = [
            {'id': 'A', 'text': 'Yes'},
            {'id': 'B', 'text': 'No'}
        ]
        return scenario, options, correct_ans, 'single'

    # 6. General Multiple Choice
    markers = {'Correct answer', 'Your answer is incorrect', 'Your answer is correct'}
    m_indices = [i for i, l in enumerate(lines) if l in markers]
    first_m = min(m_indices)
    
    prompt_idx = -1
    for i in range(first_m - 1, -1, -1):
        l = lines[i]
        if l.endswith('?') or l.endswith('.”') or l.endswith('."') or l.endswith('_____.”') or l.endswith('______.”') or l.endswith('_____."') or l.startswith('Which ') or l.startswith('What ') or l.startswith('How ') or l.startswith('From which ') or l.startswith('To which ') or l.startswith('Using the details'):
            prompt_idx = i
            break
            
    if prompt_idx == -1:
        prompt_idx = first_m - 1

    scenario = "\n\n".join(lines[:prompt_idx+1])
    opts_raw = lines[prompt_idx+1:]
    
    options_list = []
    correct_text = None
    
    i = 0
    while i < len(opts_raw):
        item = opts_raw[i]
        if item == 'Correct answer':
            i += 1
            if i < len(opts_raw):
                correct_text = opts_raw[i]
                options_list.append(opts_raw[i])
        elif item in ('Your answer is incorrect', 'Your answer is correct'):
            i += 1
            if i < len(opts_raw):
                options_list.append(opts_raw[i])
        else:
            options_list.append(item)
        i += 1
        
    dedup_opts = []
    for opt in options_list:
        if opt not in dedup_opts:
            dedup_opts.append(opt)
            
    opt_objs = []
    letters = ['A', 'B', 'C', 'D', 'E', 'F']
    correct_ans = 'A'
    for idx, opt_text in enumerate(dedup_opts):
        letter = letters[idx]
        opt_objs.append({'id': letter, 'text': opt_text})
        if opt_text == correct_text:
            correct_ans = letter
            
    return scenario, opt_objs, correct_ans, 'single'

def extract_distractors(options, correct_ans, q_type, exp, meta, ex, qid):
    if ex == 3 and qid == 8:
        return {
            "A": "Action 3 → Action 6 → Action 1 is an invalid sequence. You cannot run `az network bastion rdp` before Native Client Support is enabled on Bastion1.",
            "B": "Action 3 → Action 4 → Action 1 is incorrect. Enabling Kerberos authentication is not required for native RDP connections to standard Azure VMs via Bastion.",
            "C": "Action 3 → Action 2 → Action 6 is incorrect. You do not manually run `mstsc.exe` on Device1; `az network bastion rdp` sets up the secure tunnel and automatically launches the native RDP client."
        }
    
    distractors = {}
    correct_set = set(correct_ans) if isinstance(correct_ans, list) else {correct_ans}
    paragraphs = [p.strip() for p in exp.split('\n\n') if p.strip()]
    
    for opt in options:
        opt_id = opt['id']
        opt_text = opt['text']
        if opt_id in correct_set:
            continue
            
        matched_para = None
        opt_clean = opt_text.strip().rstrip('.')
        for p in paragraphs:
            p_lower = p.lower()
            if opt_clean.lower() in p_lower and ('incorrect' in p_lower or 'cannot' in p_lower or 'does not' in p_lower or 'fails' in p_lower or 'invalid' in p_lower):
                matched_para = p
                break
                
        if not matched_para:
            for p in paragraphs:
                p_lower = p.lower()
                if 'incorrect' in p_lower and opt_clean.split()[0].lower() in p_lower:
                    matched_para = p
                    break
                    
        if matched_para:
            clean_p = matched_para.split('Reference(s):')[0].strip()
            distractors[opt_id] = clean_p
        else:
            distractors[opt_id] = f"Selecting '{opt_text}' is incorrect. {meta['trap']}"
            
    return distractors

def select_deep_dive(ex, qid):
    # Precise mapping to avoid false positives
    if ex == 3 and qid == 8:
        return DEEP_DIVES['bastion_native']
    if ex == 3 and qid == 17:
        return DEEP_DIVES['mail_security']
    if (ex == 3 and qid == 16) or (ex == 4 and qid in (27, 29)):
        return DEEP_DIVES['admin_sspr']
    if ex == 4 and qid == 54:
        return DEEP_DIVES['reserved_ips']
    if (ex == 3 and qid == 62) or (ex == 4 and qid == 73):
        return DEEP_DIVES['storage_tiers']
    if ex == 4 and qid in (12, 38, 79):
        return DEEP_DIVES['lb_sku']
    if (ex == 3 and qid in (29, 30)) or (ex == 4 and qid in (86, 87)):
        return DEEP_DIVES['app_service_backup']
    return ""

def format_embedded_json(scenario):
    lines = scenario.split('\n')
    start_i = next((i for i, l in enumerate(lines) if l.strip() in ('{', '[')), None)
    end_i = next((i for i in range(len(lines) - 1, -1, -1) if lines[i].strip() in ('}', ']')), None)
    if start_i is not None and end_i is not None and end_i > start_i:
        raw_json = '\n'.join(lines[start_i:end_i+1])
        try:
            parsed = json.loads(raw_json)
            pretty = json.dumps(parsed, indent=2)
            return '\n'.join(lines[:start_i]) + f"\n```json\n{pretty}\n```\n" + '\n'.join(lines[end_i+1:])
        except Exception:
            indented = []
            depth = 0
            for raw_l in lines[start_i:end_i+1]:
                s = raw_l.strip()
                if s.startswith('}') or s.startswith(']'):
                    depth = max(0, depth - 1)
                indented.append(('  ' * depth) + s)
                if s.endswith('{') or s.endswith('['):
                    depth += 1
            pretty = '\n'.join(indented)
            return '\n'.join(lines[:start_i]) + f"\n```json\n{pretty}\n```\n" + '\n'.join(lines[end_i+1:])
    return scenario

def enrich_scenario(ex, qid, scenario):
    # Format raw JSON blocks nicely first
    if (ex == 3 and qid in (35, 53)) or (ex == 4 and qid in (33, 89)):
        scenario = format_embedded_json(scenario)

    # E3 Q16 & E3 Q17: Users & Groups tables
    if ex == 3 and qid in (16, 17):
        users_table = (
            "<table><thead><tr><th>User</th><th>Assigned Directory Role(s)</th></tr></thead><tbody>"
            "<tr><td><strong>AdminA</strong></td><td>Global Administrator</td></tr>"
            "<tr><td><strong>AdminB</strong></td><td>Authentication Policy Administrator</td></tr>"
            "<tr><td><strong>AdminC</strong></td><td>Authentication Administrator, Security Administrator</td></tr>"
            "</tbody></table>"
        )
        groups_table = (
            "<table><thead><tr><th>Group Name</th><th>Group Type</th><th>Membership Type</th></tr></thead><tbody>"
            "<tr><td><strong>SecGroup</strong></td><td>Security</td><td>Assigned</td></tr>"
            "<tr><td><strong>M365Group</strong></td><td>Microsoft 365</td><td>Assigned</td></tr>"
            "<tr><td><strong>MailSecGroup</strong></td><td>Mail-enabled security</td><td>Assigned</td></tr>"
            "</tbody></table>"
        )
        scenario = scenario.replace(
            "each assigned specific administrative roles.",
            f"each assigned specific administrative roles.\n{users_table}"
        ).replace(
            "with different group types and membership configurations.",
            f"with different group types and membership configurations.\n{groups_table}"
        )

    # E3 Q57: Resource hierarchy diagram
    elif ex == 3 and qid == 57:
        diagram = (
            "<div style=\"margin:0.75rem 0;padding:0.75rem 1rem;background:#f8fafc;border:1px solid #cbd5e1;border-radius:6px;font-family:monospace;font-size:0.8rem;\">"
            "<strong>Resource Hierarchy Diagram:</strong><br>"
            "Tenant Root Group &rarr; ManagementGroup1 &rarr; Subscription1 &rarr; RG1 &rarr; VM1"
            "</div>"
        )
        scenario = scenario.replace(
            "a virtual machine named VM1.",
            f"a virtual machine named VM1.\n{diagram}"
        )

    # E3 Q71: CustomRole1 JSON definition with Code Segment A & B
    elif ex == 3 and qid == 71:
        role_json = (
            "```json\n"
            "{\n"
            "  \"Name\": \"CustomRole1\",\n"
            "  \"Id\": null,\n"
            "  \"IsCustom\": true,\n"
            "  \"Description\": \"Manage resources in resource groups without RBAC administration.\",\n"
            "  \"Actions\": [\n"
            "    \"*\"\n"
            "  ],\n"
            "  \"NotActions\": [\n"
            "    \"<Code Segment B>\"\n"
            "  ],\n"
            "  \"DataActions\": [],\n"
            "  \"NotDataActions\": [],\n"
            "  \"AssignableScopes\": [\n"
            "    <Code Segment A>\n"
            "  ]\n"
            "}\n"
            "```"
        )
        scenario = scenario.replace(
            "sections.",
            f"sections.\n\n{role_json}"
        )

    # E3 Q74: Budget1 exhibit
    elif ex == 3 and qid == 74:
        budget_table = (
            "<table><thead><tr><th>Budget Property</th><th>Configured Value</th></tr></thead><tbody>"
            "<tr><td><strong>Name</strong></td><td>Budget1</td></tr>"
            "<tr><td><strong>Scope</strong></td><td>Resource Group: <code>RG1</code></td></tr>"
            "<tr><td><strong>Reset Period</strong></td><td>Monthly</td></tr>"
            "<tr><td><strong>Budget Amount</strong></td><td>€1,000</td></tr>"
            "<tr><td><strong>Alert Conditions</strong></td><td>50% (€500) &rarr; AG1 (Email: admin@apexcore.com)<br>70% (€700) &rarr; AG2 (SMS)<br>100% (€1,000) &rarr; AG3 (Azure App Push)</td></tr>"
            "</tbody></table>"
        )
        scenario = scenario.replace(
            "You create the budget shown in the following exhibit.",
            f"You create the budget shown in the following exhibit.\n{budget_table}"
        )

    # E3 Q88: ASR Resources table
    elif ex == 3 and qid == 88:
        asr_table = (
            "<table><thead><tr><th>Resource</th><th>Region</th><th>Configuration / Subnets</th></tr></thead><tbody>"
            "<tr><td><strong>VM1</strong></td><td>East US</td><td>Connected to <code>VNET1 / Subnet2</code></td></tr>"
            "<tr><td><strong>VNET1</strong></td><td>East US</td><td>Subnets: <code>Subnet1</code>, <code>Subnet2</code></td></tr>"
            "<tr><td><strong>VNET2</strong></td><td>West US</td><td>Subnets: <code>DemoSubnet1</code>, <code>RecoverySubnetA</code>, <code>RecoverySubnetB</code>, <code>TestSubnet1</code></td></tr>"
            "</tbody></table>"
        )
        scenario = scenario.replace(
            "You have an Azure subscription that contains the following resources:",
            f"You have an Azure subscription that contains the following resources:\n{asr_table}"
        )

    # E4 Q9: NSG1 rules table
    elif ex == 4 and qid == 9:
        nsg_table = (
            "<table><thead><tr><th>Rule Name</th><th>Direction</th><th>Priority</th><th>Source</th><th>Destination</th><th>Port / Protocol</th><th>Action</th></tr></thead><tbody>"
            "<tr><td><strong>HTTPS_VM1_Deny</strong></td><td>Inbound</td><td>110</td><td>Internet</td><td>10.3.0.15 (VM1)</td><td>443 / TCP</td><td style=\"color:#dc2626;font-weight:700;\">Deny</td></tr>"
            "<tr><td><strong>Storage_Access</strong></td><td>Outbound</td><td>100</td><td>VirtualNetwork</td><td>Storage</td><td>443 / TCP</td><td style=\"color:#16a34a;font-weight:700;\">Allow</td></tr>"
            "</tbody></table>"
        )
        scenario = scenario.replace(
            "The network security group NSG1 is configured with custom security rules as follows:",
            f"The network security group NSG1 (associated with <code>subnet1</code>) is configured with custom security rules as follows:\n{nsg_table}"
        )

    # E4 Q12: VMs table for Standard LB series
    elif ex == 4 and qid == 12:
        vms_table = (
            "<table><thead><tr><th>Virtual Machine</th><th>Virtual Network</th><th>Public IP Address</th></tr></thead><tbody>"
            "<tr><td><strong>VM1</strong></td><td>VNET1</td><td>None</td></tr>"
            "<tr><td><strong>VM2</strong></td><td>VNET1</td><td>Basic SKU (dynamic)</td></tr>"
            "</tbody></table>"
        )
        scenario = scenario.replace(
            "You have an Azure subscription that contains the virtual machines shown in the following table.",
            f"You have an Azure subscription that contains the virtual machines shown in the following table.\n{vms_table}"
        )

    # E4 Q38: LB1 & Rule1 tables
    elif ex == 4 and qid == 38:
        lb_table = (
            "<table><thead><tr><th>LB1 Configuration</th><th>Value</th></tr></thead><tbody>"
            "<tr><td><strong>SKU</strong></td><td>Basic</td></tr>"
            "<tr><td><strong>Backend Pool</strong></td><td>BackendPool1 (<code>VM1</code>, <code>VM2</code>)</td></tr>"
            "<tr><td><strong>Health Probe</strong></td><td>Probe1 (Protocol: HTTP, Port: 80, Path: <code>/Probe1.htm</code>)</td></tr>"
            "</tbody></table>"
        )
        rule_table = (
            "<table><thead><tr><th>Rule1 Configuration</th><th>Value</th></tr></thead><tbody>"
            "<tr><td><strong>Protocol / Frontend Port</strong></td><td>TCP / 80</td></tr>"
            "<tr><td><strong>Backend Port</strong></td><td>80</td></tr>"
            "<tr><td><strong>Backend Pool</strong></td><td>BackendPool1</td></tr>"
            "<tr><td><strong>Health Probe</strong></td><td>Probe1</td></tr>"
            "</tbody></table>"
        )
        scenario = scenario.replace(
            "LB1 is configured as shown below.",
            f"LB1 is configured as shown below.\n{lb_table}"
        ).replace(
            "Rule1 is configured as shown below.",
            f"Rule1 is configured as shown below.\n{rule_table}"
        )

    # E4 Q54: On-premises servers
    elif ex == 4 and qid == 54:
        dc_table = (
            "<table><thead><tr><th>Server Name</th><th>Role</th><th>On-Premises IPv4 Subnet</th></tr></thead><tbody>"
            "<tr><td><strong>DC1</strong></td><td>Active Directory Domain Controller &amp; DNS Server</td><td>192.168.2.0/24</td></tr>"
            "</tbody></table>"
        )
        scenario = scenario.replace(
            "The domain includes the following servers:",
            f"The domain includes the following servers:\n{dc_table}"
        )

    # E4 Q73: storage1 exhibit
    elif ex == 4 and qid == 73:
        stor_table = (
            "<table><thead><tr><th>Blob Service Property</th><th>Value</th></tr></thead><tbody>"
            "<tr><td><strong>Account Kind</strong></td><td>StorageV2 (general-purpose v2)</td></tr>"
            "<tr><td><strong>Default Access Tier</strong></td><td>Hot</td></tr>"
            "<tr><td><strong>Blob Soft Delete / Versioning</strong></td><td>Disabled</td></tr>"
            "</tbody></table>"
        )
        scenario = scenario.replace(
            "You have an Azure Storage account named storage1 that has the Blob service properties shown in the following exhibit.",
            f"You have an Azure Storage account named storage1 that has the Blob service properties shown in the following exhibit.\n{stor_table}"
        )

    # E4 Q75 & Q77: VNets & Subnets tables
    elif ex == 4 and qid in (75, 77):
        vnets_table = (
            "<table><thead><tr><th>Virtual Network</th><th>Address Space</th><th>Location</th></tr></thead><tbody>"
            "<tr><td><strong>VNET1</strong></td><td>10.10.10.0/24</td><td>West US</td></tr>"
            "<tr><td><strong>VNET2</strong></td><td>172.16.0.0/16</td><td>West Europe</td></tr>"
            "</tbody></table>"
        )
        subnets_table = (
            "<table><thead><tr><th>Subnet Name</th><th>Virtual Network</th><th>Address Range</th></tr></thead><tbody>"
            "<tr><td><strong>Subnet11</strong></td><td>VNET1</td><td>10.10.10.0/24</td></tr>"
            "<tr><td><strong>Subnet21</strong></td><td>VNET2</td><td>172.16.0.0/24</td></tr>"
            "</tbody></table>"
        )
        vneta_table = (
            "<table><thead><tr><th>Subnet Name</th><th>Virtual Network</th><th>Address Range</th></tr></thead><tbody>"
            "<tr><td><strong>SubnetA1</strong></td><td>VNETA</td><td>10.10.128.0/24</td></tr>"
            "</tbody></table>"
        )
        scenario = scenario.replace(
            "Subscription1 has the following virtual networks:",
            f"Subscription1 has the following virtual networks:\n{vnets_table}"
        ).replace(
            "The virtual networks contain the following subnets:",
            f"The virtual networks contain the following subnets:\n{subnets_table}"
        ).replace(
            "VNETA contains the following subnets:",
            f"VNETA contains the following subnets:\n{vneta_table}"
        )

    # E4 Q84: Notification requirements table
    elif ex == 4 and qid == 84:
        notif_table = (
            "<table><thead><tr><th>Monitoring Signal</th><th>Signal Type</th><th>Notification Recipients</th></tr></thead><tbody>"
            "<tr><td><strong>Ingress</strong></td><td>Metric</td><td>User1, User3</td></tr>"
            "<tr><td><strong>Egress</strong></td><td>Metric</td><td>User1</td></tr>"
            "<tr><td><strong>Delete storage account</strong></td><td>Activity Log</td><td>User1, User2, User3</td></tr>"
            "<tr><td><strong>Restore blob ranges</strong></td><td>Activity Log</td><td>User1, User3</td></tr>"
            "</tbody></table>"
        )
        scenario = scenario.replace(
            "The notification requirements are as follows:",
            f"The notification requirements are as follows:\n{notif_table}"
        )

    return scenario

def build_all_questions():
    questions = []
    
    for idx, (ex, qid) in enumerate(all_missed):
        q_id = f"err-{idx+1:02d}"
        q_dict = e3 if ex == 3 else e4
        q_raw = q_dict[str(qid)]
        exp = q_raw['explanation'].strip()
        meta = q_meta[f"{ex}_{qid}"]
        
        scenario, options, correct_ans, q_type = parse_question_clean(ex, qid)
        scenario = enrich_scenario(ex, qid, scenario)
        distractors = extract_distractors(options, correct_ans, q_type, exp, meta, ex, qid)
        ms_url = extract_ms_learn_url(exp)
        domain_name, domain_code = get_domain_info(meta['domain'])
        
        # Determine verdict text
        if q_type == 'multiple':
            verdict = f"Options {', '.join(correct_ans)} are correct. {meta['takeaway']}"
        elif len(options) == 2 and options[0]['text'] in ('True', 'False'):
            ans_text = 'True' if correct_ans == 'A' else 'False'
            verdict = f"The statement is {ans_text}. {meta['takeaway']}"
        elif len(options) == 2 and options[0]['text'] in ('Yes', 'No'):
            ans_text = 'Yes' if correct_ans == 'A' else 'No'
            verdict = f"The solution {'meets' if correct_ans == 'A' else 'does not meet'} the requirement ({ans_text}). {meta['takeaway']}"
        else:
            correct_opt_text = [o['text'] for o in options if o['id'] == correct_ans][0]
            verdict = f"Option {correct_ans} (\"{correct_opt_text}\") is correct. {meta['takeaway']}"
            
        deep_dive_snippet = select_deep_dive(ex, qid)

        clean_exp = exp.split('Reference(s):')[0].strip()
        core_mechanic_html = f"""
<div style="font-size: 0.9rem; line-height: 1.6;">
  <p><strong>🎯 Core Platform Rule &amp; Architectural Boundary:</strong><br>{meta['core_rule'].replace(chr(10), '<br>')}</p>
  
  <div style="margin: 0.75rem 0; padding: 0.75rem; background: rgba(239, 68, 68, 0.08); border-left: 3px solid #ef4444; border-radius: 4px;">
    <strong>⚠️ The Candidate Trap / Skimming Casualties:</strong><br>
    {meta['trap']}
  </div>

  {deep_dive_snippet}

  <div style="margin-top: 0.75rem;">
    <strong>🔍 Shireen Khan Technical Breakdown:</strong><br>
    {clean_exp.replace(chr(10), '<br>')}
  </div>
</div>
""".strip()

        trigger_constraints = f"Exam #{ex} - Q{qid:02d} | Scenario Category: {meta['title']}. Target requirements and strict constraints governing this configuration."

        q_obj = {
            "id": q_id,
            "examNumber": 34,
            "originalExam": ex,
            "originalQid": qid,
            "domain": domain_name,
            "domainCode": domain_code,
            "topic": f"[Exam #{ex} - Q{qid:02d}] {meta['title']}",
            "scenario": scenario,
            "questionType": q_type,
            "options": options,
            "correctAnswer": correct_ans,
            "explanation": {
                "verdict": verdict,
                "triggerConstraints": trigger_constraints,
                "flawedMentalModel": meta['trap'],
                "coreMechanic": core_mechanic_html,
                "distractors": distractors,
                "heuristic": meta['takeaway'],
                "msLearnUrl": ms_url
            }
        }
        questions.append(q_obj)

    return questions

questions = build_all_questions()
print(f"Generated {len(questions)} question objects.")

out_path = '/home/actual/projects/az-104/exam_questions_errors_3_and_4.js'
with open(out_path, 'w', encoding='utf-8') as f:
    f.write("// AZ-104 Master Error Gauntlet — Exams #3 & #4 (48 Missed Questions)\n")
    f.write("// Complete synthesis with full master note explanations, deep-dive tables, and distractor dissections.\n\n")
    f.write("window.AZ104_EXAM_ERRORS_3_4 = ")
    json.dump(questions, f, indent=2, ensure_ascii=False)
    f.write(";\n")

size_kb = os.path.getsize(out_path) / 1024
print(f"Successfully generated {out_path} ({size_kb:.1f} KB).")
