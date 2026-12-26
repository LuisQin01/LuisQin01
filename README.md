<div align="center">
  <img src="https://readme-typing-svg.herokuapp.com?font=Cascadia+Code&amp;weight=700&amp;size=17&amp;color=0078D7&amp;center=true&amp;pause=100000&amp;lines=Hi%2C%20I%27m%20LuisQin" alt="Hi, I'm LuisQin" />
  <p><b>Currently focused on Agent Infra.</b></p>
  <p><a href="https://x.com/luisqin01">𝕏 @luisqin01</a> · <a href="mailto:luisqin@foxmail.com">📬 Email</a></p>
  <p><code>🎓 Northwestern Polytechnical University</code> · <code>📍 Shanghai</code></p>
</div>

<table align="center" width="100%">
  <tr>
    <td valign="top" width="50%">
      <h4>💼 Work Experience</h4>
      <p><strong>NIO</strong> · <code>Agent Infrastructure Intern</code></p>
      <p>I work on an internal agent runtime built on DeepSeek Harness, focusing on containerized deployment and persistent sandbox workspaces.</p>
      <ul>
        <li><strong>Runtime deployment:</strong> Work on packaging the agent runtime and its dependencies into containers for internal deployment.</li>
        <li><strong>Storage integration:</strong> Connect sandbox workspaces to existing enterprise file storage to persist user files.</li>
        <li><strong>Workspace synchronization:</strong> Synchronize user files and restore workspaces across sessions so users can continue with their saved work.</li>
      </ul>
      <p><strong>Tech:</strong> <code>Python</code> · <code>FastAPI</code> · <code>Docker</code> · <code>MySQL</code></p>
    </td>
    <td valign="top" width="50%">
      <h4>💻 Open Source Experience</h4>
      <p><em>Selected merged contributions in Agent Infrastructure &amp; Runtime.</em></p>
      <p><strong><a href="https://github.com/opensandbox-group/OpenSandbox">OpenSandbox</a> · Contributor</strong></p>
      <ul>
        <li><strong>Sandbox lifecycle:</strong> Prevented stale releases and same-name Kubernetes Pool recreation from recycling or reserving another owner's Pods (<a href="https://github.com/opensandbox-group/OpenSandbox/pull/3588">#3588</a>, <a href="https://github.com/opensandbox-group/OpenSandbox/pull/2973">#2973</a>).</li>
        <li><strong>SDK reliability:</strong> Restored pool acquire policies and cleanup during Redis outages (<a href="https://github.com/opensandbox-group/OpenSandbox/pull/3602">#3602</a>, <a href="https://github.com/opensandbox-group/OpenSandbox/pull/3603">#3603</a>); fixed endpoint readiness and SSE event parsing (<a href="https://github.com/opensandbox-group/OpenSandbox/pull/3609">#3609</a>, <a href="https://github.com/opensandbox-group/OpenSandbox/pull/3610">#3610</a>).</li>
        <li>Hardened PVC persistence verification (<a href="https://github.com/opensandbox-group/OpenSandbox/pull/2956">#2956</a>).</li>
      </ul>
      <p><strong><a href="https://github.com/opensandbox-group/fast-sandbox">Fast Sandbox</a> · Contributor</strong></p>
      <ul>
        <li><strong>MicroVM runtime:</strong> Enabled opt-in VirtIO-PCI for native and OverlayBD Firecracker templates, preserving legacy MMIO restore compatibility (<a href="https://github.com/opensandbox-group/fast-sandbox/pull/261">#261</a>, <a href="https://github.com/opensandbox-group/fast-sandbox/pull/505">#505</a>).</li>
        <li><strong>Recovery:</strong> Rejected stale resume retries during checkpoint capture and rotated stale shared snapshot devices without dropping active leases (<a href="https://github.com/opensandbox-group/fast-sandbox/pull/439">#439</a>, <a href="https://github.com/opensandbox-group/fast-sandbox/pull/314">#314</a>).</li>
      </ul>
      <p><strong><a href="https://github.com/bytedance/deer-flow">DeerFlow</a> · Contributor</strong></p>
      <ul>
        <li><strong>Distributed runtime:</strong> Added Redis Cluster support for atomic sandbox ownership leases and shared E2B capacity tracking (<a href="https://github.com/bytedance/deer-flow/pull/8505">#8505</a>).</li>
        <li>Added audited cross-user schedule management for system admins (<a href="https://github.com/bytedance/deer-flow/pull/8620">#8620</a>); corrected per-call cache-token accounting and benchmark configuration isolation (<a href="https://github.com/bytedance/deer-flow/pull/9207">#9207</a>, <a href="https://github.com/bytedance/deer-flow/pull/8493">#8493</a>).</li>
      </ul>
      <p><strong><a href="https://github.com/stablyai/orca">Orca</a> · Contributor</strong></p>
      <ul>
        <li><strong>Agent orchestration:</strong> Fixed OpenCode ACP background-task cancellation and mail recovery after failed context compaction (<a href="https://github.com/stablyai/orca/pull/65066">#65066</a>, <a href="https://github.com/stablyai/orca/pull/64148">#64148</a>); prevented mismatched project/host targeting (<a href="https://github.com/stablyai/orca/pull/83627">#83627</a>).</li>
      </ul>
      <p><strong><a href="https://github.com/EleutherAI/lm-evaluation-harness">LM Evaluation Harness</a> · Contributor</strong></p>
      <ul>
        <li><strong>Evaluation safety:</strong> Removed unsafe evaluation of model-generated math answers and added regression coverage (<a href="https://github.com/EleutherAI/lm-evaluation-harness/pull/4693">#4693</a>).</li>
      </ul>
    </td>
  </tr>
</table>
