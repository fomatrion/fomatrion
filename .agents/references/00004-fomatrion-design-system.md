# Fomatrion design system and canvas inventory

Load this reference for precise implementation values or to find the original design for a particular surface. [Generated design-system inventory](../resources/creative-direction/DESIGN-SYSTEM.md) records color use, typography, corners and screens at save time. [Design data](../resources/creative-direction/design.json) holds all named variables and their types.

## Color roles

| Role | Value | Usage |
| --- | --- | --- |
| Fixed logo and app mark | `#1679F4` | Same transparent artwork on light and dark neutral backgrounds |
| Brand cobalt / True Blue | `#0051BA` in `$brand-blue` and the cobalt swatch fill | Public identity and campaign blue |
| Navy | `#00317B` | Text and dark fields |
| Sky | `#78B2FF` | Graphic accents |
| Ice | `#EAF2FF` | Light website fields |
| White | `#FFFFFF` | Paper and canvas |
| Landing-page action | `#175DE5` in `$web-action` | Dark landing-page treatment |
| Landing-page dark fields | `#080F20`, `#0D1930` | Base and alternating page sections |
| Landing-page artwork accents | `#FF693C`, `#FFE5B4` | Coral and cream in showcase and campaign artwork |

The identity canvas labels the cobalt swatch `#0047BA`, while the swatch fill resolves `$brand-blue` to `#0051BA`. Use `#0051BA` when matching the source artwork and token. The label discrepancy remains open. The wordmark blue and landing-page action are separately specified. [Identity swatch](../resources/creative-direction/frames/bgEED.json), [landing page](../resources/creative-direction/frames/mFmIb.json)

## Desktop color pairs

| Role | Light | Dark | Use |
| --- | --- | --- | --- |
| Primary action | `#191919` | `#F5F5F5` | Create and confirm |
| Action hover | `#393939` | `#DDDDDD` | Pointer over primary action |
| Selection | `#DEDEDE` | `#393939` | Active row and bold label |
| Page surface | `#F3F3F3` | `#141414` | Workspace background |
| Panel surface | `#FFFFFF` | `#222222` | Toolbars and inspectors |
| Raised surface | `#F3F3F3` | `#393939` | Menus and popovers |
| Hairline | `#C7C7C7` | `#565656` | Decorative dividers only |
| Primary text | `#191919` | `#F4F4F4` | Headings and labels |
| Secondary text | `#555555` | `#C6C6C6` | Hints and metadata |
| Focus ring | `#191919` | `#F4F4F4` | 2 px outline and 2 px offset |

The design variables also include boundary colors `$ui-boundary-light` (`#747474`) and `$ui-boundary` (`#898989`). [Desktop tokens and sizing](../resources/creative-direction/frames/faFfA.json)

## Dimensions

- Spacing scale in px is 4, 8, 12, 16, 24, 32, 48, 64. Step in multiples of 4 px for controls and 8 px for larger gaps.
- The editor sizing example uses an 80 px tool rail, a 52 px top bar, a 232 px layer inspector and a 40 px status bar.
- Corner radii in px are canvas 0, swatch 5, button 10, card 12, panel 16 and pill 36.
- Use Inter Tight, Inter and IBM Plex Mono in the roles defined in the [creative direction](../context/design-source.md). Other typefaces stored in the source token inventory describe canvas treatments.

## Canvas inventory

| Canvas | Dimensions | Use |
| --- | --- | --- |
| [01 Identity standards](../resources/creative-direction/frames/bgEED.json) | 1440 × 1900 | Platform line, mark clear space, composition, colors and type scale |
| [02 Website and desktop concept](../resources/creative-direction/frames/7ePhX.json) | 1440 × 1900 | Website intro, Sound Studies editor mockup and ten app signatures |
| [03 Communications and product branding](../resources/creative-direction/frames/gUqW6.json) | 1440 × 1900 | Social announcement, presentation cover, business cards, brief and signature examples |
| [04 Design tokens and desktop sizing](../resources/creative-direction/frames/faFfA.json) | 1440 × 1900 | Semantic pairs, type, spacing, editor proportions and radii |
| [05A Brand foundation and strategy](../resources/creative-direction/frames/zI0UQ.json) | 1440 × 1900 | Purpose, mission, vision, values, audience and differentiation |
| [06–13 Visual and application guidelines](../resources/creative-direction/frames/XOiNi.json) | 1440 × 6120 | Modules, photography, product marks, workspace modes, stationery, marketing, motion and governance |
| [09B Layers home](../resources/creative-direction/frames/kh9kQ.json) | 1440 × 1040 | Dark workspace with creation, imports, shortcuts and projects |
| [09B Layers templates](../resources/creative-direction/frames/SjSIG.json) | 1440 × 980 | Template discovery and artwork on a neutral interface |
| [Landing page](../resources/creative-direction/frames/mFmIb.json) | 1440 × 3940 | Hero, app catalog, release story, project proof, download and footer |
| [04 Marketing and campaign direction](../resources/creative-direction/frames/VBjge.json) | 1440 × 1900 | Brand film, launch display, app and feature announcements, challenge, social and digital ad |
| [14 Product stories](../resources/creative-direction/frames/yMcqx.json) | 1440 × 3040 | Afterglow festival and ten cross-app handoffs |
| [15 Sound into shape](../resources/creative-direction/frames/slpjV.json) | 1440 × 2160 | Models microsite, Waves poster, Films teaser, motion and launch sequence |
| [05B Voice, messaging and interaction](../resources/creative-direction/frames/Ev1Fo.json) | 1440 × 1760 | Layers poster copy and focus, selection and primary actions |
| [01B Universal logo](../resources/creative-direction/frames/NbBnG.json) | 1440 × 720 | Same logo on light and dark, fixed ink and contrast checks |
| [01C App icons in both modes](../resources/creative-direction/frames/ovg8A.json) | 1440 × 808 | Transparent blue app marks and usage sizes |

