# Holy

The live version changes most of the Holy tree. Oath of Light, Boundless Light and the new Holy Power give the Paladin its single-target healing. The design goal of Holy is the best healer on one tank. The hotfixes of 15 December 2026 give Holy a large increase (estimate, Analysis, Healing, part 12). At a 175% critical heal, the live Paladin is now 19–25% above the Druid on one tank (W14). In raids, it is 8–11% below the Druid.

The same hotfixes decrease the mana cost of Light's Vigil by 20%. This is a part of Light's Vigil (C-H7), thus the live version adopts C-H7 in part. Holy now has one proposal: a stronger dispel on Purifying Power (C-H10). The spell changes (C2, C4, C5) also apply to Holy.

- A stronger dispel: Cleanse and Purify remove one more effect, in place of a small mana cost decrease (Purifying Power, C-H10).

## Hotfixes of 15 December 2026

Blizzard published the changes on 12 December 2026 (Sources). They go live with the weekly maintenance of 15 December. wowsims does not have them yet, thus all values in this tab are model estimates.

| Change | Before | After |
| --- | --- | --- |
| Holy Shock base healing | 384 (rank 4) | +100%. The model uses 768. If the base is 640, the raid values are about 4 points lower |
| Oath of Light | Holy Light +600, Flash of Light +175, Holy Shock +345, mana cost | Holy Light +600, Flash of Light +350, Holy Shock +600, no mana cost |
| Infusion of Light | Charges | No charges. Holy Light is 1 sec faster for the full 15 sec |
| Illumination | 50% of the base mana cost | 70% |
| Light's Vigil | 730 / 1,000 / 1,340 mana | 20% less: 584 / 800 / 1,072 mana |

**Healing model, against the Druid, 715 healing power, 175%, 3 / 5 / 10 min**

| Case | Raid | One tank |
| --- | --- | --- |
| Hotfixes of 4 December | −43% / −40% / −42% | −5% / −3% / −10% |
| **Hotfixes of 15 December** | **−11% / −8% / −11%** | **+19% / +25% / +25%** |
| Hotfixes of 15 December, 900 healing power | −12% / −9% / −12% | +18% / +25% / +24% |
| Hotfixes of 15 December, 225% | +1% / +5% / +2% | +32% / +39% / +38% |

- **One tank.** Oath of Light on Flash of Light gives most of the gain: Flash of Light heals 57% more on the Oath target at 715 healing power. The lead is above the 20% limit of W14 in fights of 5 and 10 min.
- **Lower ranks.** The model uses all ranks of Flash of Light, Holy Light and Holy Shock. Forever decreases the healing power part of a low rank (Analysis, Healing, part 12). Oath of Light adds its full bonus to all ranks (assumption, Open items). In fights of 10 min, the Paladin casts Flash of Light rank 5 and Holy Light rank 1 on the tank to use less mana. This adds 9 points on one tank.
- **Raids.** The raid case is limited by mana. Illumination 70% and the cheaper Light's Vigil give most of the gain. The Paladin is near the Shaman level (0–4% below) and below the Druid and the Priest.
- **After a large hit.** The Paladin heals 34% more than the Druid in 3 sec and 51% more in 6 sec (was 2% more in 3 sec).
- **Other healers.** The Shaman and the Priest also receive more healing on 15 December. The Druid does not change. The model Priest has no Penance, no Power Word: Shield and no Power Infusion, thus its values are too low.

## Holy layout

| Row (points necessary) | Talents | Points in the row |
| --- | --- | --- |
| 1 (0) | Spiritual Focus, Divine Strength | 10 |
| 2 (5) | Healing Light, Reverence, Improved Seals, Purifying Power (C-H10) | 12 |
| 3 (10) | Divine Favor, Illumination, Holy Conduit | 8 |
| 4 (15) | Divine Precision, Infusion of Light, Oath of Light | 5 |
| 5 (20) | Consecrated Ground, Holy Shock, Boundless Light | 5 |
| 6 (25) | Holy Power | 5 |
| 7 (30) | Light's Vigil | 1 |

- Holy has 46 points, as in the live version.
- All talents except Purifying Power (C-H10) keep their places and values of the live trees.

## C-H10. Purifying Power: one more effect (live: a mana cost decrease)

- **Live text.** "Reduces the mana cost of your Cleanse and Purify spells by 10/20% and reduces the cooldown of your Exorcism and Holy Wrath spells by 17/33%." 2 ranks, row 2.
- **Proposed text.** "Your Cleanse and Purify spells have a 50/100% chance to remove 1 additional effect, and the cooldown of your Exorcism and Holy Wrath spells is reduced by 17/33%."
- **Problem.** Cleanse and Purify cost 8% of the base mana (121 mana at level 60). The live talent saves 24 mana for each cast. This is a small value for 2 points, and it does not make the Paladin a better dispeller.
- **Model.** No model talent in another class yet. The talent keeps its live place, its 2 ranks and its Exorcism and Holy Wrath part.
- **Why this talent.** Purifying Power is the dispel talent of Holy. With 2/2, one cast removes 2 effects. The mana for each removed effect is then 61 (live talent: 97), and the time for each effect is half. The Paladin does not need the mana cost decrease after this change.
- **Not modeled.** The healing model has no dispel. The talent gives no healing value.
- **PvP.** One Cleanse removes 2 effects from an ally. Monitor it against classes with many Magic effects.
