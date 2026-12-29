#!/usr/bin/env python3
"""Rebuild the five editable mechanism diagrams and a synthetic four-panel example."""
from contextlib import contextmanager
from html import escape
import json
import os
from pathlib import Path
import subprocess
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

import matplotlib
import numpy as np

matplotlib.use('Agg')
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'img/figures/advanced'
BUNDLE = ROOT / 'downloads/figures-advanced/editable-figures.zip'
INK, MUTED, RULE, WHITE = '#183349', '#466176', '#cbd8e1', '#ffffff'
BLUE, GREEN, AMBER, PLUM = '#216598', '#08776b', '#b65220', '#714f86'
SKY, MINT, PEACH, LILAC = '#e9f3fb', '#e3f5ef', '#fff1e5', '#f2edf8'
COLORS = [BLUE, GREEN, AMBER]
LIGHTS = [SKY, MINT, PEACH]
FONT = 'DejaVu Sans,Arial,sans-serif'
WIDTH = 1200
# Keep packaged PDF / SVG metadata stable when rebuilding on the same machine.
os.environ.setdefault('SOURCE_DATE_EPOCH', '1704067200')


class Diagram:
    """Use a common physical width and named SVG groups for editing in Inkscape."""

    def __init__(self, title, desc, height):
        self.lines = []
        self.add(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {WIDTH} {height}" '
                 f'width="182mm" height="{height * 182 / WIDTH:.3f}mm" role="img">')
        self.add(f'<title>{escape(title)}</title><desc>{escape(desc)}</desc>')
        self.add('<defs>')
        for color in (INK, MUTED, BLUE, GREEN, AMBER, PLUM):
            self.add(f'<marker id="end-{color[1:]}" markerUnits="userSpaceOnUse" '
                     'viewBox="0 0 12 12" refX="11.4" refY="6" '
                     'markerWidth="12" markerHeight="12" orient="auto">'
                     f'<path d="M0 0 L12 6 L0 12 L2 6 Z" fill="{color}"/></marker>')
        self.add('</defs>')
        self.rect(0, 0, WIDTH, height, WHITE, radius=0)

    def add(self, value):
        self.lines.append(value)

    @contextmanager
    def group(self, name):
        self.add(f'<g id="{name}">')
        yield
        self.add('</g>')

    def label(self, x, y, text, size=22, color=INK, bold=False, anchor='middle'):
        self.add(f'<text x="{x}" y="{y}" text-anchor="{anchor}" fill="{color}" '
                 f'font-family="{FONT}" font-size="{size}" font-weight="{700 if bold else 400}">'
                 f'{escape(str(text))}</text>')

    def rect(self, x, y, w, h, fill='none', line='none', radius=5, weight=1.8, dash=''):
        pattern = f' stroke-dasharray="{dash}"' if dash else ''
        self.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{radius}" '
                 f'fill="{fill}" stroke="{line}" stroke-width="{weight}"{pattern}/>')

    def dot(self, x, y, r=4, color=INK):
        self.add(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{color}"/>')

    def path(self, d, color=MUTED, width=2.2, dash='', fill='none', tip=False):
        extra = f' marker-end="url(#end-{color[1:]})"' if tip else ''
        if dash:
            extra += f' stroke-dasharray="{dash}"'
        self.add(f'<path d="{d}" stroke="{color}" stroke-width="{width}" fill="{fill}" '
                 f'stroke-linejoin="round" stroke-linecap="round"{extra}/>')

    def arrow(self, d, color=INK, dash=''):
        # One path per connection. A bend must never produce an arrowhead.
        self.path(d, color, 2.5, dash, tip=True)

    def block(self, x, y, w, h, title, fill, line, size=22):
        self.rect(x, y, w, h, fill, line, radius=7)
        self.label(x + w / 2, y + h / 2 + size * .34, title, size, INK, True)

    def row(self, x, y, caption, fill, line, w=270, h=46, size=21):
        self.block(x - w / 2, y, w, h, caption, fill, line, size)

    def rule(self, x1, y, x2):
        self.path(f'M{x1} {y} H{x2}', RULE, 1.7)

    def save(self, slug):
        path = OUT / (slug + '.svg')
        path.write_text('\n'.join(self.lines + ['</svg>', '']), encoding='utf-8')
        for fmt in ('pdf', 'png'):
            command = ['inkscape', str(path), f'--export-type={fmt}',
                       f'--export-filename={path.with_suffix("." + fmt)}']
            if fmt == 'png':
                command.append('--export-width=2150')
            subprocess.run(command, check=True, stdout=subprocess.DEVNULL)


def industrial():
    f = Diagram('Industrial decision loop',
                'Conceptual example. A rejected candidate returns to planning. Only checked '
                'outcomes from reviewed actions return to the record store.', 586)
    with f.group('state-window'):
        f.label(130, 41, 'Observation', 25, bold=True)
        f.rect(20, 66, 220, 178, '#f7fafd', RULE)
        for y in [115, 159, 203]:
            f.rule(38, y, 222)
        f.rect(161, 82, 58, 121, SKY, radius=0)
        f.path('M38 148 L50 155 60 143 74 152 84 125 96 131 102 112 119 130 '
               '133 125 142 152 156 141 171 148 179 116 195 124 207 110 218 104', BLUE, 3.4)
        f.path('M38 191 L56 186 69 197 85 188 101 192 122 178 134 183 '
               '149 163 160 175 182 169 199 182 218 174', GREEN, 3.4)
        f.path('M161 84 V203', MUTED, 1.7, '5 5')
        f.label(130, 231, 'Recent signals', 20, MUTED)
        f.label(130, 279, 'Current regime', 21, MUTED)
    with f.group('retrieve-records'):
        f.label(411, 41, 'Retrieval', 25, bold=True)
        f.rect(283, 55, 254, 199, '#f7fafd', RULE)
        for i, (text, ok) in enumerate([('Matched', True), ('Expired', False), ('Matched', True)]):
            y = 66 + i * 64
            color = GREEN if ok else MUTED
            f.rect(301, y, 220, 50, MINT if ok else WHITE, GREEN if ok else RULE)
            f.label(337, y + 32, f'R{i + 1}', 21, color, True)
            f.path(f'M370 {y+9} v32', RULE, 1.6)
            f.label(439, y + 32, text, 20, color)
        f.label(411, 279, 'Check relevance', 21, MUTED)
        f.arrow('M240 155 H281')
        f.path('M521 91 H555 V219 H521', GREEN, 2.5)
        f.dot(555, 155, 4, GREEN)
        f.arrow('M555 155 H587', GREEN)
    with f.group('plan-and-simulate'):
        f.label(708, 41, 'Simulation', 25, bold=True)
        f.rect(589, 66, 238, 178, '#f7fafd', RULE)
        f.path('M607 84 V207 H811', MUTED, 1.8)
        f.path('M609 118 H811', AMBER, 2.1, '8 6')
        f.label(799, 108, 'Limit', 18, AMBER, False, 'end')
        f.path('M609 186 H635 C661 186 666 87 701 89 S748 154 810 149', AMBER, 3.2)
        f.path('M609 186 H635 C660 186 670 136 704 135 S751 151 810 149', BLUE, 3.2)
        f.label(708, 232, 'Plan horizon', 20, MUTED)
        f.arrow('M827 155 H898')
    with f.group('decision'):
        f.label(1029, 41, 'Constraint test', 25, bold=True)
        f.path('M900 155 L1029 65 1158 155 1029 245 Z', AMBER, 2.4, fill=PEACH)
        f.label(1029, 149, 'Within', 23, bold=True)
        f.label(1029, 179, 'limits?', 23, bold=True)
        f.arrow('M1029 245 V310 H708 V247', AMBER, '8 6')
        f.label(866, 297, 'No · replan', 21, AMBER, True)
        f.arrow('M1158 155 H1181 V439 H1155', GREEN)
        f.label(1116, 295, 'Yes', 22, GREEN, True)
    with f.group('review-and-monitor'):
        f.label(1011, 366, 'Review & monitor', 24, bold=True)
        f.rect(865, 387, 288, 105, SKY, BLUE)
        f.label(1009, 429, 'Operator approval', 21, BLUE, True)
        f.label(1009, 465, 'Observe response', 21)
        f.arrow('M865 439 H790')
    with f.group('validate'):
        f.label(659, 366, 'Verify outcome', 24, bold=True)
        f.rect(528, 387, 260, 105, WHITE, RULE)
        f.path('M545 474 H770 M545 474 V402', RULE, 1.7)
        f.path('M546 469 H568 C602 469 595 408 627 408 S668 449 710 438 H771', BLUE, 3)
        f.path('M546 469 H568 C600 469 614 419 638 418 S681 438 716 435 H771', MUTED, 2.7, '8 6')
        f.path('M531 522 h31', BLUE, 3)
        f.label(571, 529, 'Seen', 19, MUTED, anchor='start')
        f.path('M632 522 h31', MUTED, 2.7, '7 5')
        f.label(674, 529, 'Predicted', 19, MUTED, anchor='start')
        f.arrow('M528 439 H450', GREEN)
    with f.group('write-back'):
        f.label(271, 366, 'Experience store', 24, bold=True)
        f.rect(90, 387, 358, 105, MINT, GREEN)
        f.label(269, 429, 'Context · action · outcome', 21, GREEN, True)
        f.label(269, 465, 'Validity and provenance', 21)
        f.label(269, 529, 'Only verified records', 19, MUTED)
        f.arrow('M90 439 H46 V315 H263 V220 H281', GREEN)
        f.label(141, 306, 'Reuse', 20, GREEN, True)
    return f


def transformer():
    f = Diagram('Transformer · post-norm architecture',
                'Each attention and feed-forward operation has a residual connection. '
                'Decoder queries attend to keys and values from encoder memory.', 724)
    for center, title in [(235, 'Encoder'), (963, 'Decoder')]:
        f.label(center, 34, title, 25, bold=True)
        f.rect(center - 204, 110, 408, 467, '#f7fafd', RULE, radius=12, dash='8 5')
        f.label(center - 183, 148, 'N×', 22, MUTED, True, 'start')
        f.row(center, 613, 'Embedding + position', SKY, BLUE, 330, 52, 21)
        f.arrow(f'M{center} 613 V547')
        f.arrow(f'M{center} 682 V667')
    f.label(235, 706, 'Source tokens', 22, MUTED)
    f.label(963, 706, 'Shifted output tokens', 22, MUTED)
    f.label(235, 83, 'Encoder memory', 23, BLUE, True)
    f.label(963, 83, 'Linear → softmax', 23, GREEN, True)
    f.arrow('M235 143 V94', BLUE)
    f.arrow('M963 143 V94', GREEN)

    def layer(center, base, layer_id, name, color, light, height=144):
        with f.group(layer_id):
            top = base - height + 34
            f.row(center, base - 46, name, light, color, 280, 46, 21)
            f.row(center, top, 'Add & Norm', WHITE, MUTED, 218, 39, 20)
            f.arrow(f'M{center} {base-46} V{top+41}')
            # The skip connection branches before the sublayer and joins its own normalizer.
            side = center + 173
            f.dot(center, base + 15, 4)
            f.arrow(f'M{center} {base+15} H{side} V{top+19} H{center+111}', MUTED)
            return top

    enc_mid = layer(235, 545, 'encoder-attention', 'Self-attention', BLUE, SKY, 194)
    f.arrow(f'M235 {enc_mid} V306')
    layer(235, 304, 'encoder-feed-forward', 'Feed-forward', AMBER, PEACH, 195)
    dec_low = layer(963, 545, 'decoder-attention', 'Masked self-attention', BLUE, SKY)
    f.arrow(f'M963 {dec_low} V401')
    dec_mid = layer(963, 399, 'decoder-cross', 'Cross-attention', GREEN, MINT)
    f.arrow(f'M963 {dec_mid} V255')
    layer(963, 253, 'decoder-feed-forward', 'Feed-forward', AMBER, PEACH)
    with f.group('query-key-value'):
        f.dot(235, 122, 4.5, BLUE)
        f.arrow('M235 122 H598 V376 H821', BLUE)
        f.label(616, 212, 'Memory', 21, BLUE, True, 'start')
        f.label(616, 243, 'from last', 19, MUTED, anchor='start')
        f.label(616, 269, 'layer', 19, MUTED, anchor='start')
        f.label(704, 361, 'K, V', 22, BLUE, True)
        f.label(936, 425, 'Q', 21, GREEN, True)
    with f.group('causal-mask'):
        f.label(598, 447, 'Causal mask', 22, bold=True)
        for i in range(4):
            for j in range(4):
                f.rect(534 + j * 33, 467 + i * 33, 29, 29,
                       BLUE if j <= i else '#edf1f5', radius=2)
        f.label(598, 633, 'Blue cells are', 19, MUTED)
        f.label(598, 659, 'visible to query', 19, MUTED)
    return f


def clip():
    f = Diagram('Contrastive image–text learning',
                'A batch of four example pairs is projected and normalized. The diagonal '
                'gives training targets for two cross-entropies over the same logits.', 570)
    with f.group('pairs'):
        f.label(123, 42, 'Paired batch', 24, bold=True)
        for i, (caption, bg, fg) in enumerate([
                ('moon', LILAC, PLUM), ('tree', MINT, GREEN),
                ('sun', PEACH, AMBER), ('wave', SKY, BLUE)]):
            y = 90 + 82 * i
            f.rect(22, y, 60, 60, bg, radius=6)
            x = 52
            if i == 0:
                f.dot(x, y + 30, 19, fg)
                f.dot(x + 8, y + 23, 17, bg)
            elif i == 1:
                f.path(f'M{x} {y+29} v20', fg, 4)
                f.path(f'M{x} {y+9} l-17 31 h34 Z', fg, 1, fill=fg)
            elif i == 2:
                f.dot(x, y + 30, 11, fg)
                for a in np.arange(8) * np.pi / 4:
                    dx, dy = np.sin(a), np.cos(a)
                    f.path(f'M{x+16*dx:.2f} {y+30+16*dy:.2f} l{6*dx:.2f} {6*dy:.2f}', fg, 3)
            else:
                for k in range(2):
                    f.path(f'M32 {y+27+11*k} q9 -12 20 0 t20 0', fg, 3.5)
            f.label(96, y + 38, f'“{caption}”', 21, anchor='start')
        f.path('M198 89 h9 v309 h-9', MUTED)
        f.dot(207, 143)
        f.dot(207, 339)
        f.arrow('M207 143 H262', BLUE)
        f.arrow('M207 339 H262', GREEN)
    with f.group('dual-encoder'):
        f.label(371, 42, 'Two encoders', 24, bold=True)
        for y, title, feature, color, bg in [(90, 'Image', 'I', BLUE, SKY), (286, 'Text', 'T', GREEN, MINT)]:
            f.rect(264, y, 201, 106, bg, color, radius=7)
            f.label(364, y + 42, title + ' encoder', 21, color, True)
            f.label(364, y + 78, 'Project · L2 norm', 19)
            f.arrow(f'M465 {y+53} H495', color)
            for j in range(4):
                for k in range(3):
                    f.rect(498 + k * 16, y + 14 + j * 21, 14, 18,
                           color if (j + k) % 3 == 1 else bg, radius=1)
            f.label(521, y + 126, feature, 22, color, True)
        f.arrow('M546 143 H581 V210', BLUE)
        f.arrow('M546 339 H581 V262', GREEN)
        f.add(f'<circle cx="581" cy="236" r="23" fill="{WHITE}" stroke="{MUTED}" stroke-width="2"/>')
        f.label(581, 244, '×', 25, bold=True)
        f.arrow('M606 236 H667')
    with f.group('batch-similarity'):
        f.label(762, 42, 'Pair scores', 24, bold=True)
        for i in range(4):
            f.label(695 + 50 * i, 116, 'T' + str(i + 1), 19, GREEN, True)
            f.label(647, 163 + 50 * i, 'I' + str(i + 1), 19, BLUE, True)
            for j in range(4):
                selected = i == j
                tint = ['#f0f5f8', '#dbe9f2', '#e2f0ee'][(i + 2 * j) % 3]
                f.rect(672 + 50 * j, 133 + i * 50, 46, 46, INK if selected else tint, radius=2)
                if selected:
                    f.path(f'M{685+50*i} {156+50*i} l7 7 13 -15', WHITE, 3.5)
        f.rect(670, 181, 200, 50, 'none', BLUE, 3, 2.6)
        f.rect(720, 131, 50, 200, 'none', GREEN, 3, 2.6)
        f.label(767, 405, 'Matched diagonal', 20, MUTED)
        f.arrow('M868 206 H934', BLUE)
        f.arrow('M745 331 V354 H898 V306 H934', GREEN)
    with f.group('directional-losses'):
        f.label(1058, 42, 'Two directions', 24, bold=True)
        f.label(1058, 107, 'For image 2', 21, BLUE, True)
        f.label(1058, 144, 'Compare texts', 20)
        f.label(1058, 262, 'For text 2', 21, GREEN, True)
        f.label(1058, 377, 'Compare images', 20)
        for j in range(4):
            for y, key, color, bg in [(183, 'T', BLUE, SKY), (283, 'I', GREEN, MINT)]:
                x = 939 + 60 * j
                f.rect(x, y, 55, 46, color if j == 1 else bg, radius=4)
                f.label(x + 27.5, y + 30, key + str(j + 1), 19, WHITE if j == 1 else INK, j == 1)
        f.rule(22, 447, 1177)
        f.label(245, 494, 'S = exp(t) · I Tᵀ', 26, bold=True)
        f.label(245, 533, 't is a learned logit scale', 20, MUTED)
        f.label(843, 494, 'Loss = ½ (CE over rows + CE over columns)', 25, bold=True)
        f.label(843, 533, 'Each target is its paired index in the batch', 20, MUTED)
    return f


def switch():
    probs = [[.76, .16, .08], [.12, .81, .07], [.11, .21, .68],
             [.70, .12, .18], [.25, .55, .20]]
    route = np.argmax(probs, axis=1)
    assert np.allclose(np.sum(probs, axis=1), 1)
    assert np.max(np.bincount(route)) <= 2
    f = Diagram('Switch Transformer · top-1 dispatch',
                'Five illustrative tokens select three experts. Each routed output is '
                'weighted by its selected probability, then restored to the input order.', 596)
    with f.group('router'):
        f.label(176, 43, 'Router probabilities', 24, bold=True)
        for j in range(3):
            f.label(118 + 92 * j, 99, 'E' + str(j + 1), 21, COLORS[j], True)
        for i, row in enumerate(probs):
            y = 124 + 72 * i
            f.label(39, y + 34, 'x' + str(i + 1), 22, bold=True)
            for j, v in enumerate(row):
                x, keep = 77 + j * 92, j == route[i]
                f.rect(x, y, 82, 53, COLORS[j] if keep else '#f1f5f8')
                f.label(x + 41, y + 34, f'{v:.2f}', 21, WHITE if keep else MUTED, keep)
    with f.group('expert-batches'):
        f.label(594, 43, 'Top-1 dispatch', 24, bold=True)
        f.label(594, 87, 'Capacity of two tokens', 20, MUTED)
        for k, y in enumerate((118, 242, 366)):
            f.rect(484, y, 220, 102, LIGHTS[k], COLORS[k], 7)
            f.label(594, y + 31, f'Expert {k + 1} · FFN', 21, COLORS[k], True)
            ids = [i for i in range(len(route)) if route[i] == k]
            for u in range(2):
                x = 512 + 89 * u
                if u < len(ids):
                    f.rect(x, y + 46, 74, 41, WHITE, COLORS[k], radius=4)
                    f.label(x + 37, y + 74, 'x' + str(ids[u] + 1), 21, COLORS[k], True)
                else:
                    f.rect(x, y + 46, 74, 41, 'none', MUTED, radius=4, dash='4 5')
                    f.label(x + 37, y + 74, 'Free', 18, MUTED)
    with f.group('dispatch-and-restore'):
        f.label(993, 43, 'Restore token order', 24, bold=True)
        f.label(993, 87, 'Gate × expert output', 20, MUTED)
        for i, k in enumerate(route):
            y = 150 + i * 72
            end = [150, 274, 405, 189, 313][i]
            incoming = f'M351 {y} C407 {y} 429 {end} 481 {end}'
            outgoing = f'M706 {end} C756 {end} 780 {y} 831 {y}'
            for connector in [incoming, outgoing]:
                f.path(connector, WHITE, 8)
                f.arrow(connector, COLORS[k])
            f.rect(834, y - 26, 344, 53, LIGHTS[k])
            f.label(1006, y + 8, f'y{i+1} = {probs[i][k]:.2f} × E{k+1}(x{i+1})', 23, COLORS[k], True)
        f.rule(23, 501, 1177)
        f.label(24, 542, 'Training objective', 22, bold=True, anchor='start')
        f.label(277, 542, 'Task loss + auxiliary load-balancing loss', 22, anchor='start')
        f.label(24, 578, 'Illustrative router scores. All five tokens fit within capacity.', 19, MUTED, anchor='start')
    return f


def alignment():
    f = Diagram('Learning from preferences · PPO and DPO',
                'Reward fitting with online rollouts above. Direct offline optimization '
                'of paired log probability ratios below. Both start with preference pairs.', 728)
    with f.group('shared-examples'):
        f.label(148, 188, 'Preference data', 24, bold=True)
        f.rect(17, 219, 262, 225, '#f7fafd', RULE, 10)
        f.label(148, 265, 'Prompt x', 24, bold=True)
        for y, text, bg, color in [(292, 'Chosen y⁺', MINT, GREEN), (365, 'Rejected y⁻', PEACH, AMBER)]:
            f.rect(36, y, 224, 55, bg, color)
            f.label(148, y + 35, text, 22, color, True)
        f.path('M279 332 H316', INK, 2.5)
        f.dot(316, 332)
        f.arrow('M316 332 V133 H361')
        f.path('M316 332 V488', INK, 2.5)
        f.dot(316, 488)
        f.arrow('M316 488 H361')
        f.arrow('M316 488 V615 H361')
        f.label(148, 487, 'Same prompt,', 20, MUTED)
        f.label(148, 517, 'ranked answers', 20, MUTED)
    with f.group('ppo'):
        f.label(363, 42, 'a   RLHF with PPO', 25, BLUE, True, 'start')
        f.label(1178, 42, 'Online policy rollouts', 21, MUTED, anchor='end')
        for x, width, first, second, bg, color in [
                (363, 223, 'Fit reward', 'from pairs', SKY, BLUE),
                (649, 209, 'Score rollout', 'fixed reward', PEACH, AMBER),
                (957, 219, 'Sample y', 'current policy', SKY, BLUE)]:
            f.rect(x, 87, width, 92, bg, color, 7)
            f.label(x + width / 2, 125, first, 22, color, True)
            f.label(x + width / 2, 157, second, 20)
        f.arrow('M586 133 H647')
        f.arrow('M957 133 H860', BLUE)
        f.label(909, 116, 'y', 22, BLUE, True)
        f.arrow('M754 179 V236', AMBER)
        f.label(771, 214, 'Reward', 19, AMBER, anchor='start')
        f.block(363, 238, 243, 73, 'Fixed reference', WHITE, MUTED, 21)
        f.arrow('M606 275 H743', MUTED)
        f.label(675, 257, 'KL term', 20, MUTED)
        f.block(745, 238, 257, 73, 'PPO update', SKY, BLUE, 22)
        f.arrow('M1002 275 H1067 V181', BLUE)
    f.rule(363, 353, 1176)
    with f.group('dpo'):
        f.label(363, 407, 'b   Direct preference optimization', 25, GREEN, True, 'start')
        f.label(1178, 407, 'Offline pairs', 21, MUTED, anchor='end')
        f.block(363, 452, 243, 73, 'Trainable policy', MINT, GREEN, 21)
        f.block(363, 579, 243, 73, 'Fixed reference', WHITE, MUTED, 21)
        f.arrow('M606 488 H689', GREEN)
        f.arrow('M606 615 H689', MUTED)
        f.rect(691, 452, 485, 200, WHITE, GREEN, 8)
        f.label(933, 490, 'Log probability ratio for each y', 21, GREEN, True)
        f.add(f'<text x="933" y="533" font-size="23" text-anchor="middle" '
              f'fill="{INK}" font-family="{FONT}">Δ(y) = log π(y | x) − log π'
              '<tspan dy="6" font-size="17">ref</tspan><tspan dy="-6">(y | x)</tspan></text>')
        f.rule(718, 551, 1150)
        f.label(933, 587, 'Loss for one preference pair', 21, GREEN, True)
        f.label(933, 629, '−log σ( β [Δ(y⁺) − Δ(y⁻)] )', 24)
        f.path('M651 620 V610', WHITE, 9)
        f.arrow('M1074 652 V694 H651 V512 H608', GREEN, '8 6')
        f.label(861, 684, 'Update policy', 20, GREEN)
    return f


def evaluation():
    """Panel b and d share every observation. Panels a and c are separate illustrations."""
    rng = np.random.default_rng(42)
    mean = np.array([[.82, .69, .61], [.88, .81, .75], [.90, .85, .82]])
    data = rng.normal(mean[:, :, None], .035, (3, 3, 20))
    np.savetxt(OUT / 'synthetic-runs.csv',
               np.array([(m, c, r, data[m, c, r]) for m, c, r in np.ndindex(data.shape)]),
               delimiter=',', header='method,condition,independent_simulated_run,success_fraction',
               comments='')
    plt.rcParams.update({'font.size': 10, 'svg.fonttype': 'none', 'pdf.fonttype': 42,
                         'font.family': 'DejaVu Sans', 'svg.hashsalt': 'industrial-evaluation',
                         'axes.spines.top': False, 'axes.spines.right': False,
                         'axes.labelcolor': INK, 'axes.edgecolor': MUTED, 'axes.linewidth': .8,
                         'text.color': INK, 'xtick.color': MUTED, 'ytick.color': MUTED,
                         'legend.frameon': False, 'legend.fontsize': 8.5})
    fig, ((a, b), (c, d)) = plt.subplots(2, 2, figsize=(10, 6.8), layout='constrained')
    for ax, title in zip([a, b, c, d], ['a   Disturbance response', 'b   Mean and approximate 95% CI',
                                       'c   Cost and success fraction', 'd   Means by condition']):
        ax.set_title(title, loc='left', size=12, weight='bold', pad=10)
    for ax in (a, b, c):
        ax.set_axisbelow(True)
        ax.grid(axis='y', color='#e4ecf1', lw=.7)
    time = np.linspace(0, 100, 160)
    elapsed = np.maximum(time - 25, 0)
    methods = [f'Method {i + 1}' for i in range(3)]
    conditions = ['Nominal', 'Shift A', 'Shift B']
    for i, col in enumerate(COLORS):
        a.plot(time, 1 + (.3 - .07 * i) * np.exp(-elapsed / 18) * np.sin(elapsed / 5),
               color=col, label=methods[i], linestyle=['-', '--', '-.'][i], linewidth=1.8)
        b.errorbar(np.arange(3) + (i - 1) * .07, data[i].mean(1),
                   yerr=data[i].std(1, ddof=1) / np.sqrt(20) * 1.96,
                   marker=['o', 's', '^'][i], color=col, label=methods[i],
                   capsize=3, lw=1.5, elinewidth=1.1)
    a.axhline(1.2, color=MUTED, ls=':', label='Example limit')
    a.set(xlabel='Time (a.u.)', ylabel='Normalized output', xlim=(0, 100), ylim=(.92, 1.22))
    a.legend(loc='upper right', bbox_to_anchor=(1, .91), borderaxespad=0)
    b.set(xticks=range(3), xticklabels=conditions, ylabel='Success fraction',
          xlabel='20 simulated runs per method and condition', ylim=(.56, 1.0), xlim=(-.25, 2.2))
    b.legend(loc='upper center', bbox_to_anchor=(.5, 1.02), ncol=3, columnspacing=1, handlelength=1.4)
    cost, score = np.array([1, 2, 3, 4, 5]), np.array([.72, .79, .77, .85, .83])
    front = [i for i in range(len(cost)) if not np.any((cost < cost[i]) & (score >= score[i]))]
    c.scatter(cost, score, color='#92a4b0')
    c.plot(cost[front], score[front], 'o--', color=BLUE, label='Pareto frontier')
    c.legend(loc='upper left')
    c.set(xlabel='Inference cost (a.u.)', ylabel='Success fraction', xticks=cost, ylim=(.70, .88))
    image = d.pcolormesh(np.arange(4) - .5, np.arange(4) - .5, data.mean(2),
                         vmin=.5, vmax=1, cmap='Blues', edgecolors='white', linewidth=1.5)
    d.invert_yaxis()
    d.set(xticks=range(3), xticklabels=conditions, yticks=range(3), yticklabels=methods)
    d.tick_params(length=0, pad=5)
    for spine in d.spines.values():
        spine.set_visible(False)
    for i, j in np.ndindex((3, 3)):
        value = data[i, j].mean()
        d.text(j, i, f'{value:.2f}', ha='center', va='center',
               color=WHITE if value > .81 else '#10263b', size=11, weight='bold')
    cb = fig.colorbar(image, ax=d, label='Success fraction')
    cb.solids.set_rasterized(False)
    fig.suptitle('Simulated examples   /   Panels b and d use the same observations',
                 fontsize=11, color=MUTED)
    for ext in ('svg', 'pdf', 'png'):
        path = OUT / ('industrial-evaluation.' + ext)
        fig.savefig(path, dpi=220)
        if ext == 'svg':
            path.write_text(''.join(line.rstrip() + '\n' for line in path.read_text().splitlines()))
    plt.close(fig)


EXAMPLES = [
    {
        "slug": "industrial-agent",
        "title": "工业智能体 · 有约束的闭环决策",
        "why": "以波形和候选曲线示意工况、仿真与约束检查。被拒绝的方案返回规划，核验过的结果才写回经验库。",
        "source": ""
    },
    {
        "slug": "transformer-expanded",
        "title": "Transformer · 编码器与因果解码器",
        "why": "从下往上读编码器和解码器，沿输出追踪交叉注意力所需的键、值与查询。子层采用后归一化。",
        "source": "https://papers.nips.cc/paper/7181-attention-is-all-you-need.pdf"
    },
    {
        "slug": "clip-expanded",
        "title": "CLIP · 从双编码器到对比目标",
        "why": "用四对图文演示向量归一化、批内相似度和双向交叉熵。",
        "source": "https://proceedings.mlr.press/v139/radford21a.html"
    },
    {
        "slug": "switch-expanded",
        "title": "Switch Transformer · 稀疏路由",
        "why": "展开 token 路由、top-1 分发、专家容量、概率加权合并及辅助负载均衡目标。",
        "source": "https://www.jmlr.org/papers/v23/21-0998.html"
    },
    {
        "slug": "alignment-expanded",
        "title": "RLHF / DPO · 对齐训练路径",
        "why": "区分奖励模型拟合、在线策略采样与离线偏好优化，并标出冻结参考模型的角色。",
        "source": "https://proceedings.neurips.cc/paper_files/paper/2023/hash/a85b405ed65c6477a4fe8302b5e06ce7-Abstract.html"
    },
    {
        "slug": "industrial-evaluation",
        "title": "工业评估 · 从动态响应到跨工况证据",
        "why": "曲线与成本示例独立构造。区间图和热图共享 180 个模拟观测。",
        "source": ""
    }
]

README = """# Editable research figure examples

These are independent mechanism studies and synthetic examples. See manifest.json
for the underlying papers. To compare a paper with its faithful reconstruction,
visit https://xplore-lab.github.io/figures/#fig-original-comparison.

Labels, shapes and connectors are editable in the SVG files. Named groups organize
the five mechanisms. Edit these in Inkscape or edit the Python source and run
`python scripts/build_advanced_figures.py` from the unpacked folder. Rebuilding
requires Python 3.10+, NumPy, Matplotlib and the Inkscape command line. Keep a separate copy of
any manual edits, since running the script regenerates the diagrams.

The industrial loop is a design illustration. The CLIP drawing uses four example
pairs and schematic scores. The Switch example assumes enough expert capacity.
The Transformer diagram uses post-norm blocks. The DPO panel shows one pair's loss.

The CSV uses seed 42 and zero-based indices for 3 methods, 3 conditions and
20 independent simulated draws per cell. The plots label methods from 1 to 3.
Conditions 0, 1 and 2 are Nominal, Shift A and Shift B. Intervals use the sample
mean plus or minus 1.96 sample standard errors, an approximate normal interval.
Panel d reuses panel b observations. Panels a and c use separate constructed
traces and points. All values are illustrative.
"""


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    BUNDLE.parent.mkdir(parents=True, exist_ok=True)
    renderers = [industrial, transformer, clip, switch, alignment]
    for row, draw in zip(EXAMPLES[:-1], renderers, strict=True):
        draw().save(row['slug'])
    evaluation()
    (OUT / 'manifest.json').write_text(json.dumps(EXAMPLES, ensure_ascii=False, indent=2) + '\n')
    (OUT / 'README.md').write_text(README)
    files = [OUT / (item['slug'] + '.' + fmt) for item in EXAMPLES for fmt in ['svg', 'png', 'pdf']]
    files += [OUT / 'README.md', OUT / 'manifest.json', OUT / 'synthetic-runs.csv', Path(__file__).resolve()]
    with ZipFile(BUNDLE, 'w') as package:
        for file in files:
            entry = ZipInfo(file.relative_to(ROOT).as_posix())
            entry.external_attr = 0o100644 << 16
            package.writestr(entry, file.read_bytes(), compress_type=ZIP_DEFLATED, compresslevel=9)
    print(f'Built {len(EXAMPLES)} figures and {BUNDLE.name}')


if __name__ == '__main__':
    main()
