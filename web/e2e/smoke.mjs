// Browser acceptance: exact built assets, unchanged regression scenarios.
import * as setup from './smoke/setup.mjs';
import { mobile } from './smoke/mobile.mjs';
import { playtest } from './smoke/playtest.mjs';
import { desktop } from './smoke/desktop.mjs';
import { exhaustion } from './smoke/exhaustion.mjs';
import { rotation } from './smoke/rotation.mjs';
import { recovery } from './smoke/recovery.mjs';

try {
  for (const scenario of [mobile, playtest, desktop, exhaustion, rotation, recovery]) {
    await scenario({...setup,base:setup.base+'/?collection=all'});
  }
} finally {
  await setup.close();
}