## Named source tokens

These values include canvas-specific styles and aliases. Use the role tables above to choose tokens for current brand and product surfaces.

| Token | Type | Value |
| --- | --- | --- |
| `$a-body` | string | `Inter` |
| `$a-heading` | string | `Inter Tight` |
| `$a-line` | color | `#D6E2F2` |
| `$a-muted` | color | `#526783` |
| `$a-surface` | color | `#F2F6FC` |
| `$app-canvas` | color | `#EBEDF3` |
| `$app-icon-inverse` | color | `#FFFFFF` |
| `$app-ink` | color | `#151C2D` |
| `$app-label` | string | `Inter` |
| `$b-body` | string | `DM Sans` |
| `$b-heading` | string | `Fraunces` |
| `$b-line` | color | `#DADFD9` |
| `$b-muted` | color | `#586B80` |
| `$b-surface` | color | `#F5F4EF` |
| `$brand-blue` | color | `#0051BA` |
| `$brand-light` | color | `#78B2FF` |
| `$brand-navy` | color | `#00317B` |
| `$c-body` | string | `IBM Plex Sans` |
| `$c-heading` | string | `Space Grotesk` |
| `$c-line` | color | `#B9D3F6` |
| `$c-muted` | color | `#45648D` |
| `$c-surface` | color | `#EAF2FF` |
| `$cd-blue` | color | `#0051BA` |
| `$cd-body` | string | `Inter` |
| `$cd-code` | string | `IBM Plex Mono` |
| `$cd-ink` | color | `#08162C` |
| `$cd-margin` | number | `120` |
| `$cd-mist` | color | `#EAF2FF` |
| `$cd-paper` | color | `#FFFFFF` |
| `$cd-sky` | color | `#78B2FF` |
| `$cd-sub` | color | `#45648D` |
| `$cd-title` | string | `Inter Tight` |
| `$ds-action` | color | `#78B2FF` |
| `$ds-hover` | color | `#A1CAFF` |
| `$ds-ice` | color | `#BCD9FF` |
| `$ds-line` | color | `#344F72` |
| `$ds-night` | color | `#08162C` |
| `$ds-panel` | color | `#102440` |
| `$ds-raised` | color | `#193356` |
| `$ds-secondary` | color | `#B5C9E6` |
| `$ds-shadow` | color | `#00317B1A` |
| `$font-mono` | string | `IBM Plex Mono` |
| `$guide-mode-ink` | color | `$brand-navy` |
| `$guide-mode-label` | string | `IBM Plex Mono` |
| `$icon-blue` | color | `$mark-blue` |
| `$icon-charcoal` | color | `#303030` |
| `$icon-label` | string | `Inter` |
| `$layers-font` | string | `Inter` |
| `$layers-gap` | number | `12` |
| `$layers-radius` | number | `10` |
| `$mark-blue` | color | `#1679F4` |
| `$mc-blue` | color | `#0051BA` |
| `$mc-body` | string | `Inter` |
| `$mc-code` | string | `IBM Plex Mono` |
| `$mc-ink` | color | `#08162C` |
| `$mc-mist` | color | `#EAF2FF` |
| `$mc-paper` | color | `#FFFFFF` |
| `$mc-sky` | color | `#78B2FF` |
| `$mc-title` | string | `Inter Tight` |
| `$proof-black` | color | `#000000` |
| `$proof-blue` | color | `$mark-blue` |
| `$space-large` | number | `48` |
| `$space-medium` | number | `24` |
| `$space-small` | number | `16` |
| `$ui-action` | color | `#F5F5F5` |
| `$ui-boundary` | color | `#898989` |
| `$ui-boundary-light` | color | `#747474` |
| `$ui-canvas` | color | `#F3F3F3` |
| `$ui-edge` | color | `#C7C7C7` |
| `$ui-hover` | color | `#DDDDDD` |
| `$ui-ice` | color | `#F4F4F4` |
| `$ui-ink` | color | `#191919` |
| `$ui-line` | color | `#565656` |
| `$ui-muted` | color | `#555555` |
| `$ui-night` | color | `#141414` |
| `$ui-panel` | color | `#222222` |
| `$ui-paper` | color | `#FFFFFF` |
| `$ui-raised` | color | `#393939` |
| `$ui-secondary` | color | `#C6C6C6` |
| `$ui-selected` | color | `#DEDEDE` |
| `$ui-shadow` | color | `#00000020` |
| `$web-action` | color | `#175DE5` |
| `$web-alt` | color | `#0D1930` |
| `$web-bg` | color | `#080F20` |
| `$web-body` | string | `Inter` |
| `$web-clear` | color | `#175DE500` |
| `$web-coral` | color | `#FF693C` |
| `$web-cream` | color | `#FFE5B4` |
| `$web-display` | string | `Inter Tight` |
| `$web-fade` | color | `#080F2000` |
| `$web-glow` | color | `#276FFF` |
| `$web-groove` | color | `#FFFFFF25` |
| `$web-line` | color | `#233656` |
| `$web-muted` | color | `#B5C6E3` |
| `$web-orbit` | color | `#75ACFF36` |
| `$web-paper` | color | `#F7F6EF` |
| `$web-shadow` | color | `#00061699` |
| `$white` | color | `#FFFFFF` |
| `$workspace-shadow` | color | `#00317B30` |
