# Website design and narrative style guide

Control Group | DATA 3301 | Fall 2026

## References and inspiration

- User-supplied dark textured UI reference: [screenshot.png](screenshot.png) (visual direction).
- Jake VanderPlas, [Is Seattle Really Seeing an Uptick in Cycling?](https://jakevdp.github.io/blog/2014/06/10/is-seattle-really-seeing-an-uptick-in-cycling/), June 10, 2014. Sequential investigation, transparent data and analysis, interpretation between plots.
- R2D3, [A Visual Introduction to Machine Learning](https://narrative-flow.github.io/exploratory-study-2/) (study reproduction credits R2D3). Intuition-first visual explanation, progressive complexity and testing on unseen data. Borrow narrative principles, not assets or text.
- [DATA 3301 Lab 8](Lab8_DATA3301.ipynb), Part B: Your Report. Summary first, contextualized metrics, honest findings, captions and limitations; outline is practice, not mandatory.

## 1. Design direction

Build a dark, editorial data-science publication, not a default Quarto assignment page or dashboard. Use a near-black canvas, cool highlights, rounded light-gray panels and compact monospaced labels. Use [`assets/background.webp`](../assets/background.webp) for the homepage and report heroes; keep long prose on solid dark surfaces. All four reports share the visual system.

## 2. Color palette

Use this palette consistently throughout the website. Its use in data visualizations is optional.

| Token | Value | Role |
|---|---|---|
| Canvas | `#08090B` | Outer page and navbar |
| Reading | `#14161A` | Article surface |
| Raised | `#23272D` | Code, tables, secondary panels |
| Panel | `#DADCE0` | Selected research cards and highlighted findings |
| Text | `#E6E8EB` | Main dark-surface text |
| Muted | `#B9C0C7` | Captions and secondary text |
| Accent | `#99ADB9` | Links and technical labels on dark surfaces |
| Border | `#363C44` | Quiet dividers |
| Panel ink | `#14161A` | Text on light panels |
| Panel link | `#344B59` | Underlined links on light panels |

### Categorical series colors

These suggested colors can be used to distinguish groups, models, or other discrete series in charts. These are highly recommended, but not a hard rule. Alternative palettes are permitted. Keep color assignments consistent across related figures. 

| Color | Value |
|---|---|
| Blue | `#86B6DA` |
| Amber | `#E7B878` |
| Teal | `#8BC9B6` |
| Lavender | `#C0AEDF` |

Avoid pure white surfaces and default bright-blue links. Use 4/8/16/24/32/48/64 px spacing, 16–24 px card radii and 8 px code radii.

## 3. Typography

| Element | Font | Size / treatment |
|---|---|---|
| Hero title | Space Grotesk | Responsive 2.4–4.5 rem |
| Section headings | Space Grotesk | 1.6–2 rem |
| Subheadings | Space Grotesk | 1.2–1.4 rem |
| Body | Inter | 17–18 px, weight 400, line height 1.65–1.8 |
| Navigation, labels, code, metadata | IBM Plex Mono | 0.75–0.85 rem for metadata; uppercase short labels only |

Use system sans-serif and monospace fallbacks. Keep prose in sentence case, 60–75 characters per line, with one H1 and logical H2/H3 headings.

## 4. Homepage and navigation

- Slim dark navigation with Control Group, Home, four member links, GitHub and search.
- Textured hero with course/term, project title, short introduction and overarching question.
- Four equal-weight light-gray research cards: member, topic, actual question and report link. Two columns on desktop, one on mobile.
- Shared conclusion when supported, source overview and restrained footer.

## 5. Reports: an evidence-led story

Lab 8 asks for an answer-first summary, meaningful numbers, baseline context, fair interpretation, informative captions and limitations. Its practice outline is not compulsory for the final project. Our reports preserve those requirements but organize the body around the investigation rather than generic Methods/Results headings.

### Recommended narrative arc

A report could progress from a brief answer and motivating question to data exploration, baseline, experiments, findings, limitations and next steps. This is a recommendation, not a required structure. See [Lab 8, Part B](Lab8_DATA3301.ipynb) for detailed reporting guidance.

Each analytical stage follows: question -> motivation -> method -> evidence -> interpretation -> next question. Use question-specific headings, explain technical terms and results in plain language, and never invent findings or a discovery sequence. Keep code accessible without interrupting the story.

### Example

Why might students put pressure on rents? -> How can we estimate off-campus demand? -> What patterns appear across towns and years? -> How well does current rent predict next year's rent? -> Does student demand add useful information? -> What can we conclude?

## 6. Visualization and interaction

Prefer Altair for data visualizations, consistent with the techniques taught in DATA 3301. Other visualization libraries may be used where appropriate.

Use the color palette above, readable axes and units, meaningful captions, alt text and consistent encodings. Explain what each chart tests and what its results mean. Include sample sizes, evaluation periods and uncertainty where relevant. Use shape, line style or labels alongside color. Visualizations may use light or dark backgrounds and do not need to match the website's aesthetic.

Progressively introduce visual complexity where useful. Static or interactive Altair charts are encouraged; custom animation is optional and must preserve a readable static alternative. Allow wide tables to scroll horizontally.

## 7. Implementation and checks

Maintain one dark Quarto theme, shared stylesheet and shared assets; keep individual research in member folders. Use relative paths and avoid unnecessary dependencies. Preserve the current execution policy unless deliberately changed.

Run `quarto render` and `quarto preview`. Check desktop/mobile layouts, navigation, search, figures, tables, links, font fallbacks and GitHub Pages paths. Target WCAG AA contrast, visible keyboard focus and reduced-motion support. Verify numerical claims and disclose any checks not performed.
