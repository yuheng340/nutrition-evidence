# 常见补剂的前置核对

任何新增、复购换版、一起服用、改时间或复盘场景，先核对一次。只呈现与该用户有关的命中点。按严重风险、待核总量、吸收优化、可同用排序。已有明显急症先急救。既往未提供的用药或病史保持未知。

1. 从[常见产品表](products.md)把每瓶拆成活性成分，逐瓶确认实物、每份和实际用量。并入复方、药品、强化食物、饮品及代盐。分别评估当前、准备加入后的情景，医嘱单列。
2. 先做[同成分合并](nutrients.md)，再查下表。两种来源不等于超量，错开时间不能减少总量。上限按所在地、年龄、孕哺、来源与化学形式查证。剂量不明时先说“如果……则……”，避免默认安全或默认有害。
3. 区分同瓶、同一次、同一天、持续数周。分时只能解决部分吸收问题。同一复方内的成分不能靠改变整瓶服用时间彼此分离，不擅自拆片。改变用药前由医生或药师核对具体药名、剂型和当地说明书。
4. 多瓶、涉及用药、或给出时间表前用 [supplements.py](../scripts/supplements.py) 复核已知成分。可直接传原产品数组，也可传 {"products":[...],"context":["华法林","肾功能不全"]}。context 仅写已知药物、病情和其他暴露，优先用下表词语。产品按实物列成分，存在但含量不清用 null。脚本不从“钙片”等商品名推测配方，不解析自由文本。没法运行时人工逐项查表。
5. 输出“哪两项 → 何时才有风险 → 现在怎么做”。给出已知小计、待确认项和是否值得新增。不要把下面的候选提示整表交给用户。工具只初筛，不能证明没有风险。核对没有覆盖的成分、剂量、使用时长和具体药品，尤其围手术期、特殊人群和多药同用。必要时咨询药师或临床医生。

## 初筛表

第二列用 + 表示条件同时存在，/ 表示组内任选一个。每行一项，表格同时供脚本读取。结果还要核实服用时段、适应证和剂量。表中“复核”指优先查证，未必是禁忌。

