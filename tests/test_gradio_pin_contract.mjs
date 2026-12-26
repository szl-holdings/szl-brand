// SPDX-License-Identifier: Apache-2.0
import assert from 'node:assert/strict';
import { test } from 'node:test';
import { readFileSync } from 'node:fs';
import { pinnedGradioVersion } from '../tools/gradio_pin_contract.mjs';

test('source pins actual Space dependency', () => {
  const src = readFileSync(new URL('../pyproject.toml', import.meta.url), 'utf8');
  assert.equal(pinnedGradioVersion(src), '6.34.0');
});
test('rejects unpinned/missing/double/conflicting declared versions', () => {
  for (const src of [
    '', 'space = []',
    'space = ["gradio>=6.32.0"]',
    'space = ["gradio==6.32.0", "some-other-dep==1.0"]',
    'space = ["gradio==6.32.0"]\nspace = ["gradio==6.34.0"]',
  ]) assert.throws(() => pinnedGradioVersion(src));
});
test('extracts the reviewed version from a multiline Space extra', () => {
  assert.equal(pinnedGradioVersion('space = [\n  "gradio==6.34.0",\n]'), '6.34.0');
});

test('reviewed release pin rejects an older or newer exact version', () => {
  for (const version of ['6.33.0', '6.35.0']) {
    const actual = pinnedGradioVersion(`space = ["gradio==${version}"]`);
    assert.equal(actual, version);
    assert.throws(() => assert.equal(actual, '6.34.0'), { code: 'ERR_ASSERTION' });
  }
});
