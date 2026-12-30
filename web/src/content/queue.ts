import type { Manifest } from '../domain/types';
import { unseen } from '../domain/game';
import type { ReadyRound } from './images';
import { fillQueue } from './queue-loader';

export class Queue {
  private ids: string[] = [];
  private ready: ReadyRound[] = [];
  private inflight: Promise<void> | null = null;
  private epoch = 0;
  skipped = new Set<string>();
  private waiters = new Set<() => void>();

  constructor(private manifest: Manifest, seen: Set<string>, private limit = 3) {
    this.ids = unseen(manifest, seen);
  }

  private notify = () => { this.waiters.forEach(fn => fn()); this.waiters.clear(); };

  async fill() {
    if (this.inflight) return this.inflight;
    const epoch = this.epoch;
    const state = { manifest: this.manifest, ids: this.ids, ready: this.ready,
      skipped: this.skipped, limit: this.limit };
    this.inflight = fillQueue(state, () => epoch === this.epoch, this.notify).finally(() => {
      if (epoch === this.epoch) this.inflight = null;
      this.notify();
    });
    return this.inflight;
  }

  async next() {
    void this.fill();
    while (!this.ready.length && this.inflight) {
      await new Promise<void>(resolve => this.waiters.add(resolve));
    }
    const round = this.ready.shift();
    if (round) performance.clearMarks('unseen-prefetch:' + round.challenge.id);
    void this.fill();
    return round;
  }

  reset(manifest: Manifest, seen: Set<string>) {
    this.epoch++; this.inflight = null; this.manifest = manifest;
    this.ready.forEach(round => performance.clearMarks('unseen-prefetch:' + round.challenge.id));
    this.ready = []; this.skipped = new Set(); this.ids = unseen(manifest, seen);
    this.notify();
  }
}
