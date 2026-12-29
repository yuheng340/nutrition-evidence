# 从饮食缺口到补充剂判断

## 先算明白，再谈补充

一般科普先给功能、来源、可能不足的人群和关键风险。个人需求优先看目标、年龄阶段、地区、近期常态饮食、强化食品、已有补剂或药物、特殊情况与相关化验。只询问影响本次判断的项目。把实际摄入估计成范围，缺资料就给条件分支，不将摄入差直接按毫克换成处方。

1. 看清每份几粒、每份标示量、实际每天几粒。日摄入量 = 每份标示量 × 每日实际粒数 ÷ 每份粒数。液体按同样单位换算。每周大剂量单次产品要写出单次和周期，不能只看日均数。
2. 同成分按剂型和来源分列，列出复合维生素、单方、强化食品、药物中的重复来源。1 mg = 1000 μg，mcg 即 μg。IU 换算按具体营养素和形式。钙、铁、镁看元素量，鱼油看 EPA 与 DHA，叶酸区分 DFE 和合成叶酸，维生素 A 区分视黄醇和类胡萝卜素。不要把总量和其子项相加。
3. 按[参考值含义](evidence.md)核对推荐量和上限适用来源。核对过敏、用药、肾功能、妊娠和手术等相关风险。优先给能执行的饮食调整。有明确补充指征时说明依据、监测和复评条件，疾病治疗交由医生。
4. 需要读标签时可列“产品｜每份含量｜实际日量｜合并量｜参照标准｜待核查风险”。图片只显示瓶身正面时先说能确定什么，不猜背标。结论区分无需额外补、可能需要补、先查证、应尽快就医。

## 合并多瓶产品

先看[常见产品表](products.md)和[相互作用表](interactions.md)。从技能目录运行 `python3 scripts/supplements.py`，通过标准输入传入 JSON 数组，涉及用药或其他风险时按搭配表传 products 和 context。每次只算一个场景，单次、同日实际、假设同日、计划新增分别运行并标明。按周服用保留服用日实际量。示例数据虚构。

```json
[
  {"id":"复合片","serving":2,"taken":1,"actives":{"D3":[50,"mcg"],"镁":[100,"mg"]}},
  {"id":"单方","serving":1,"taken":1,"actives":{"D":[3000,"IU"]}},
  {"id":"晚间片","serving":1,"taken":1,"actives":{"镁":null}}
]
```

serving 是标签每份单位数，taken 是该场景实际单位数，二者同单位，活性成分填每份含量。相同产品多次服用先合并实际单位数。未知数填 null，完全看不清的标签用空对象，未服不入账。检查 multiple_sources 的重复项、review 的候选关系、pending 的未定量项和 not_in_table 的未覆盖成分。脚本不判定是否需要或安全。此例 D 合计 100 μg，镁只能确认至少 50 mg，不能断言全部来源都在上限内。

先统一同成分名称和计量口径，例如只写元素“镁”。普通 D2/D3 统一为 D，不含活性维生素 D 类处方药。IU 仅转换普通维生素 D。其余支持 g、mg、mcg、μg、µg、ug。检查 pending 和 unknown_products，未知值不作零。不能将不同形式的叶酸、维生素 A、盐重和元素量直接相加。EPA 和 DHA 分开记录后再合计，避免同时录入总量和子项。用原始数字复核接近上限的结果，显示按实际测量精度取舍。

同一标签出现两行相近名称，先核实是否为总量和子项、每粒与每份、化合物重和元素重。确认是两个独立来源且口径相同才合并。口述“400，不对，是 40”只记更正后的 40。两个值互相矛盾且无法辨别时保留原话，数值传 null，优先澄清。同一 JSON 对象不能重复写同名字段，遇到报错先回到原记录核对，不能自动采用较小的数。

## 三个容易算错的例子

