# 参考链接
1. [Proposal: In-sandbox Guest Agent for consistent snapshot/resume (freeze, fsfreeze, collapse, init hooks)](https://github.com/kubernetes-sigs/agent-sandbox/issues/1237)
	* Why is this needed?
2. [KEP-5823: Pod-Level Checkpoint/Restore](https://github.com/kubernetes/enhancements/blob/72907deaa85eae6e208bc95c5f74dd27c1911345/keps/sig-node/5823-pod-level-checkpoint-restore/README.md)
3. [kata issue: Firecracker checkpoint/restore (snapshot a running VM, restore into a new pod)](https://github.com/kata-containers/kata-containers/issues/13754)
4. [kata issue: runtime-rs: Support Pod-level checkpoint and restore with sandbox service](https://github.com/kata-containers/kata-containers/issues/13653)


# 相关论文
1. **Crab: A Semantics-Aware Checkpoint/Restore Runtime for Agent Sandboxes**
2. [DeltaBox: Scaling Stateful AI Agents with Millisecond-Level Sandbox Checkpoint/Rollback](https://arxiv.org/pdf/2605.22781)
3. 