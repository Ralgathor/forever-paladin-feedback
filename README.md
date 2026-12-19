# Forever Paladin feedback

This project gives player feedback for the Paladin in **World of Warcraft: Forever**. It is not an official project. It is not related to Blizzard Entertainment.

**The two main asks**

1. **Redoubt on each Holy Shield cast (C-P1).** Crushing blows go from 10.1% to 1.1% of the boss attacks (wowsims, Warrior 1.0%). With the same consumable rules, the Paladin then takes 15% less damage than the Warrior (live: 5% less).
2. **Oath of Light in raids (C-H12).** Your critical heals on other targets also heal your Oath target for 100% of your Intellect. In raids, Holy goes from 8–11% below the Druid to between 2% below and 2% above (model). The one-tank lead does not change.

**Hotfixes of 4 December 2026.** Righteous Fury now increases all threat by 80%, the value of the alternative C25a. Thus, the live version adopts it. In wowsims master acf2abe6d0 (game build 71309), the live tank has 89% of the Warrior threat (before: 73%) and 86% of the Druid threat (before: 55%). Oath of Light heals about 50% more, and Holy Shock has 20% more base healing. See [Beta test results](proposals/beta-test-results.md).

**Hotfixes of 15 December 2026.** They went live on 15 December 2026 with hotfix push 115073 (client build 1.60.1.71427), and the game files have all the values of the post. Holy Shock, Oath of Light, Infusion of Light and Illumination heal more or cost less. Light's Vigil costs 20% less mana, a part of Light's Vigil (C-H7). Thus, the live version adopts C-H7 in part. At a 175% critical heal, the live Paladin is 19–25% above the Druid on one tank (before: 3–10% below; this uses the lower ranks with the full Oath of Light bonus) and 8–11% below it in raids (before: 40–43% below). The Warrior receives a new Enrage. Hotfix push 115123 (16 December) gives it +5–25% after a critical hit, and the Warrior gains 0.4% threat on one boss. In wowsims master 23a4e1e23 (18 December, game files of build 71542, pre-raid tank sets of 14 December), the live tank has 90% of the Warrior threat and 80% of the Druid threat (W28). See [Beta test results](proposals/beta-test-results.md).

## Contents

- **Proposals:** 12 changes and 1 move for the live trees. 3 changes are baseline spell changes (C2, C4, C5). Shoulder the Burden (C-P5) is a new baseline spell. 8 changes are talent changes (C-H10, C-H12, C-P1, C-P7, C-P11, C-P13, C-P14, C-R3). Devoted Sacrifice (C-P11) and Reach of Law (C-P7) are new talents. One move: Stoicism to row 4, column 4 (M-P2).
- **Adopted proposals:** the live version adopts 8 earlier proposals. The live version of 4 November 2026 adopts C3, the C-H1 move, the C-P5 removal, C-R1, M-H5 and M-R1. The hotfixes of 4 December 2026 adopt Righteous Fury +80% (C25a). The hotfixes of 15 December 2026 adopt a part of Light's Vigil (C-H7): 20% less mana. It also makes 25 other proposals unnecessary ([Withdrawn ideas](proposals/withdrawn-ideas.md)).
- **Talent calculator:** you can try the proposals and compare them with the live trees.
- **Analysis:** crushing blows, threat (with burst threat at the pull), PvP burst, mana, healing, damage, builds and tree balance, each with its model and limits.
- **Builds:** the main builds for each spec and role (raid, dungeon, PvP), with calculator version 6 codes (Analysis, Builds).
- **Best builds, gear and stat weights:** the best build and stat weights of each spec in wowsims Forever, and a talent order to level up ([builds](builds/README.md)). This folder uses the live trees and the proposed trees of calculator version 6.
- **Stat weights for Sixty Upgrades:** EP lists for the live talents of each spec, with import links and JSON files ([statweights](statweights/README.md)). wowsims Forever of 5 December 2026, game build 1.60.1.71309 with the class hotfixes of 4 December.

## IDs