- [鱼油](https://ods.od.nih.gov/factsheets/Omega3FattyAcids-HealthProfessional/)每份 2 粒，整份鱼油 1000 mg、EPA 180 mg、DHA 120 mg。每天 1 粒得到 EPA 90 mg 和 DHA 60 mg，合计 150 mg。仅有鱼油总量不能推出两者的量。
- [维生素 D](https://ods.od.nih.gov/factsheets/VitaminD-HealthProfessional/)每 1 μg = 40 IU。成人复合片每天 25 μg 加单方每天 3000 IU，补剂合计 100 μg 即 4000 IU，已达到美国一般成人所有来源日 UL，食物还未计入。这个数值不是推荐目标或一次服用即中毒的界线，治疗方案另评估。
- [镁](https://ods.od.nih.gov/factsheets/Magnesium-HealthProfessional/)美国一般成人 UL 350 mg/天针对补剂和药品提供的镁。若食物 250 mg、补剂元素镁 200 mg，比较这个上限时用 200 mg。另查含镁抗酸药、泻药和肾功能。包装若只写某种镁盐重量，无法直接当元素镁。

## 按问题提取要点

下表供定位。具体量、相互作用和临床结论应查[NIH ODS 成分专页](https://ods.od.nih.gov/factsheets/list-all/)的对应章节以及适用地区现行标准。

| 主题 | 核心要点与核查方向 |
|---|---|
| 蛋白质、必需氨基酸、亮氨酸 | 先看总能量、全天蛋白、每餐分配、训练与恢复。蛋、奶、鱼、豆类都是来源。乳清是方便补足的一种方式。不能用单一氨基酸代替完整蛋白。肾病另评估 |
| Omega-3 与 Omega-6 | 亚麻籽、核桃等提供 ALA，转化为 EPA、DHA 的能力有限。富脂鱼和部分藻油提供长链脂肪酸。亚油酸是必需脂肪酸，不凭一个比例判定“发炎”。高剂量鱼油要核实适应证、房颤风险与用药，鱼肝油另含 A、D |
| 维生素 D 与钙 | 看骨健康目标、饮食强化、日晒情况及吸收风险，必要时看 25(OH)D 及单位。奶类、强化食品、钙盐点制豆腐可提供钙。补钙要看元素钙、剂型、肾结石史和甲状腺素等用药 |
| [A](https://ods.od.nih.gov/factsheets/Pregnancy-HealthProfessional/)、[E](https://ods.od.nih.gov/factsheets/VitaminE-HealthProfessional/)、[K](https://ods.od.nih.gov/factsheets/VitaminK-HealthProfessional/) | A 参与视觉功能，孕期警惕预成维生素 A 过量。E 可来自坚果种子，高剂量关注出血。K 参与凝血，华法林使用者应保持日常摄入稳定，调整先问医生 |
| B 族与 C | 纯素、吸收障碍或长期用二甲双胍者注意 [B12](https://ods.od.nih.gov/factsheets/VitaminB12-HealthProfessional/)。[叶酸](https://ods.od.nih.gov/factsheets/Folate-HealthProfessional/)与备孕相关，高量可掩盖 B12 缺乏的部分表现。长期高量 [B6](https://ods.od.nih.gov/factsheets/VitaminB6-HealthProfessional/)可能损伤周围神经。蔬果中的 C 有助植物性非血红素铁吸收 |
| [铁](https://ods.od.nih.gov/factsheets/Iron-HealthProfessional/)与锌 | 疲劳不能确诊缺铁。结合失血、血常规、铁蛋白及炎症背景，铁蛋白可因炎症升高。铁可能影响左甲状腺素吸收。长期高锌影响铜吸收 |
| 镁、[钾](https://ods.od.nih.gov/factsheets/Potassium-Consumer/) | 豆类、蔬菜、坚果等可提供。镁剂可致腹泻。肾病或服 ACEI、ARB、保钾利尿剂时尤其警惕补钾和含钾代盐 |
| [碘](https://ods.od.nih.gov/factsheets/Iodine-HealthProfessional/)与[硒](https://ods.od.nih.gov/factsheets/Selenium-Consumer/) | 关注碘盐、海产品及补剂叠加。海藻含碘波动大。碘过量也可能影响甲状腺，不因结节自行补碘或禁碘。过量硒可引起脱发和指甲异常 |
| 纤维、益生元和[益生菌](https://ods.od.nih.gov/factsheets/Probiotics-HealthProfessional/) | 纤维种类和耐受性各异，逐步增加。益生元是可被特定微生物利用并带来健康益处的底物。益生菌看具体菌株、剂量、人群和结局，不能只比总菌数。免疫功能严重受损者先咨询医生 |
| [肌酸与运动补剂](https://ods.od.nih.gov/factsheets/ExerciseAndAthleticPerformance-HealthProfessional/) | 肌酸证据集中于反复短时高强度运动和力量训练，不能直接推成减脂、抗衰或日常人人需要。复合运动产品逐成分看刺激物和重复剂量 |
| [辅酶 Q10](https://www.nccih.nih.gov/health/coenzyme-q10)与[叶黄素](https://www.nei.nih.gov/eye-health-information/clinical-trials/age-related-eye-disease-studies-aredsareds2/aredsareds2-frequently-asked-questions) | Q10 参与能量代谢，常规补充的获益依具体疾病而异，留意华法林相互作用。AREDS2 是特定黄斑变性阶段的复合配方证据，不能据此推断所有看屏幕的人都需单补叶黄素 |

[ODS 使用补充剂须知](https://ods.od.nih.gov/factsheets/WYNTK-Consumer/)可用于说明标签、功效证据、品质与风险。药物相互作用举例不穷尽，按实际药名逐项复核。