| 代号 | 条件 | 判断与行动 | 核查来源 |
|---|---|---|---|
| A01 | 钙+D | 通常可同服。D 帮助钙吸收。确认钙片自带的 D、单方 D、复合片、鱼肝油等，分别合计钙与 D。单独加 D 是否有必要另评估 | [钙](https://ods.od.nih.gov/factsheets/Calcium-HealthProfessional/) [D](https://ods.od.nih.gov/factsheets/VitaminD-HealthProfessional/) |
| A02 | 钙+铁 | 吸收。若同次服用，钙可能影响铁吸收，单独的补铁剂与钙剂尽量分开。MedlinePlus 建议摄入钙、牛奶、抗酸药后至少等 2 小时再服铁剂，以该产品说明为准。不能据此否定复合片 | [NIH 铁](https://ods.od.nih.gov/factsheets/Iron-HealthProfessional/) [服法](https://medlineplus.gov/ency/article/007478.htm) |
| A03 | 铁+锌 | 吸收。单次补充元素铁达到 25 mg 或以上与锌剂同时服时，可能减少锌吸收。若分装可调整时点。核实单次量，不按全天总量推断，不套用于普通食物 | [锌](https://ods.od.nih.gov/factsheets/Zinc-HealthProfessional/) |
| A04 | 锌 | 长期剂量。成人每天补锌 50 mg 或更多持续数周可妨碍铜吸收，即使未补铜也要评估。复查总量与疗程，错时不能可靠消除，不自动加铜。此数值不是安全线 | [锌与铜](https://ods.od.nih.gov/factsheets/Zinc-HealthProfessional/) |
| A05 | 铁+C | 通常可同用。维 C 帮助非血红素铁吸收，有水果蔬菜可搭配，不据此常规另加大剂量维 C。铁过载者先咨询 | [维 C](https://ods.od.nih.gov/factsheets/VitaminC-HealthProfessional/) |
| A06 | 叶酸 | 长期高量补充可能纠正 B12 缺乏相关贫血而未纠正神经损害。结合饮食和风险核查 B12，不擅自停用围孕期医嘱叶酸 | [叶酸](https://ods.od.nih.gov/factsheets/Folate-Consumer/) |
| A07 | B6 | 查叠加。复合片、B 族、镁锌配方都可能含 B6。核实总量和疗程。出现手脚麻、灼痛或刺痛需及时就医并带上包装 | [澳洲 TGA](https://www.tga.gov.au/safety/safety-monitoring-and-information/safety-alerts/health-supplements-containing-vitamin-b6-can-cause-peripheral-neuropathy) |
| A08 | 维E+维K | 高量维 E 可能影响维 K 依赖的凝血过程，尤其有抗凝用药或维 K 摄入低时。常规配方不能直接判冲突，不用维 K 自行抵消 | [维 E](https://ods.od.nih.gov/factsheets/VitaminE-HealthProfessional/) |
| A09 | 咖啡因/瓜拉纳 | 查同日和时段。算咖啡、茶、能量饮料、训练前粉及减重产品中的咖啡因。瓜拉纳可能贡献咖啡因，提取物重量不能直接当咖啡因含量，防止与总标示重复计数 | [刺激物](https://ods.od.nih.gov/factsheets/WeightLoss-HealthProfessional/) |
| A10 | 缬草+褪黑素/镇静药/酒精 | 警惕困倦叠加。不自行把缬草和助眠品、酒或镇静药合用，次日困倦不驾车。具体组合的直接研究有限 | [缬草](https://www.nccih.nih.gov/health/valerian) [褪黑素](https://www.nhs.uk/medicines/melatonin/) |
| A11 | 钙+镁 | 仅凭两者同服不判禁忌。分别核查元素量、单次钙量、镁剂胃肠反应、肾功能及用药。不要编造固定钙镁比或强制间隔 | [钙](https://ods.od.nih.gov/factsheets/Calcium-HealthProfessional/) [镁](https://ods.od.nih.gov/factsheets/Magnesium-HealthProfessional/) |
| M01 | 左甲状腺素+钙/铁 | 核实盐型。碳酸钙或硫酸亚铁与口服左甲状腺素通常至少间隔 4 小时。其他制剂查说明，不改甲状腺药剂量 | [药品说明](https://medlineplus.gov/druginfo/meds/a682461.html) |
| M02 | 钙/铁/锌/镁+喹诺酮/四环素/环丙沙星/多西环素 | 部分口服抗生素与矿物质同服会影响吸收，先查具体品种。例，口服环丙沙星通常在相应含矿物质制剂前至少 2 小时或后至少 6 小时服。勿把这个方向和间隔套给全类 | [环丙沙星](https://medlineplus.gov/druginfo/meds/a688016.html) [镁](https://ods.od.nih.gov/factsheets/Magnesium-HealthProfessional/) |
| M03 | 口服双膦酸盐/阿仑膦酸+镁/钙 | 复核口服骨质疏松药的单独服药、饮水、空腹及矿物质间隔要求，按具体品种安排 | [镁](https://ods.od.nih.gov/factsheets/Magnesium-HealthProfessional/) [阿仑膦酸](https://medlineplus.gov/druginfo/meds/a601011.html) |
| M04 | 华法林+维K | 复核。维 K1、K2 及复方 D3+K2 都要问。保持食物和补充剂的 K 摄入稳定，任何增减先问抗凝团队，不能靠分开数小时消除影响。此规则不要泛化给所有抗凝药 | [维 K](https://ods.od.nih.gov/factsheets/VitaminK-HealthProfessional/) |
| M05 | 华法林/抗凝药/抗血小板药+维E/大蒜提取物/银杏 | 复核出血风险，尤其高剂量维 E、浓缩提取物、手术前后。按药物逐对查，不把烹调用蒜当提取物，不自行停抗凝药 | [维 E](https://ods.od.nih.gov/factsheets/VitaminE-HealthProfessional/) [银杏](https://www.nccih.nih.gov/health/ginkgo) [大蒜](https://www.nccih.nih.gov/health/garlic) |
| M06 | 华法林+辅酶Q10/氨糖/软骨素 | 复核。Q10 可能影响华法林效果。氨糖或软骨素合用华法林有出血风险报告，调整前咨询抗凝团队 | [Q10](https://www.nccih.nih.gov/health/coenzyme-q10) [氨糖](https://www.nccih.nih.gov/health/glucosamine-and-chondroitin-for-osteoarthritis-what-you-need-to-know) |
| M07 | 华法林/抗凝药+鱼油/EPA/DHA | 核实 EPA、DHA 剂量及用药，高剂量尤其留意。常规鱼油不一概禁用。华法林使用者增减前询问是否需监测 INR | [Omega-3](https://ods.od.nih.gov/factsheets/Omega3FattyAcids-HealthProfessional/) |
| M08 | 钾/含钾代盐+ACEI/ARB/保钾利尿剂/肾功能不全 | 高钾风险。核查电解质粉、氯化钾和低钠盐。避免自行加钾，先核实肾功能、血钾与用药。分时不能消除风险 | [钾](https://ods.od.nih.gov/factsheets/Potassium-HealthProfessional/) |
| M09 | D+噻嗪类/高钙血症/甲旁亢/肾功能不全 | 复核高钙风险，尤其还补钙时。未确认前不自行加量，治疗性维 D 与普通营养补充区别处理 | [维 D](https://ods.od.nih.gov/factsheets/VitaminD-HealthProfessional/) |
| M10 | 镁+肾功能不全 | 排镁能力可能受限，合并含镁泻药、抗酸剂核查。不能套用健康成人上限来保证安全 | [镁](https://ods.od.nih.gov/factsheets/Magnesium-HealthProfessional/) |
| M11 | 圣约翰草 | 多种严重相互作用。重点问抗抑郁药、口服避孕药、免疫抑制剂等。血清素毒性或药效降低不能靠错开解决，合用前请药师核对 | [NCCIH](https://www.nccih.nih.gov/health/tips/things-to-know-about-st-johns-wort-and-depression) |
| M12 | 南非醉茄+镇静药/左甲状腺素/甲状腺疾病/孕期 | 可能影响甲状腺、叠加镇静等，需复核。孕期避免使用 | [NCCIH](https://www.nccih.nih.gov/health/ashwagandha) |
| M13 | 红曲+他汀 | 红曲可能含与洛伐他汀相同的成分，含量不定。警惕叠加肌肉和肝脏风险，不自行并用 | [NCCIH](https://www.nccih.nih.gov/health/red-yeast-rice) |
| M14 | 褪黑素+镇静药/酒精 | 先核对镇静与次日困倦风险，避免饮酒或自行加镇静产品 | [NHS](https://www.nhs.uk/medicines/melatonin/) |
| M15 | 铬+胰岛素/二甲双胍/降糖药 | 复核补剂中元素铬量、降糖方案和低血糖史。有潜在叠加风险，不能从微量配方推断一定会低血糖。不自行调整处方 | [NIH 铬](https://ods.od.nih.gov/factsheets/chromium/HealthProfessional/) |
| M16 | 铬+左甲状腺素 | 小型研究提示吡啶甲酸铬同服可能降低药物吸收，核对铬形式与时点，请药师确认间隔。不把研究观察的小时数当规定间隔 | [NIH 铬](https://ods.od.nih.gov/factsheets/chromium/HealthProfessional/) |
| S01 | 生物素 | 化验干扰。尤其高剂量护发护甲品，可能干扰部分甲功、肌钙蛋白等检测。提前告知医生与检验科具体剂量、末次时间，由检验方决定是否暂停及多久，急诊检查不要延误 | [生物素](https://ods.od.nih.gov/factsheets/Biotin-HealthProfessional/) |
| S02 | 孕期/备孕+鱼肝油/预成维A/维A | 备孕或孕期先核实视黄醇等形式和总量。孕期避免鱼肝油和含视黄醇的自行补充品，勿与食物中的类胡萝卜素混淆。医嘱另行核实 | [NHS](https://www.nhs.uk/pregnancy/keeping-well/pregnancy-vitamins-and-supplements/) |

## 钙片例题

只听到“每天一片钙，还能吃 VD 吗”，先说通常能搭配，请看钙片每份几片、每份元素钙和 D 各多少、单方 D 实际吃多少。纯钙片不计入 D。已确认钙片每份两片有 D3 400 IU，实际一片，再加单方 1000 IU，已知补剂 D 共 1200 IU（30 μg）。另查复合片、强化食品、医嘱和风险，不能仅凭这个小计判断需要加量。若同时补铁，另答铁和钙如何错开。