C2 to C5 change baseline spells. C-H, C-P and C-R change, add or remove a talent of the Holy, Protection or Retribution tree. M-H, M-P and M-R move a talent. C2a and C-P11a are alternatives. The live version adopts the alternative C25a. The text gives the name first and the ID in parentheses, for example Sanctified Judgement (C-R3). The full rules are in [How to read this document](proposals/README.md#how-to-read-this-document).

## Changes

The [Summary](proposals/README.md#summary) gives the live and proposed text of each change, and the eight proposals that the live version adopts. Each proposal tab gives the reason, the model talent from another class and the model results.

## Read and try

- **[Proposals](proposals/README.md).** The full document, in one file for each part. For each proposal, it gives the live text, the proposed text, the reason and the model talent from another class. It also gives the analysis, the test results and the open questions.
- **[Talent calculator](calculator/index.html).** Live version: https://ralgathor.github.io/forever-paladin-feedback/calculator/
  - The calculator opens with the proposed trees of version 6 (31 October 2026). These trees change the live trees. Push **Live** to see the live trees.
  - A purple tag (C-P1, C-P11…) shows a changed or new talent.
  - **Build codes.** A code that starts with `v6p` opens a proposed build. A code that starts with `b2` opens a build in the live trees. A code with only digits is a build in the beta trees of 18 October 2026. It opens on the page of that beta: https://ralgathor.github.io/forever-paladin-feedback/calculator/beta1/
  - **Versions.** Use the Version list to open an earlier version of the proposed trees. Versions 1 to 5 use the beta trees of 18 October 2026. Each earlier version has a frozen page. A code of an earlier version opens on its page.

| Version | Date | Code starts with | Page |
| --- | --- | --- | --- |
| 6 (current) | 31 October 2026 | `v6p` | https://ralgathor.github.io/forever-paladin-feedback/calculator/ |
| 5 | 26 and 29 October 2026 | `v5p` | https://ralgathor.github.io/forever-paladin-feedback/calculator/v5/ |
| 4 | 24 October 2026 | `v4p` | https://ralgathor.github.io/forever-paladin-feedback/calculator/v4/ |
| 3 | 24 October 2026 | `v3p` | https://ralgathor.github.io/forever-paladin-feedback/calculator/v3/ |
| 2 | 23 October 2026 | `v2p` | https://ralgathor.github.io/forever-paladin-feedback/calculator/v2/ |
| 1 | Before 23 October 2026 | `p` | https://ralgathor.github.io/forever-paladin-feedback/calculator/v1/ |

The talent icons come from the Wowhead icon server (wow.zamimg.com). If the icons do not load, the calculator shows drawn icons. This project does not keep game files.

## Method

- **Data.** Forever client build 1.60.1.70755, hotfix push 113578 (live version of 4 November 2026, launch). The talent data comes from the game files in wowsims Forever. The hotfixes of 4 and 7 December 2026 come from the Blizzard post of 4 December. Since 5 December, wowsims master `acf2abe6d0` has the game data of build 71309 with these hotfixes, and the wowsims runs use it. The wowsims update of 8 December (master `9d41fb062c`) changes the tank values by less than 0.3%. The round of 14 December (master `cda92b2e9`) uses new pre-raid sets with no crafted class set pieces ([models/wowsims-b2](models/wowsims-b2/README.md)). Player tests give the talent behavior.
- **Live and beta.** The live trees are the trees of hotfix push 113554, first on the beta of 30 October 2026. The names beta of 30 October, the code prefix b2 and the folder models/beta-30-oct refer to these trees.
- **Development notes of 2 November 2026.** The notes give Defensive Stance +80% threat and Bear Form +115%. They also change the Druid heals and increase the damage of most classes, Retribution included. The Threat, Healing and Damage values use them. Build 70755 has the two Retribution changes: Two-Handed Weapon Specialization +2/4/6% Holy damage and Vengeance 5 stacks. wowsims uses the Warrior and Druid threat values of the notes and of the hotfixes of 4 December. Raid logs must still confirm them on the live realms ([Open items](proposals/open-items.md), W28).
- **Critical heals.** A critical heal with Holy Power 5/5 heals for 175%. Combat logs confirm this value (wowsims EV-0290, 10 December 2026). The Holy values use 175% since 3 November ([Open items](proposals/open-items.md)).
- **Earlier data.** The Analysis tabs use the live trees. The values of the beta of 18 October 2026 (client build 1.60.1.70450) are in Beta test results and in the history of the repository.
- **Model talents.** Each proposal uses a talent from another class in the same game version as a model (Warrior, Druid, Priest, Shaman, Hunter, Mage).
- **Rules.** The combat and mana values use Classic 1.12 rules when no test gives a different rule.
- **Estimates.** The burst values are estimates. The Reckoning, threat, mana, healing and damage values come from simple models, not combat logs. Each estimate gives its assumptions and limits.
- **Other classes.** The healing comparison uses the DoubleZug sheets for the four Forever healers, with the spell values of the Forever spellbook ([model](models/healing/)). The damage comparison uses wowsims Forever runs of all pure damage specs with the same pre-raid item pool ([matched gear](models/wowsims-b2/matched_gear/), [wowsims links to each set](https://ralgathor.github.io/forever-paladin-feedback/sets/)). The damage model gives the increase with gear.

## Models

| Folder | What it holds | Trees |
| --- | --- | --- |
| [models/healing](models/healing/) | Healing model (linear program) and recovery after a large hit (Monte Carlo). The engine of the beta-30-oct scripts | Engine |
| [models/threat](models/threat/) | Threat model, one enemy and groups of enemies. The engine of the beta-30-oct scripts | Engine |
| [models/damage](models/damage/) | Retribution damage model. The engine of the beta-30-oct scripts | Engine |
| [models/mana](models/mana/) | Protection mana model, one boss. The engine of the beta-30-oct scripts | Engine |
| [models/wowsims](models/wowsims/) | wowsims Forever check of the proposals (calculator version 5) | Beta of 18 October |
| [models/beta-30-oct](models/beta-30-oct/) | The models of the Analysis tabs on the live trees. Run each script with no argument | Live |
| [models/wowsims-b2](models/wowsims-b2/) | wowsims Forever check of the kept proposals, burst threat, Righteous Fury, all damage specs, the builds and the level-up order | Live |

The Python models need numpy and scipy: `pip install -r requirements.txt`. The engine folders hold the model code of the beta of 18 October 2026. The beta-30-oct scripts import them and give the values of the Analysis tabs.

## Feedback

Open an issue to send corrections, test results or other proposals.
