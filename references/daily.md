# 从营养证据到个人周计划

## 需要定量或制定周计划时

对日记里的新补剂、换版产品、药物调整及服用时间安排先查[搭配表](interactions.md)。已核过且未变化的记录只需更新实际摄入，重要冲突及时说，不能把“平时吃”计为“今天吃了”。

平时三餐、营养品与改善目标的整体评估先走[个人评估 SOP](assessment.md)。仅在计算需要时补齐公式参数，避免从头再问。若只是随口记一餐，直接到下方记录规则。

- 先用已有信息。问清目标、年龄、公式适用性别参数、身高体重、孕哺或其他特殊情况、平常活动、运动频次和有效时长、相关用药及医嘱。改善精力时先按维持体重试算，不自行设置热量缺口。不确定项用醒目的假设或范围，不能把举例和过往话题写成确诊或当天事实。
- 用户报补剂类别却没给品牌时，追问品牌或请拍正反面。先查厂商、监管资料、[标签库](https://dsld.od.nih.gov/)，再核对剂型、国家版本、每份几粒、每份有效成分、频率和警示。候选规格绝不当实物；不同版本分开记。信息不全也可以算饮食基线，待核产品不排粒数。
- 查[参考标准](evidence.md)与[营养素核查](nutrients.md)。合并所有来源的普通 D2、D3，核查钙片等复方。语音停顿、纠错、品牌同名先消歧。鱼油按 EPA 加 DHA，不凭食物名称停药或调整补剂。新开瓶要核对版本。对照 [NIH 维 D](https://ods.od.nih.gov/factsheets/VitaminD-Consumer/)与[维 K](https://ods.od.nih.gov/factsheets/VitaminK-HealthProfessional/)，留意华法林等用药。
- 一周计划按实际安排分普通日、轻练日和较长运动日。给每种日型的总能量、蛋白质、碳水、脂肪目标和已核实的补充安排。另列待确认和重复风险。未提供训练日期时给可替换日型，不虚构周历。任何医嘱独立保留。

## 计算与校准

健康、非孕哺、19–78 岁成人的维持体重场景可用随附 scripts/energy.py。需要治疗性饮食、异常体重变化或人群不适用时，优先专业评估。下列方法是公开的北美模型示例，实际应先查适用地区标准。

- 从技能目录运行 python3 scripts/energy.py，标准输入为单个 JSON 对象。示例为虚构数据：`{"sex":"F","age":30,"cm":165,"kg":60,"level":"inactive","extra_minutes":60,"met":5,"replaced_met":1.3}`。性别参数 F 或 M，level 为 inactive、low_active、active、very_active。未额外运动时省略后三项。脚本不联网、不写文件，调用前确认单位与适用范围。
- [Mifflin 等](https://pubmed.ncbi.nlm.nih.gov/2305711/)估静息消耗 REE，不等同实测基础代谢，也不用于直接设摄入目标。[加拿大卫生部 EER 公式](https://www.canada.ca/en/health-canada/services/food-nutrition/healthy-eating/dietary-reference-intakes/tables/equations-estimate-energy-requirement.html)估维持能量，已经包含静息消耗。按习惯活动水平算平均值时别再加运动。若改用不含训练的基准日，才可粗估额外消耗，按 (活动 MET − 被替代时段 MET) × kg × 有效小时计算，标注是情景估算。训练中的长休息分开，避免叠加手表数值。[活动汇编](https://pacompendium.com/sports/)列出中等对练 5、一般中等强度网球 6.8、竞技网球 8 MET。实际结果按数十千卡取整，持续结合体重趋势、饥饿感、恢复与训练表现调整。
- [NIH 运动营养](https://ods.od.nih.gov/factsheets/ExerciseAndAthleticPerformance-HealthProfessional/)列出运动员蛋白质 1.2–2.0 g/kg/天，按负荷选取适用范围，不把竞技需求当所有人的最低线。[运动营养共识](https://pmc.ncbi.nlm.nih.gov/articles/PMC12735723/)轻量技术练习碳水参考 3–5 g/kg/天，规律中等负荷训练可参考 5–7 g/kg/天。按时长和强度调整，无须把最低和最高端同时当目标。膳食纤维和脂肪查[参考表](https://www.canada.ca/en/health-canada/services/food-nutrition/healthy-eating/dietary-reference-intakes/tables/reference-values-macronutrients.html)。每次给一组能落地的参考克数，用蛋白质与碳水各 4 kcal/g、脂肪 9 kcal/g 复核能量。克数指营养素，非食物重量。

## 从三餐到每周回看

- 白天以自然语言记日期、餐次、实际份量、生熟、饮品和服用情况。区分已有库存、常规习惯、计划和确实已吃。更正覆盖原条目，重复描述别多算。包装按实物，普通食物可查[中国疾控食物成分](https://nlc.chinanutri.cn/fq/)。份量未知用区间，优先追问会改变判断的一项。即时报重复服用风险，不等到晚上。
- 睡前按全天活动复核能量、蛋白质、碳水和脂肪，列目标、摄入估计、判断和明天最值得改的一件事。漏餐记录不记零，误差跨过目标则标接近或不确定。避免为补齐单日数字强行进食。长期精力不足或影响生活，建议[就医评估](https://www.nhs.uk/symptoms/tiredness-and-fatigue/)。
- 每周看完整记录的天数、训练和恢复，再用[饮食体系](patterns.md)检查食物来源和替换。地中海模式可看全谷豆类、蔬果、坚果、鱼与脂肪来源；有血压目标再关注 DASH 与钠。MIND 的研究限制、[麸质分流](gluten.md)和[专家主张](media.md)按实际问题使用。只提供一项最可能有用的替换，不按饮食体系叠加限制。
- 默认只使用当前会话所见记录。未约定私人保存位置时，不把个人健康信息写入共享知识、代码或公开案例。无持久记录或定时任务时，不承诺跨会话记住或主动发提醒。
