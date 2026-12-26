# RMFI 6e · 风险管理与金融机构 · 双语题解 / Worked solutions

对照 John C. Hull 第六版。页码均为纸本页码。PDF 页序为印刷页加 28。独立题解，非出版方答案手册。 / Independent study companion. Add 28 to print page numbers in the supplied PDF.

[用法与数据说明 / Guide and data credits](README.md)

## 01　风险与回报的权衡 / Introduction: Risk–Return Trade-offs

### 1.1　离散收益率的期望与标准差 / Moments of a discrete return

题 / Q p. 20　书末 / Key p. 701

**期望收益率 12.50%，标准差约 17.07%。**

用小数计算。μ = 0.1×0.40 + 0.2×0.30 + 0.35×0.15 − 0.25×0.05 − 0.1×0.15 = 0.125。

各收益率先平方再加权，E(R²) = 0.016 + 0.018 + 0.007875 + 0.000625 + 0.00225 = 0.04475。方差 = 0.04475 − 0.125² = 0.029125，开方得 0.17066。

> 这是完整的概率分布，不需做样本自由度修正。期望值甚至可以不在任何一个可能结果中。

**English**

Weight each return by its probability to obtain E(R) = 0.125. Squaring before weighting gives E(R²) = 0.04475. Thus variance is 0.04475 − 0.125² = 0.029125 and its square root is 17.07%. The mean is 12.50%. These are population moments, so no sample correction applies.

### 1.2　两项同分布资产各投一半 / An equal split between two assets

题 / Q p. 21　书末 / Key p. 701

**期望收益率仍为 12.50%，标准差降至约 12.94%。**

沿用 1.1 的方差 0.029125。两项均值相同，按一半权重相加不改变均值。协方差为 0.15×0.029125。组合方差 = (0.5² + 0.5² + 2×0.5×0.5×0.15)×0.029125 = 0.016746875，开方得 12.94%。

> 同分布不代表同涨同跌。若相关系数升至 1，组合波动会回到 17.07%，分散收益消失。

**English**

Both means are 12.50%, so the portfolio mean stays at 12.50%. Its variance is [0.5² + 0.5² + 2(0.5²)(0.15)] × 0.029125 = 0.016746875. Taking the square root gives 12.94%. Identical distributions leave scope for diversification unless returns move perfectly together.

### 1.3　三种相关性下的组合风险与收益 / Changing portfolio correlation

题 / Q p. 21　书末 / Key p. 701

**按表 1.2 的权重，收益相同，但相关性愈低，混合持仓的波动愈小。ρ = −1 时可构造零波动组合。**

令第一项权重 w 依次为 0%、20%、40%、60%、80%、100%，第二项为 1−w。组合期望 = 15% − 5%×w，依次为 15%、14%、13%、12%、11%、10%。设 a = 16w，b = 24(1−w)，标准差百分数为 √(a² + b² + 2ρab)。

(a) ρ = 0.3，标准差依次为 24.00%、20.39%、17.42%、15.48%、14.96%、16.00%。

(b) ρ = 1，取 a + b，得到 24.00%、22.40%、20.80%、19.20%、17.60%、16.00%。

(c) ρ = −1，取 a − b 的绝对值，得到 24%、16%、8%、0%、8%、16%。

> 抵消条件是 16w = 24(1−w)，解得 w = 60%，此时组合收益 12%。负相关本身不足以消除风险，还须完全负相关且风险敞口匹配。

**English**

For asset 1 weights 0, 0.2, 0.4, 0.6, 0.8, 1, the means in percent are 15, 14, 13, 12, 11, 10. Set a = 16w and b = 24(1−w). Volatility is √(a²+b²+2ρab) in percent.

(a) At ρ = 0.3 the values are 24, 20.39, 17.42, 15.48, 14.96, 16. (b) At +1, a+b gives 24, 22.4, 20.8, 19.2, 17.6, 16. (c) At −1, the absolute difference gives 24, 16, 8, 0, 8, 16. A 60% weight matches the two exposures exactly.

![1.3](figures/1.3.svg)

### 1.4　系统性风险、特有风险与企业破产 / Systematic and firm-specific risk

题 / Q p. 21　书末 / Key p. 701

**充分分散的股票投资者主要关注系统性风险。单个企业可因任一类风险破产。**

系统性风险来自经济衰退等共同因素，大量持股仍无法消除。非系统性风险来自某家公司独有的事件，如工厂事故，持有许多弱相关股票可降低其对整个组合的影响。

企业若因衰退或事故而无法履约，股东在别处的收益不会自动变成这家企业的现金。

> 这里的系统性风险指 systematic risk，即不可分散的市场共同风险。金融体系发生连锁失灵的 systemic risk 是另一个概念。

**English**

A recession affects many securities, so a diversified investor still bears systematic risk. A particular factory accident can largely be diversified away by holding unrelated stocks. Either shock can bankrupt the individual company because outside holdings of its shareholders do not finance its obligations.

### 1.5　为什么不同投资者持有同一风险资产组合 / Why investors select one risky fund

题 / Q p. 21　书末 / Key p. 701

**在题设理想市场中，所有人选择同一个最高夏普比率的切点组合，通过无风险借贷调节风险。**

投资者只比较均值和标准差，同样收益下偏好更低波动。大家对均值、标准差和相关性估计一致，因此面对同一条风险资产有效前沿。

若可按相同无风险利率借入、贷出，从无风险点向任一组合连线，斜率为 (μ−rᶠ)/σ。最大斜率的切线在任一给定风险下都提供最高收益。保守者只投入部分资金，激进者借入后加仓。

> 同一的是风险资产的相对配比。若借款利率更高、有杠杆限制或各人预测不同，最优风险组合可能分化。

**English**

Mean–variance investors who share estimates of returns, volatilities and correlations face the same frontier. With frictionless borrowing and lending at one risk-free rate, the steepest line from that rate is tangent at the maximum-Sharpe portfolio. Investors vary leverage or cash holdings while keeping the same risky mix. Different forecasts or borrowing constraints can change that conclusion.

### 1.6　用 CAPM 把市场风险换成必要收益率 / CAPM required returns

题 / Q p. 21　书末 / Key p. 702

**(a) 7.2%，(b) 9.0%，(c) 14.4%。**

市场风险溢价 = 12% − 6% = 6%。用 E(R) = rᶠ + β[E(Rₘ)−rᶠ]，分别得到 6% + 0.2×6% = 7.2%，6% + 0.5×6% = 9%，6% + 1.4×6% = 14.4%。

> β 只放大或缩小市场超额收益。以 β = 1 代回应等于市场的 12%，以 β = 0 代回应为 6%。

**English**

The market premium is 12% − 6% = 6%. Apply 6% + β × 6% to obtain (a) 7.2%, (b) 9.0%, and (c) 14.4%. Beta scales only the premium. A beta of one would recover the 12% market return.

### 1.7　多因子套利定价与 CAPM 的联系 / Factor pricing in APT and CAPM

题 / Q p. 21　书末 / Key p. 702

**CAPM 以市场为唯一的系统性定价因子，APT 允许多项不可分散因子分别定价。**

CAPM 写成 E(Rᵢ)−rᶠ = βᵢλₘ。APT 写成 E(Rᵢ)−rᶠ = βᵢ₁λ₁ + … + βᵢₖλₖ，各 β 是因子暴露，各 λ 是单位暴露的风险补偿。若只留市场因子并采用市场风险溢价，形式就与 CAPM 相同。

> 两者推理起点有别。APT 依赖因子结构、充分分散与无套利，CAPM 从投资者组合选择和市场均衡出发。

**English**

CAPM prices market exposure alone. APT sums exposures times risk premiums across common factors, E(Rᵢ)−rᶠ = Σβᵢⱼλⱼ. Retaining just the market factor and its premium reproduces the CAPM form. APT uses diversification and no arbitrage, whereas CAPM relies on equilibrium portfolio choices.

### 1.8　为什么企业不能无限增债 / Choosing a debt level

题 / Q p. 21　书末 / Key p. 702

**适度负债可能创造税盾，过多负债会令预期财务困境成本超过新增税收好处。**

若利息可税前扣除、股息不可扣除，利息 I 带来约 τI 的当期节税，τ 为适用税率且企业有足够应税利润。债务越高，利息和到期本金等刚性支付越大，现金流恶化时更易违约。

简化的企业价值可写成无杠杆价值加税盾现值，减预期财务困境成本现值。比较增量利益与增量成本才可决定是否继续借款。

> 困境成本包括直接费用、失去客户和员工等间接损失。还本本身是履约，不应一律计入破产成本。

**English**

Where interest is deductible and dividends are not, interest I can save tax τI if taxable earnings suffice. More fixed payments raise expected distress costs, including legal bills and lost business. Increase leverage only while the additional present value of tax shields outweighs the added expected distress costs.

### 1.9　按风险逐项管理与组合管理 / Managing exposures individually or jointly

题 / Q p. 21　书末 / Key p. 702

**风险分解着重了解单项风险的成因和控制手段。风险汇总还需掌握各项风险间的依赖。**

分解时先定位风险来源，例如逐币种计算外汇敞口，再分别对冲。汇总时问全部头寸在同一情景下合计损失多少。在线性方差框架下，除单项方差外，还要加上每对损益协方差的两倍。

> 两个做法可以接续使用。先设单项和集中度限额，再看全行组合。在尾部情景下仅有平时的线性相关系数往往不够。

**English**

Decomposition identifies each source and its controls, such as hedging each currency. Aggregation asks what the combined loss can be, so it also needs dependence estimates. Portfolio variance includes twice every pairwise covariance. Stress tests must look beyond normal correlations.

### 1.10　巨额操作风险该怎样控制 / Large operational losses

题 / Q p. 21　书末 / Key p. 702

**优先逐类分解和控制，再做汇总压力测试与资本评估。**

舞弊、灾害、诉讼的损失机制不同。舞弊可用分权、对账和授权监测，灾害可用备份设施和保险，诉讼可用合同审查和合规控制。单一事件已可能击穿资本，且一场灾害可同时影响多家分支。

> 把损失加总有助于估计缓冲需求，却不能靠小概率事件“彼此抵消”。还需核实保险限额、免赔额和例外条款。

**English**

Prioritize decomposition. Separate duties to deter fraud, arrange continuity and insurance for disasters, and review contracts to limit litigation risk. One event can overwhelm capital or affect several branches. Aggregation helps size buffers but cannot substitute for incident prevention.

### 1.11　给定初始资本求年末权益为正的概率 / Probability of positive equity

题 / Q p. 21　书末 / Key p. 702

**年末权益为正的概率约 99.89%，耗尽权益的概率约 0.11%。**

以初始资产为 1，利润率 X 的均值 0.006、标准差 0.015。期末权益为 0.04 + X，故需要 X 大于 −0.04。阈值标准化为 (−0.04−0.006)/0.015 = −3.0667。由正态分布对称性，概率为 Φ(3.0667) ≈ 0.99892。

> 亏损和资不抵债的门槛不同。即使年末权益为正，年中也可能因流动性危机而无法付款。

**English**

Normalize assets to one. End equity is 0.04 + profit, so the critical profit is −0.04. Its z-score is (−0.04−0.006)/0.015 = −3.0667. Survival probability is Φ(3.0667) ≈ 99.89%. An annual loss need not exhaust capital, and this test does not address intrayear liquidity.

### 1.12　银行为何比一般工商企业受更多风险约束 / Why banks face prudential rules

题 / Q p. 21　书末 / Key p. 702

**银行吸收公众存款，还承担支付与信用中介职能。银行倒闭的外部成本可能远超过股东损失。**

储户人数多、难以逐项检查贷款质量。银行借短贷长，信心丧失会引发快速提款与资产抛售。存款保险可缓解挤兑，却可能削弱储户监督高风险银行的动机。银行间债权和支付网络还会传播冲击。

> 资本要求增加吸收损失的空间，流动性要求关注到期支付。制造商通常没有可被大量公众随时提取的存款负债。

**English**

Banks take public deposits and provide payments and credit. Small savers cannot readily assess loan books. Maturity mismatch makes runs possible, insurance weakens monitoring, and distress can spread through interbank claims. Ordinary manufacturers rarely have comparable runnable public liabilities. Capital and liquidity rules address these external costs.

### 1.13　识别案例 1.1 的直接与间接破产成本 / Costs caused by bankruptcy

题 / Q p. 21　书末 / Key p. 702

**直接成本为重组专业费用。间接成本包括销售流失、客户关系损毁及资深管理人员离职。**

律师、会计师等每月合计收费约 1,000 万美元，若两年内按此水平持续，约为 24×1,000 万 = 2.4 亿美元。客户担心履约中断而回避交易，长期累积的关系和管理经验也难恢复。

> 收购花 10 亿、转卖只得 1 亿的价差属于此前投资损失。股东归零涉及损失在证券持有人间的分摊，都不能与破产过程新增的成本直接相加。

**English**

Professional advisers charge about $10 million a month, roughly $240 million over two years if sustained. Lost sales, damaged customer relationships and departing executives add indirect costs. The failed acquisition preceded bankruptcy. Adding the value lost by shareholders would confuse the allocation of losses with incremental reorganization costs.

### 1.14　从 β 和 α 还原基金业绩 / Recovering a return from alpha

题 / Q p. 21　书末 / Key p. 702

**基金实际收益为 12%。**

本期市场超额收益 10% − 5% = 5%。基金承担 0.6 单位市场敞口，基准收益 5% + 0.6×5% = 8%。α 为实际相对基准多赚的 4 个百分点，所以实际为 8% + 4% = 12%。

> α 是相对风险调整后基准的差额，不能直接加到市场收益率上。这里按题设把 α 理解为该期实现的差额。

**English**

The beta-matched benchmark earned 5% + 0.6(10%−5%) = 8%. Add the four percentage points of realized alpha to reach 12%. Applying alpha to the full market return would ignore the lower beta.

### 1.15　绘制相关系数 0.3 的双资产机会集 / Plotting the opportunity set

题 / Q p. 21　独立解答 / Further

**曲线最左端约为（标准差 12.91%，期望收益 9.05%），对应第一项占 73.83%，第二项 26.17%。**

令第一项权重为 w。纵轴收益百分数 y = 12−4w，横轴标准差百分数 x = √[196w² + 400(1−w)² + 168w(1−w)] = √(428w²−632w+400)。

w 从 0 到 1，每次增加 0.1，依次连点 (x,y) 为 (20,12)、(18.47,11.6)、(17.05,11.2)、(15.78,10.8)、(14.69,10.4)、(13.82,10)、(13.22,9.6)、(12.94,9.2)、(12.97,8.8)、(13.34,8.4)、(14,8)。

最小化 x²，令 856w−632 = 0，得 w = 632/856。

> 按权重顺序平滑连线，不能按横轴排序。最小方差点下方的分支存在同风险、更高收益的可选组合。

**English**

For weight w in asset 1, plot x = √(428w²−632w+400) against y = 12−4w, both in percent. As w runs from 0 to 1 in steps of 0.1, x is 20, 18.47, 17.05, 15.78, 14.69, 13.82, 13.22, 12.94, 12.97, 13.34, 14 and y decreases by 0.4 each step. Setting 856w−632 = 0 gives the leftmost point (12.91, 9.05) at w = 73.83%. The lower branch is dominated.

![1.15](figures/1.15.svg)

### 1.16　资本市场线上的两种目标收益 / Risk on the capital market line

题 / Q p. 22　独立解答 / Further

**目标收益 10% 时组合波动率为 9%，目标 20% 时为 39%。**

设市场组合权重为 w，无风险资产权重 1−w。E(R) = 7% + w×(12%−7%)，标准差为 w×15%（本题 w 为正）。

第一人 w = 3/5 = 0.6，故波动 0.6×15% = 9%。第二人 w = 13/5 = 2.6，故波动 2.6×15% = 39%。

> 第二人须按无风险利率借入相当于自有资金 160% 的款项，将 260% 投向市场。若有借贷限制，第二个目标未必在可行集合内。

**English**

The market weight is (target−7%)/(12%−7%). At 10% the weight is 0.6 and volatility is 0.6×15% = 9%. At 20% it is 2.6 and volatility is 39%. The latter requires borrowing 160% of own funds at the risk-free rate.

### 1.17　反求两档偿付概率所需的权益 / Capital for target survival odds

题 / Q p. 22　独立解答 / Further

**(a) 99% 需要约 3.853% 的资产作为权益，(b) 99.9% 需要约 5.3805%。**

设初始权益比为 k，年末权益为正要求利润率 X 大于 −k。正态假设下 P(X 大于 −k) = Φ[(k+0.008)/0.02]。反解 k = 0.02Φ⁻¹(p) − 0.008。

(a) Φ⁻¹(0.99) ≈ 2.32635，得 0.038527。(b) Φ⁻¹(0.999) ≈ 3.09023，得 0.053805。

> 预期利润可以吸收一部分冲击，故要减去均值。若执行时以 0.01 个百分点为步长并要求至少达到目标，应向上取到 3.86% 和 5.39%。

**English**

With initial equity ratio k, positive end equity has probability Φ[(k+0.008)/0.02]. Solve k = 0.02Φ⁻¹(p) − 0.008. The 99% and 99.9% quantiles of 2.32635 and 3.09023 imply (a) 3.853% and (b) 5.3805% of assets, approximately. Round up to 3.86% and 5.39% if using whole basis points to meet a minimum.

### 1.18　熊市中少跌是否就是好业绩 / Evaluating a bear-market manager

题 / Q p. 22　独立解答 / Further

**按给定 β 和市场代理，风险调整后的基准约为 −2%，该经理约落后 8 个百分点。**

市场超额收益约为 −30%−5% = −35%。β 只有 0.2，同风险被动组合约为 20% 市场加 80% 无风险资产，收益 0.2×(−30%) + 0.8×5% = −2%。实现收益 −10%，所以 α ≈ −10%−(−2%) = −8%。

> 只比大盘少跌 20 个百分点，忽略了低风险敞口。单年结果也不足以断定长期能力，仍须检查 β 是否稳定、市场代理及其他风险因子是否合适。

**English**

A beta-matched portfolio earns 5% + 0.2(−30%−5%) = −2%. A realized −10% therefore gives about −8 percentage points of alpha. Beating the market by 20 points mainly reflects low exposure. One year alone cannot establish skill, particularly if beta or the benchmark is unreliable.

## 02　银行 / Banks

### 2.1　美国银行业集中度的变化 / U.S. banking concentration

题 / Q p. 43　书末 / Key p. 702　· 口径核对 / Check

**按表 2.1，1984 年至 2022 年机构数下降约 73.2%，资产显著向大机构集中。**

表中银行与储蓄机构合计由 17,885 家减为 4,796 家。资产至少 100 亿美元的两档，份额由 27.80% 升至 29.55% + 56.43% = 85.98%。2022 年最大的 13 家就占 56.43%。

> 书末答案的起点 14,483 与表 2.1 合计及正文降幅不一致。这里采用同表同口径，且用资产份额直接支持集中度判断。

**English**

Table 2.1 shows 17,885 institutions falling to 4,796, a 73.2% decline. The two size bands at or above $10 billion held 27.80% of assets in 1984 and 29.55% + 56.43% = 85.98% in 2022. The answer key uses 14,483 initially. The table's broader bank and thrift total agrees with the chapter's percentage decline.

### 2.2　美国为何出现大量小型社区银行 / Origins of community banking

题 / Q p. 43　书末 / Key p. 702

**早期州内扩张限制与跨州经营限制，使各地更多依靠独立小银行服务。**

一些州限制银行增设分支。按 §2.1 所述，1927 年《麦克法登法》限制跨州布点，1956 年道格拉斯修正案又限制银行控股公司进入禁止外州收购的州。设立全国性分支网络因此更困难。

> 这是历史成因。后来跨州限制逐步放宽，兼并整合加速，有助于理解 2.1 的集中趋势。

**English**

State restrictions on branch expansion kept banks local. Section 2.1 describes additional interstate restrictions under the McFadden Act and limits on holding-company acquisitions under the Douglas Amendment. Many markets consequently relied on separate small banks. Later liberalization facilitated consolidation.

### 2.3　用短期存款支持长期放贷 / Funding long loans with short deposits

题 / Q p. 44　书末 / Key p. 702

**首要风险是利率重定价错配和续作融资失败。**

若贷款为长期固定利率，存款先到期。加息后，即使存款都续存，付息成本也先升。假设 100 的存款全额重定价上升 1 个百分点，资产利息不变，则年化净利息收入少 1。

若储户不续存，长期贷款又无法立即收回，就只能动用流动资产、借款或折价卖出资产。

> 浮动贷款可缩小重定价缺口，但不能保证提款时有现金。要分别测算净利息收入和各时段资金缺口。

**English**

When deposit costs reset before fixed loan yields, a one-point rate rise on 100 of deposits cuts annualized net interest income by 1. Refusal to renew can also force emergency borrowing or asset sales before loans mature. Floating loan rates mitigate repricing risk but cannot ensure cash availability.

### 2.4　DLC 外汇交易亏损如何分摊 / DLC's trading loss

题 / Q p. 44　书末 / Key p. 703

**按表 2.2 静态冲击，700 万美元损失超过 500 万权益，缺口 200 万，可能触发接管或清算。**

单位为百万美元。忽略税收抵减、其他当期利润及清算成本，资产由 100 降至 93，存款 90、次债 5 不变，权益为 93−95 = −2。若余下资产可按账面价值变现且存款优先，存款受偿 90，次债得 3，损失率 2/5 = 40%，股东归零。

> 损失若另叠加表 2.3 中尚未入账的 0.6 税前利润，缺口将为 1.4。表 2.2 是期末快照，不能把已计入的利润再加一次。实际回收还受处置折价影响。

**English**

With the balance sheet held fixed except for a $7m loss, assets fall to $93m against $95m of liabilities. Equity is −$2m, making resolution likely. At book-value liquidation, ignoring tax benefits and costs, deposits receive $90m and subordinated debt receives $3m of $5m. Shareholders lose everything. A separate $0.6m of unbooked profit would reduce the gap to $1.4m. Avoid counting earnings already in the snapshot twice.

### 2.5　净利息收入的定义 / Net interest income

题 / Q p. 44　书末 / Key p. 703

**净利息收入 NII 等于期间利息收入减利息支出，表 2.3 中为 300 万美元。**

银行在贷款、债券等资产上收息，为存款、借款等负债付息。例如收息 600 万、付息 300 万，NII 为 300 万。手续费、交易损益、信用损失和工资另列。

> NII 是金额。净息差 NIM 通常等于年化 NII 除以平均生息资产，不能直接把 NII 当成净利润或利率。

**English**

Interest earned on loans and securities less interest paid on deposits and borrowings gives NII of $3m in Table 2.3. Fees, loan losses and expenses are separate. Dividing annualized NII by average earning assets produces a margin, whereas NII itself is a dollar amount.

### 2.6　三类风险在损益表中如何体现 / Where risks enter the income statement

题 / Q p. 44　书末 / Key p. 703

**(a) 信用风险主要冲击贷款损失，(b) 市场风险影响非利息收入和净利息收入，(c) 操作风险常增加非利息支出。**

借款人恶化会增加减值计提。交易头寸价格下跌形成交易亏损，资产负债重定价错配还会压缩净息收入。系统故障、欺诈、诉讼可带来赔付或修复成本。

> 报表科目与风险类别并非一一对应。例如越权交易的亏损可能记入交易损益，但成因涉及操作控制失效。

**English**

(a) Deteriorating credit increases loan loss expense. (b) Market losses reduce noninterest trading income, and mismatched rate resets affect NII. (c) Operational breakdowns often increase noninterest expense through repairs or compensation. A rogue trade shows why a reported trading loss can also have an operational cause.

### 2.7　私募、公募、尽力代销与确定承诺包销 / Offering and underwriting structures

题 / Q p. 44　书末 / Key p. 703

**私募与公募区分销售对象。尽力代销与确定承诺包销区分谁承担售不完或卖价过低的风险。**

私募面向选定的少数投资者，公募向更广泛市场发行。尽力代销时，投行尽力销售并按实售收取费用，未售部分的融资缺口由发行人承担。确定承诺包销时，投行按约定价买下约定发行量后再转售。

> 包销给发行人更确定的融资额，却把转售价格、库存及资金占用风险转给投行。销售方式和承销承诺是两个维度。

**English**

A private placement targets selected investors. A public offering reaches a broader market. Under best efforts the bank charges for sales achieved, leaving the issuer exposed to a shortfall. A firm commitment makes the bank buy the agreed quantity at a set price and bear resale and inventory risk. Distribution and risk allocation are distinct choices.

### 2.8　15 万股统一价格拍卖 / Clearing 150,000 shares

题 / Q p. 44　书末 / Key p. 703

**清算价每股 100 美元。H、C、F、A 分别获配 8 万、5 万、1 万、1 万股，B、E、D、G 各为零。**

按报价从高到低，H、C、F 分别报 125、110、105 美元，累计认购 14 万股。A 在 100 美元报 2 万股，累计需求首度达到或超过供给。余量 15−14 = 1 万股，故 A 获配 50%。

> 所有中标者均付 100 美元，发行总额为 1,500 万美元。高报价影响优先顺序，不是各自的成交价。

**English**

H, C and F bid $125, $110 and $105 for a cumulative 140,000 shares. A bids $100 for 20,000 against 10,000 remaining. All winners pay $100. H gets 80,000, C 50,000, F 10,000, A 10,000 and B, D, E, G zero. Proceeds equal $15m.

### 2.9　荷兰式 IPO 的好处与谷歌的改动 / Google's modified auction

题 / Q p. 44　书末 / Key p. 703

**广泛竞价有助于发现价格、降低低价发行和偏向关系客户的风险。谷歌保留了看完报价再定规模和配售比例的权利。**

纯统一价格拍卖通常先定供应量，按需求确定边际价格，高价者优先足额获配。案例 2.1 中，谷歌定价 85 美元，发行 19,605,052 股，达到价格门槛的投资者统一获得申购数量的 74.2%。

> 首日收盘价 100.34 美元，较发行价高约 18%。扩大参与度有助发现价格，仍无法保证发行价等于随后市价。

**English**

Broad participation can improve price discovery and reduce favored allocations. Google retained discretion over issue size and allocation after seeing bids. It issued 19,605,052 shares at $85, filling 74.2% of each qualifying bid. In a standard auction, higher bids would be filled first. The $100.34 first close still implied about 18% underpricing.

### 2.10　毒丸计划是否符合股东利益 / Poison pills and shareholders

题 / Q p. 44　书末 / Key p. 703

**取决于提高成交价的好处能否抵消阻碍竞购和管理层自保的代价。**

触发后稀释收购方等安排能提高强行收购成本。若董事会可以取消防御措施，就有时间寻找竞争买家，或用解除防御换取更高报价。反面是有价值的收购方可能不再出价，管理层也可能借此保住职位。

> 应比较股东预期价值。即使成功成交时溢价较高，若成交概率大幅下降，股东整体仍可能受损。

**English**

A board able to waive a dilutive defense can use the extra time to solicit rivals or bargain for a higher price. The defense can also deter offers or protect incumbent managers. Shareholders must weigh the higher conditional premium against a lower probability of sale.

### 2.11　综合银行的三种利益冲突及防范 / Three bank conflicts

题 / Q p. 44　书末 / Key p. 703

**承销与经纪、信贷与投行、客户开发与研究都可能相互冲突，核心控制是信息隔离和独立决策。**

① 承销部门要求经纪部门向客户推销滞销证券，应独立做适当性审查。② 信贷部门掌握客户未公开信息，须限制跨部门访问并记录授权。③ 投行为争取业务施压分析师给出买入评级，应切断评级与项目奖金的直接联系。

> 信息隔离墙解决泄密，还需合规监督、冲突披露与必要回避，以处理没有泄密也会存在的利益诱因。

**English**

Brokers might push unsold underwriting inventory, lenders might leak confidential borrower information to bankers, and analysts might inflate ratings to attract mandates. Independent suitability checks, information barriers and compensation independent of deals address these channels. Monitoring and recusal can still be needed when information is properly segregated.

### 2.12　交易账簿与银行账簿如何区分 / Banking and trading books

题 / Q p. 44　书末 / Key p. 704

**交易账簿主要容纳交易、做市等头寸，银行账簿主要容纳未归入交易账簿的敞口，如持有收息的贷款。**

按 §2.7.1 的简化框架，交易账簿通常每日按市场或模型重估，未出售也会产生估值损益。传统银行账簿贷款更多关注利息计提、偿付与信用减值。

> 资产名称不能单独决定归属。债券可能用于做市，也可能作长期投资。监管账簿边界与财务会计计量分类需分开判断。

**English**

Trading and market-making positions are typically revalued daily using quotes or models. Other exposures, including many loans held to collect cash flows, belong to the banking book, where interest and impairment matter. Purpose matters even for identical instruments. Regulatory books and financial reporting categories are separate classifications.

### 2.13　金融危机后贷款减值确认的变化 / Earlier recognition of credit losses

题 / Q p. 44　书末 / Key p. 704

**从侧重已发生损失转为前瞻估计预期信用损失，并通过损失准备影响贷款净账面额。**

按书中所述，对一般按摊余成本计量的贷款，IFRS 9 在信用风险未显著上升时通常采用未来 12 个月内可能违约所引起的信用损失，显著上升后计整个存续期。美国 CECL 对相应贷款一般估计全期预期损失。

> 12 个月指违约事件的窗口。若该窗口内发生违约，随后多年现金短缺也会影响该项估计。预期信用减值和每天按市场价格重估是两件事。

**English**

The shift was from incurred losses toward forward-looking allowances. For typical amortized-cost loans, IFRS 9 normally starts with losses from defaults possible in the next 12 months, moving to lifetime losses after a significant credit deterioration. U.S. CECL generally uses lifetime expected losses for these loans. The 12-month window concerns default timing. Cash shortfalls following these defaults may occur later.

### 2.14　发起并分销的业务模式 / Originate to distribute

题 / Q p. 44　书末 / Key p. 704

**放贷机构先发放贷款，再将贷款或其现金流打包分销给投资者，常借助证券化完成。**

与一直持有贷款收息相比，发起行能较快回收资金并赚取发起、销售或服务费。投资者承担合同转移给他们的风险。若有担保、回购承诺或自留分层，部分风险仍留在发起行。

> 费用与放贷量挂钩可能削弱筛选动机。若分销市场突然关闭，待售贷款会滞留表内，重新占用融资和资本。

**English**

A lender makes loans, pools or securitizes them and sells claims on cash flows. This releases funding and generates fees, but guarantees or retained tranches can leave exposure. Volume-based compensation can weaken screening, and a closed distribution market strands inventory on the lender's balance sheet.

### 2.15　DLC 应增加多少权益 / Additional capital for DLC

题 / Q p. 44　独立解答 / Further

**所需权益总额约 558.05 万美元，须在现有 500 万上再增加约 58.05 万美元。**

以百万美元为单位，利润 X 的均值 0.6、标准差 2。若权益 K 恰好覆盖 99.9% 的损失，Φ[(K+0.6)/2] = 0.999，K = 2×3.090232306−0.6 ≈ 5.580464612。新增 K−5 ≈ 0.580464612，按整美元向上取整为 580,465 美元。

> 正态分布下等于零的概率可忽略。题目求增量，且为股本不被耗尽，不能拿次级债替代原有 5 的权益。

**English**

In millions of dollars, Φ[(K+0.6)/2] = 0.999 implies K = 2×3.090232306−0.6 ≈ 5.580464612. Subtract existing equity of 5 to obtain approximately $580,465 extra. Subordinated debt does not prevent equity from being exhausted.

### 2.16　存款保险的道德风险与治理 / Deposit insurance incentives

题 / Q p. 45　独立解答 / Further

**保障降低挤兑风险，也削弱受保储户约束银行冒险的动力。可用风险差别费率、资本要求和监督干预来缓解。**

在保障范围内，储户可能只追逐高存息。银行可高息揽储并投向高风险贷款，成功收益归股东，失败的部分成本由保险基金承担。按风险提高保费可减少隐性补贴，更厚的权益使股东承担更多损失。

> 保障上限可保留部分市场纪律，但未受保资金更易流失。保险设计应同时考虑挤兑和冒险两种风险。

**English**

Protected savers may chase high rates without monitoring bank assets. Owners can keep gains from risky loans while shifting some downside to the insurance fund. Risk-based premiums reduce the subsidy, capital increases owners' exposure, and supervision constrains excessive risk. Coverage limits restore some discipline at the cost of greater run risk.

### 2.17　21 万股拍卖怎样分配同价订单 / Tied bids for 210,000 shares

题 / Q p. 45　独立解答 / Further

**每股 42 美元。A、B、C、D、E、F、G、H 依次分得 6、2、3、0、2.5、2.5、0、5 万股。**

先满足报 80、60、55、50 美元的 B、H、C、A，累计 2 + 5 + 3 + 6 = 16 万股。剩 5 万。E 与 F 均报 42，各申购 4 万，边际档获配比例为 5/8 = 62.5%，各得 2.5 万。

> 按同价同比例分配，D 和 G 低于清算价。校验股数合计 21 万，发行额为 210,000×42 = 882 万美元。

**English**

B, H, C and A receive 20,000, 50,000, 30,000 and 60,000 respectively. The last 50,000 shares meet 80,000 of demand at $42. E and F each receive 62.5% of 40,000, or 25,000. D and G receive none. All pay $42 per share, raising $8.82m.

### 2.18　投行如何选择包销和尽力代销 / Underwriting ten million shares

题 / Q p. 45　独立解答 / Further

**全部售出且忽略成本时，转售价高于 10.20 美元，包销更赚钱。低于 10.20 美元则代销更有利。**

包销先付 1,000 万×10 = 1 亿美元，以平均价格 P 卖完，毛利为 1,000 万×(P−10)。代销每股收 0.20 美元，售出 n 股赚 0.20n，卖完得 200 万。令两者相等得 P = 10.20。

若只卖出部分，包销余股仍需估价并占用资金，代销只是少收佣金。发行人则更看重包销锁定的筹资额。

> 10 美元是包销自身的毛利盈亏平衡点，10.20 美元才是与全额代销的比较点。实际选择还要考虑承销成本、价格下行与销售概率。

**English**

A commitment ties up $100m and earns 10m×(P−$10) on full resale at average P. Best efforts earns $0.20 per share sold, or $2m if fully placed. Gross profits coincide at $10.20. Above this the commitment earns more, below $10 it loses money. Unsold inventory and financing costs burden the underwriter, while the issuer benefits from funding certainty.

## 03　保险公司与养老金计划 / Insurance Companies and Pension Plans

### 3.1　定期寿险与终身寿险 / Term versus whole life

题 / Q p. 71　书末 / Key p. 704

**定期寿险保约定期限内身故，终身寿险在保单有效期间提供终身保障，通常还积累现金价值。**

以十年期产品为例，期满仍生存的被保险人通常没有身故给付。终身寿险若采用均衡保费，年轻时收取的保费高于当期死亡成本，差额积累并投资，补贴晚年的高额保障成本。

> 比较报价要同时看保障期限、现金价值和退保条款。终身保障仍以合同持续有效为前提。

**English**

Term cover pays on death within a fixed term and generally pays no death benefit on survival to expiry. Whole life covers death whenever it occurs while the policy remains in force. Early level premiums exceed mortality costs and accumulate value to support higher costs later.

### 3.2　变额寿险与万能寿险 / Variable and universal life

题 / Q p. 71　书末 / Key p. 704

**两者都是书中的终身寿险。变额寿险允许投保人选择投资，万能寿险则可调整保费。**

变额寿险将早期保费扣除保障成本后的积累按投保人选择投资，身故给付可随投资表现超过约定下限。万能寿险由保险人投资于债券等固定收益资产，设有最低计息保证，投保人可把保费降至合同下限。身故给付可选固定金额，也可约定在投资收益超过保证水平时增加。

> 可选择资产、可调整缴费和最低给付是三个不同维度。缴费灵活不等于保障没有持续成本。

**English**

Both are forms of whole life cover in the chapter. With variable life, the owner directs investments and performance can lift the death benefit above its floor. With universal life, the insurer invests in fixed income and guarantees a minimum return. Premiums may fall to a contractual minimum. The death benefit can be fixed or can rise when returns exceed the guarantee.

### 3.3　长寿与死亡风险落在哪种合同上 / Longevity and mortality exposures

题 / Q p. 71　书末 / Key p. 704

**(a) 终身年金承担长寿风险，(b) 终身寿险承担死亡风险。**

活得比预期久会增加年金支付期数。死亡提前则让寿险理赔更早到期，且可能少收后续保费。两种变化分别推高相应负债的现值。

> 两类业务可形成部分自然对冲，但年龄、人群和保额若不匹配，死亡率变化仍会影响净负债。

**English**

(a) Annuities cost more when recipients survive for more payments. (b) Whole life costs more when death benefits come due sooner, possibly cutting off premiums. Differences in population or benefit size leave residual risk even when both products are sold.

### 3.4　Equitable Life 隐含的免费期权 / Equitable Life's embedded option

题 / Q p. 71　书末 / Key p. 704

**客户获得年金转换利率的下限保护，保险人相当于卖出了保证年金选择权。**

把退休账户转换为终身年金时，按市面利率与保证利率中较高者计算。若市场利率下降，同一本金按市场条件只能换来较少的年金，但客户可锁定较高给付。若利率上升，仍可享受市场条件。

> “免费”指保障没有得到适当单独定价，并不表明期权价值为零。利率下降和寿命延长会同时抬高保险人负担。

**English**

The policyholder could convert the retirement balance at the greater of the guaranteed and market rates. Falling rates make the guaranteed income valuable, while rising rates leave the customer free to take market terms. Failing to price the floor transfers option value to customers. Longer lives further increase its cost.

### 3.5　50 岁女性两年期寿险的年初保费 / Two-year level term premium

题 / Q p. 71　书末 / Key p. 705

**无费用、零利率下，每年期初的均衡纯保费约 3,109.81 美元，取整为 3,110 美元。**

由表 3.1，首年死亡概率为 0.002980，次年无条件死亡概率为 (1−0.002980)×0.003240 = 0.0032303448。预期赔款为 100 万×(0.002980+0.0032303448) = 6,210.3448 美元。

首期必缴，第二期只在首年存活时缴。令 P×(1+0.997020) = 6,210.3448，解出 P。

> 直接将赔款除以 2 会高估缴费次数。保费和赔款都必须按各自现金流发生的概率加权。

**English**

Year-one death probability is 0.002980. Death in year two has unconditional probability 0.997020×0.003240 = 0.0032303448. Expected claims are $6,210.3448. Only survivors pay the second premium, so P(1+0.997020) = 6,210.3448. The zero-rate annual premium is $3,109.81 before expenses and profit.

### 3.6　30 岁的人存活至 90 岁的条件概率 / Surviving from age 30 to 90

题 / Q p. 71　书末 / Key p. 705

**男性约 19.42%，女性约 30.94%。**

设 S(a) 为自出生存活至年龄 a 的概率。存活到 90 岁的人已经活到 30 岁，故条件概率是 S(90)/S(30)。男性为 0.18913/0.97371 ≈ 0.19424，女性为 0.30509/0.98594 ≈ 0.30944。

> 90 岁生存概率列以出生为起点。若当前已知年龄为 30，直接读 90 岁一行会低估生存机会。

**English**

Reaching 90 implies reaching 30, so divide survival from birth to 90 by survival to 30. Men have 0.18913/0.97371 ≈ 19.42% and women 0.30509/0.98594 ≈ 30.94%. Reading the age-90 row alone ignores survival already observed.

### 3.7　财产与意外险最危险的承保特征 / Concentration in property and casualty cover

题 / Q p. 71　书末 / Key p. 705

**巨灾导致同时索赔，大规模责任险赔案还可能在多年后集中暴露。**

一次飓风或地震会同时损坏同一区域的大量房屋。石棉等责任险风险则可因法律认定、索赔规模或潜伏期变化影响许多旧保单。同一冲击把原来看似分散的赔付联结起来。

> 大数定律对独立小额风险更有效。应按地区、灾因和责任来源看累积限额，不能只看已签保单数量。

**English**

A hurricane can trigger many property claims at once. Long-tail liabilities such as asbestos can be revalued across many old policies after a common legal development. Correlation and uncertain severity defeat simple pooling. Monitor accumulated exposure by location and common cause.

### 3.8　巨灾债券如何转移损失 / How a catastrophe bond transfers risk

题 / Q p. 72　书末 / Key p. 705

**投资者用承担约定巨灾损失换取较高票息，保险人得到一种再保险替代。**

投资者先缴本金。若没有达到约定触发条件，一般收息并在到期收回本金。若灾害触发合同，按条款减免利息或减记部分乃至全部本金，释放资金补偿保险人的损失。

> 触发条件可能是实际赔款，也可能是灾害强度等指标。触发额与实际赔款不一致，会给保险人留下基差风险。

**English**

Investors fund the principal and receive an enhanced coupon. Without a qualifying event, principal normally returns at maturity. A trigger diverts coupon or principal to cover the insured layer. If an index or physical measurement differs from actual claims, the insurer retains basis risk.

### 3.9　预期损失相同的企业债与巨灾债 / Corporate versus catastrophe debt

题 / Q p. 72　书末 / Key p. 705

**对已有充分分散的传统证券组合，在题设条件下通常更倾向巨灾债。**

价格、票息、期限和各年预期损失相同，预期现金流可近似比较。B 级企业债更可能在衰退、现有资产下跌时违约。若灾害触发与市场弱相关，巨灾债对原组合的协方差贡献较小。

> 结论依赖原组合与违约或灾害的联合分布。已有大量同灾种敞口、流动性不足或单笔尾部损失过大，都可能改变选择。

**English**

With equal price, coupons, maturity and annual expected losses, a diversified traditional portfolio would generally favor the CAT bond. Corporate defaults cluster in recessions, whereas a weakly market-correlated disaster adds less covariance. Existing catastrophe exposure, illiquidity or tail constraints could reverse that preference.

### 3.10　美国、加拿大和英国医疗保障的筹资差异 / Financing health care

题 / Q p. 72　书末 / Key p. 705

**按本章比较，美国私人保险作用较大，加拿大和英国以公共筹资覆盖核心医疗服务。**

美国许多人通过雇主或个人购买保险，同时存在面向特定群体的公共项目。加拿大以公共保险支付核心医疗费用。英国通过公共医疗体系提供广泛服务，也有并行的私人医疗选择。

> 区分谁付钱与谁提供医疗。公共筹资不等于所有医疗机构都由政府经营，也不意味着所有服务均全额保障。

**English**

In the chapter's comparison, the U.S. relies heavily on employer or individual private coverage alongside public programs. Canada publicly insures core care. The UK has a broad public service alongside private options. Public funding does not imply government ownership of every provider or universal cover of every service.

### 3.11　商业失业保险为什么难做 / Insuring job loss

题 / Q p. 72　书末 / Key p. 705

**主要是投保前的逆向选择与投保后的道德风险，经济衰退还会带来相关索赔。**

知道企业即将裁员的人更愿购买，导致承保人低估平均风险。购买后，赔偿可能减少保住工作或积极再就业的激励。衰退期间，多名客户可能同时失业。

> 等待期、核实非自愿失业、限制替代率与给付期限可改善激励。系统性失业风险还需单独做压力测试。

**English**

Workers with private warning of layoffs are more likely to enroll, creating adverse selection. Benefits can weaken incentives to retain work or search for a new job, creating moral hazard. Recessions cluster claims. Waiting periods, involuntary-loss checks and capped benefits help, but aggregate stress remains.

### 3.12　财险为何通常需要更多资本 / Why property insurers often need more capital

题 / Q p. 72　书末 / Key p. 705

**本章假设下，财险赔款围绕均值的波动及尾部风险更大，需要更厚的意外损失缓冲。**

大量普通寿险死亡给付在正常年份可用生命表相对稳定地预测。巨灾和责任险事件则可能同时触发许多大额赔付。即使两类组合的平均赔款相同，财险高分位损失也可能远大于均值。

> 资本需求取决于尾部及分散程度。疫情、利率保证或资产负债错配同样能使特定寿险组合需要较多资本。

**English**

Ordinary mortality claims across many lives are relatively predictable. Catastrophes or shared liability events can cause many large claims together. Even with equal expected losses, the high loss quantile can be much higher for property insurers. Guarantees or systemic mortality shocks can still make a life book risky.

### 3.13　综合成本率超过 100% 还能盈利吗 / Combined ratio and profit

题 / Q p. 72　书末 / Key p. 705

**可以。综合成本率衡量承保结果，总利润还包括投资收益等项目。**

按题目简化口径，赔付率 = 赔款/保费，费用率 = 佣金及经营等费用/保费，两者之和即综合成本率。若保费为 100，赔款 75、费用 30，综合成本率为 105%，承保亏损 5。若投资净收益为 8，忽略其他项目，总利润为 3。

> 保费通常先收，赔款后付，期间有可投资资金。判断盈利时应分开看定价质量和投资回报的可持续性。

**English**

Loss ratio is claims divided by premiums. Expense ratio is underwriting expenses divided by premiums in this simplified example. With premiums 100, claims 75 and expenses 30, the combined ratio is 105% and underwriting loses 5. Investment income of 8 on funds held before claims produces profit of 3. A sub-100% ratio is not necessary for overall profit.

### 3.14　确定给付与确定缴费养老金 / Defined benefit versus defined contribution

题 / Q p. 72　书末 / Key p. 706

**DB 先承诺退休给付公式，DC 先规定缴费安排，投资风险和缺口的承担者不同。**

DB 通常按工龄和工资确定养老金，资产集中投资，若资产不足以覆盖承诺，发起企业通常首先承压。DC 将雇主与个人缴款记入个人账户，退休资产取决于缴费和收益，可再购买年金。

> DB 要比较计划资产与负债现值，DC 更关注账户累积和退休时的购买力。DC 个人未买年金时还承担活得比资产更久的风险。

**English**

DB pools assets and promises a pension formula linked to salary and service. The sponsor generally faces any shortfall. DC specifies contributions to an individual account. Returns determine retirement wealth, which may buy an annuity. Without one the member also risks outliving the account.

### 3.15　零实际回报下所需的养老金缴费率 / Pension funding at zero real return

题 / Q p. 72　书末 / Key p. 706

**雇主和雇员合计每年须缴实际工资的 37.5%。**

工资随通胀增长，设实际年工资为 X。债券只赚通胀，故实际收益率为零。退休金实际金额每年 0.75X，支付 20 年共 15X。工作 40 年若缴费率为 c，累积为 40cX。令 40cX = 15X，得 c = 0.375。

> 实际收益为零时，年初或年末支付不改变结果。这里没有额外费用或寿命不确定性，37.5% 为总缴费比例。

**English**

Real salary X is constant and the real bond return is zero. Twenty years at 0.75X cost 15X in real terms. Forty contributions at rate c accumulate to 40cX. Equating the two gives c = 37.5% of salary, including both employer and employee contributions. Payment timing is immaterial at a zero real rate.

### 3.16　60 岁男性三年期、500 万美元寿险 / Three-year term insurance at age 60

题 / Q p. 72　独立解答 / Further　· 口径核对 / Check

**期初均衡年保费约为 59,739.63 美元，取整约 59,740 美元。**

表 3.1 男性 60、61、62 岁的一年条件死亡概率为 0.011447、0.012352、0.013248。三个年初存活概率为 1、0.988553、0.976342393。逐年相乘得无条件死亡概率 d₁ = 0.011447、d₂ = 0.012210607、d₃ = 0.012934584。

半年利率 3%，年中赔付现值为 500 万×(d₁/1.03 + d₂/1.03³ + d₃/1.03⁵) ≈ 167,227.56。保费现值为 P×(1 + 0.988553/1.03² + 0.976342393/1.03⁴) ≈ 2.799273585P。两者相等求解。

> 第 55 页示例的 0.11447 与表 3.1 不符。应用 0.011447，才与 61 岁生存概率 0.84527 相符。年中赔款和年初保费的半年期数也要分开。

**English**

Table 3.1 gives male death rates 0.011447, 0.012352 and 0.013248. Start-of-year survival weights 1, 0.988553 and 0.976342393 imply unconditional death probabilities 0.011447, 0.012210607 and 0.012934584. Discount $5m times each by 1.03 raised to powers 1, 3 and 5 to obtain $167,227.56. Discount the premium weights at powers 0, 2 and 4 to obtain 2.799273585. Division gives $59,739.63 annually. The 0.11447 in the page 55 example conflicts with the survival column. Use 0.011447.

### 3.17　比例再保与门槛触发合约的现值 / Quota share and a binary trigger

题 / Q p. 72　独立解答 / Further

**(a) 约 8,571.43 万美元，(b) 约 1,511.00 万美元。**

以百万美元计。题设损失不含系统性风险，按可分散、无额外风险加价处理，用预期赔付按 5% 贴现。

(a) 赔付为 0.6X，故价格为 0.6×150/1.05 = 85.7143。

(b) 损失超过 200 的标准化阈值为 (200−150)/50 = 1，触发概率 1−Φ(1) ≈ 0.158655。价格为 100×0.158655/1.05 ≈ 15.1100。

> 第二份合同一旦触发就固定支付 100，并不按超出 200 的金额赔付。真实再保报价还可能含费用和资本成本。

**English**

Treat fully diversifiable losses as carrying no risk premium and discount expected payments at 5%. In $m, (a) 0.60×150/1.05 = 85.7143. (b) The trigger z-score is (200−150)/50 = 1. The fixed payout has value 100[1−Φ(1)]/1.05 = 15.1100. The second claim pays the same $100m whether losses are $201m or $250m.

### 3.18　降息 200 基点、股票不涨时的 DB 计划 / A two-point yield fall for a DB fund

题 / Q p. 73　独立解答 / Further

**债券升值，但养老金负债现值也升高。若负债的金额久期超过债券资产的金额久期，资金缺口会扩大。**

假设相关收益率平行下降 0.02，忽略新增缴付、票息和凸性。金额久期等于一笔资产或负债的现值乘以其修正久期。资产为 A，债券占 40%，修正久期 Dᵦ，负债为 L、修正久期 Dₗ。盈余变动约为 0.02(0.4ADᵦ − LDₗ)。

若初始 A = L = 100，两边久期均为 10 年，资产增约 8，负债增约 20，盈余少 12。

> 题目未给久期与初始资金覆盖率，不能断言一定恶化。200 基点冲击较大，精算时应按新曲线重新折现。

**English**

Assuming parallel shifts, flat equities and no carry, the first-order surplus change is 0.02(0.4ADᵦ−LDₗ), using modified durations. If A = L = 100 and both durations equal 10, bonds gain 8 while liabilities rise 20, reducing surplus by 12. Deterioration is likely but depends on exposure. A large shock warrants full revaluation.

### 3.19　实际工资增长时的养老金缴费率 / Pension contributions with real wage growth

题 / Q p. 73　独立解答 / Further　· 口径核对 / Check

**按每年末缴费、退休一年后首次领取末薪的 70%，所需合计缴费率约为 25.02%。**

用实际金额近似，工资增 2%，投资赚 1.5%，养老金逐年减 1%。设末薪为 S，退休前 j 年的工资为 S/1.02ʲ，该期缴费到退休时增至 cS(1.015/1.02)ʲ。j 从 0 到 44 求和得 40.471166cS。

退休时的给付现值为 0.70S×Σ[0.99ʲ/1.015ʲ⁺¹]，j 从 0 到 17，共 18 期，得 10.126781S。两者相等，c = 10.126781/40.471166 ≈ 25.0222%。

> 若假定退休当日立即领首笔、缴费时点不改，给付现值乘 1.015，所需比例约 25.40%。题目未给通胀水平，利差视作实际利率是估算约定。

**English**

Use approximate real rates of 2% for wages, 1.5% for investment and −1% for benefits. With final salary S and year-end contributions, retirement wealth is cS times the sum of (1.015/1.02)ʲ for j = 0 to 44, or 40.471166cS. Benefits starting one year later cost 0.70S times the sum of 0.99ʲ/1.015ʲ⁺¹ for j = 0 to 17, or 10.126781S. Thus c = 25.02%. Immediate first payment raises the rate to 25.40% with unchanged contributions.

## 04　基金管理人 / Fund Managers

### 4.1　开放式与封闭式基金 / Open-end versus closed-end funds

题 / Q p. 95　书末 / Key p. 706

**传统开放式基金可按净值申购和赎回，份额随资金流变化。封闭式基金的流通份额通常相对固定，投资者主要在市场上转让。**

开放式基金若有净赎回，需要准备现金或卖出资产。封闭式基金持有人在交易所卖给其他投资者，一般不直接抽走基金资产，但成交价会反映二级市场供求。

> 两种机制把流动性压力放在不同地方。前者影响基金的资产变现，后者可能让卖方承担折价。

**English**

Subscriptions create and redemptions cancel units of an open-end fund at NAV, so withdrawals may require asset sales. A closed-end fund usually has fixed shares trading among investors. Selling need not drain portfolio cash, but sellers may face a discount.

### 4.2　开放式基金的每份 NAV / Open-end NAV per share

题 / Q p. 95　书末 / Key p. 706

**每份净值 =（资产公允价值总额 − 负债）/已发行在外份额。书中美国例子按交易日纽约时间下午 4 点估值。**

若证券和现金合计 1.02 亿，已计费用等负债 200 万，流通 1,000 万份，NAV = 1 亿/1,000 万 = 10。截止前的合规订单按本次确定的净值交易，截止后的订单通常等下一次。

> 书末以所持资产除以份额表示，隐含已扣负债或忽略负债。注意每份净值与全基金规模单位不同。

**English**

Subtract liabilities from marked assets and divide by outstanding shares. Assets of 102m less liabilities of 2m across 10m shares yield 10 per share. The U.S. example values the fund each business day at 4 p.m. New orders after cutoff normally receive the next valuation.

### 4.3　封闭式基金的两种每股价值 / Closed-end asset value and market price

题 / Q p. 96　书末 / Key p. 706

**一是底层组合的每份净值，二是基金份额本身的市场交易价。它们可不同，书中常见市价低于净值。**

若每份净资产为 10，市场只愿出 9，折价率为 (10−9)/10 = 10%。普通持有人无法随时按 10 赎回，仅买入低价份额不能立即锁定 1 的利润。

> 严格说第二个数是市场价。费用、流动性与投资者预期都会影响折溢价，溢价也可能出现。

**English**

The share price usually falls below portfolio NAV per share, the market value of assets less liabilities divided by shares outstanding. A price of 9 against NAV of 10 implies a 10% discount, (10−9)/10. Investors generally lack immediate NAV redemption, so a discount can persist. Premiums are possible too.

### 4.4　如何构建指数基金 / Building an index fund

题 / Q p. 96　书末 / Key p. 706

**目标是尽量跟踪指定指数的收益，可以完全复制、抽样复制或利用指数期货。**

完全复制按指数权重购入全部成分股，并随权重或成分变化再平衡。抽样法用子集匹配行业、规模等暴露。期货搭配现金等资产也可获得指数敞口。

> 考察跟踪偏离和跟踪误差时，别忽略费用、交易成本、现金拖累及指数是否含分红再投资。

**English**

Replicate the index at its constituent weights and rebalance when it changes, select a representative sample, or combine index futures with cash holdings. Fees, trading costs and dividend conventions can create tracking differences even without active stock selection.

### 4.5　前端与后端销售费用 / Sales loads

题 / Q p. 96　书末 / Key p. 706

**(a) 前端费在购买份额时扣取，(b) 后端费在赎回时扣取。**

若前端费按投入金额的 3% 计，支付 1 万后实际投资 9,700。若另一个产品仅收后端费，按赎回金额 2% 计，赎回 1.2 万时扣 240，实收 11,760。

> 算投资者回报应用实际投入与实收金额。后端收费基数和是否随持有年限递减要看产品条款。

**English**

(a) A front-end charge of 3% of a 10,000 purchase leaves 9,700 invested. (b) A back-end charge of 2% of a 12,000 redemption leaves proceeds of 11,760. Compare returns using actual investor cash flows and the specified fee base.

### 4.6　ETF 如何跟踪指数并约束折溢价 / Index ETF mechanics

题 / Q p. 96　书末 / Key p. 707

**基金按指数权重持有成分证券或代表性样本，并随指数调整持仓。授权参与者可用证券篮子与大额 ETF 份额双向申赎。普通投资者在交易所买卖。**

当 ETF 明显溢价时，可买篮子换取 ETF 再卖出。明显折价时，可买 ETF 赎回篮子再卖出。两种交易都促使价格靠近净值。

(a) 相比传统开放式基金，可盘中交易，在可借券时可做空，实物赎回还能减少基金被迫卖券。(b) 相比封闭式基金，申赎机制通常使折溢价更小。

> 交易成本、篮子流动性及市场交易时差会限制套利，极端时仍可有明显折溢价。

**English**

The fund tracks its index by holding and rebalancing the constituents or a representative sample. Authorized participants can deliver a basket for ETF units to sell at a premium, or buy discounted units and redeem for the basket. (a) Compared with traditional open-end funds, ETFs offer intraday trading, possible short sales and fewer forced sales with in-kind redemption. (b) Creation and redemption generally narrow discounts relative to closed-end funds. Frictions can still allow gaps.

### 4.7　为什么年化回报要用几何平均 / Arithmetic and geometric means

题 / Q p. 96　书末 / Key p. 707

**算术平均描述各期收益率的简单平均，几何平均增长因子才对应持有多期的复合年化收益。**

对正数 x，算术平均为 Σx/n，几何平均为乘积的 n 次方根。用收益率时先令 x = 1+r，取几何平均再减 1。若先涨 20% 再跌 20%，算术平均为 0，实际财富变为 1.2×0.8 = 0.96，复合年化约 −2.02%。

> 波动使几何平均通常小于算术平均。多期业绩若只报算术平均，容易高估持续持有者的财富增长。

**English**

Arithmetic mean is the sum divided by n. Geometric mean is the nth root of the product of positive observations. For compounded returns use the geometric mean of 1+r and subtract one. A 20% gain then a 20% loss gives arithmetic zero but √0.96−1 ≈ −2.02% annualized. Compounding captures volatility drag.

### 4.8　基金交易中的四种利益冲突 / Four trading conflicts

题 / Q p. 96　书末 / Key p. 707

**(a) 迟盘交易，(b) 利用滞后估价择时，(c) 抢先交易，(d) 以交易佣金换取基金销售。**

(a) 截止后才新增或修改订单，却违规套用截止时净值。(b) 利用时区差或不活跃价格令 NAV 滞后，频繁低买高卖。(c) 在大额机构订单执行前，利用未公开订单信息先行交易。(d) 基金把交易指给某券商，换取该券商向客户推荐基金。

> 迟盘改变订单适用的价格时点，择时可发生在截止前。后者的问题包括特殊待遇和成本由其他持有人承担，不能把所有择时等同于迟盘。

**English**

(a) Late trading improperly applies the old NAV to orders placed or changed after cutoff. (b) Favored clients may use frequent trades to exploit stale prices before cutoff. Special privileges can shift costs to other investors. (c) Front running exploits advance knowledge of a price-moving order. (d) Directed brokerage here exchanges order flow for fund recommendations. Existing investors may bear dilution or execution costs.

### 4.9　公募基金与对冲基金的三个约束差异 / Three mutual fund constraints

题 / Q p. 96　书末 / Key p. 707

**教材举例包括投资政策披露、每日计算 NAV、限制杠杆。**

公募面向众多零售客户，披露帮助比较产品，每日估值支持申赎公平，杠杆限制约束损失放大。书中的私募对冲基金通常面向更专业的投资者，在这些方面有更多合同安排空间。

> 这是 §4.5 的制度对比。不能由此推断所有对冲基金均无报告、估值或融资约束。

**English**

The chapter cites investment policy disclosure, daily NAV calculation and leverage limits. These protect retail buyers through transparency, fair dealing and limits on magnified losses. Hedge funds generally have more flexibility on these dimensions, though contracts and other rules can still constrain them.

### 4.10　可转债策略拥挤会降低利润吗 / Crowding in convertible bonds

题 / Q p. 96　书末 / Key p. 707

**拥挤可能压低超额收益，单看 70% 的成交占比还无法判断下降幅度。**

书末强调对手方的作用。若只看基金彼此交易取得的相对定价优势，一方占便宜对应另一方吃亏。若许多基金同时买低估转债并卖空股票，对转债的需求会推高其价格，借券成本也可能上升，原有价差被挤压。行情逆转时集中平仓又会放大冲击成本。

> 成交量不等于方向相同的净仓位。不同交易者也可能承担信用、波动和流动性风险以赚取补偿，不能将所有收益都归结为同行间零和转移。

**English**

The answer key emphasizes that funds cannot all earn trading gains at each other’s expense. More funds bidding for cheap convertibles can raise prices and stock-borrow costs, eroding relative-value profits. Simultaneous exits amplify impact. A 70% trading share alone does not establish identical positions or inevitable losses. Risk-bearing and liquidity provision may still earn compensation.

### 4.11　业绩报酬的三项保护条款 / Hurdle, high-water mark and clawback

题 / Q p. 96　书末 / Key p. 707

**门槛收益率规定何时能计提，高水位限制重复收费，追回条款处理过去已收的费。**

门槛如 5%，达到约定收益后才适用提成，按超额或全部利润计取取决于合同。若高水位为 100，净值从 80 恢复至 95，不应仅因当期上涨再次计提。追回条款则允许按约定返还或抵扣部分过去的提成。

> 高水位主要约束未来收费，不能自动取回已付费用。还要看赎回、清盘及计费基准如何处理。

**English**

A hurdle sets the return threshold for incentive fees. A high-water mark of 100 prevents new fees merely for recovering from 80 to 95. A clawback permits some past fees to be returned or offset against later losses. A high-water mark alone does not refund fees already collected.

### 4.12　2 加 20 收费下如何净赚 20% / Gross return needed for 20% net

题 / Q p. 96　书末 / Key p. 707

**所需费前收益率为 27%。**

设费前收益率为 r，先扣 2% 管理费，剩余正利润再扣 20%。目标净收益满足 0.8(r−2%) = 20%，所以 r = 2% + 20%/0.8 = 27%。校验管理费 2%、业绩费 5%，合计扣 7 个百分点。

> 把提成误按费前总收益计算会改变答案。若扣完管理费没有正利润，本题合同下业绩费为零。

**English**

Deduct the 2% management fee first, then take 20% of positive remaining profit. Solve 0.8(r−2%) = 20% to obtain r = 27%. Fees are 2% plus 5% of initial assets, leaving 20%. The incentive charge would vanish if net trading profit were nonpositive.

### 4.13　长期判断正确能否忽略短期亏损 / Can a fund ignore short-term losses?

题 / Q p. 96　书末 / Key p. 707

**不能。能否把仓位维持到判断兑现，取决于融资和资金流动性。**

杠杆交易短期逆向波动会消耗净值、触发保证金追缴，还可能引发投资者赎回。若不能及时筹资，基金被迫在不利价格平仓，之后价格回归也无法挽回已实现损失。

> 策略评估应加入最大回撤、追加保证金和应急现金需求。终点收益预测遗漏了途中被迫退出的可能。

**English**

A leveraged fund may face margin calls, tighter financing and redemptions during interim losses. Forced liquidation prevents participation in a later recovery even if the thesis is correct. Assess drawdown, collateral needs and cash survival as well as long-term return.

### 4.14　主经纪商能否管住基金风险 / Prime broker discipline

题 / Q p. 96　书末 / Key p. 707

**主经纪商能约束杠杆和抵押品风险，但无法自动覆盖基金全部风险。**

主经纪商提供融资和借券，能通过初始保证金、抵押折扣、集中度限制和追保约束仓位。它主要保护自己的债权。若基金分散使用多家机构，任何一家都可能看不到全组合。

> 基金仍需自行汇总跨经纪商杠杆、流动性和尾部敞口。多个经纪商同步提高保证金会放大现金需求。

**English**

Financing terms, haircuts, concentration limits and margin calls constrain fund leverage. A prime broker protects its own claim and may see only part of a multi-broker portfolio. The fund must aggregate exposures itself and stress simultaneous calls from several lenders.

### 4.15　对称涨跌四年后的累计回报 / Four years of offsetting returns

题 / Q p. 96　独立解答 / Further

**四年累计约 −2.070784%，复合年化约 −0.522%。**

设初始财富为 1，终值 = 1.08×0.92×1.12×0.88 = (1−0.08²)(1−0.12²) = 0.97929216。减 1 得累计回报。取终值的四次方根再减 1 得年化值。

> 每对等幅涨跌使财富乘以 1−r²，低于 1。四个数的算术平均为零，不能用来表示本题累计回报。

**English**

Wealth becomes 1.08×0.92×1.12×0.88 = (1−0.08²)(1−0.12²) = 0.97929216. Subtract one for a cumulative −2.070784%. The fourth root less one gives about −0.522% annualized. The zero arithmetic average misses the compounding loss.

### 4.16　五只子基金与双层收费 / Two layers of fund fees

题 / Q p. 96　独立解答 / Further

**按五只等额配置，毛收益 8.20%，子基金收 3.560%，母基金收 1.364%，最终投资者净得 3.276%。**

① 五只费前收益百分数之和为 41，平均 8.2。每只收费为 2 + 0.2×max(r−2,0)，依次为 2、2、3.6、4.6、5.6，平均 3.56。

② 子基金净收益依次为 −7、−1、6.4、10.4、14.4，平均 4.64。母基金先扣 1，再提 0.1×3.64 = 0.364。

③ 投资者得 4.64−1−0.364 = 3.276。各方合计为 8.20，均以原始组合本金为基数。

> 各子基金均收管理费，但只对扣除管理费后的正利润提成，亏损子基金不会返还其他子基金的提成。先合并再收费会低估费用。

**English**

Assume equal weights. Gross returns average 8.20%. Each fund charges 2 + 0.2max(r−2,0) in percent, giving 2, 2, 3.6, 4.6 and 5.6. The average fee is 3.56%. Net returns of −7, −1, 6.4, 10.4 and 14.4 average 4.64%. The fund of funds takes 1 + 0.1(4.64−1) = 1.364%. Investors retain 3.276%. The three shares add to 8.20%. Every fund charges management fees. Apply incentives separately to positive profits after management fees before averaging.

### 4.17　养老金投资对冲基金的净收益图 / Plotting the pension investor's return

题 / Q p. 96　独立解答 / Further

**横轴为基金投资费前收益 r，纵轴为养老金费后收益 y。以百分数作图，折点在 (2,0)，左右斜率分别为 1 和 0.8。**

按 §4.5.1，y = r−2−0.2max(r−2,0)。r ≤ 2 时，y = r−2。r 高于 2 时，y = 0.8(r−2)。

用直线依次连接 (−20,−22)、(0,−2)、(2,0)、(10,6.4)、(20,14.4)、(30,22.4)。

> 管理费使基金费前持平时客户仍损失 2%。超过折点后每多赚 1 个百分点，养老金只保留 0.8 个百分点。图中无额外门槛或历史亏损。

**English**

In percentage units let r be gross fund return. Net pension return is y = r−2−0.2max(r−2,0). Up to 2%, y = r−2 with slope 1. Above 2%, y = 0.8(r−2) with slope 0.8. Join (−20,−22), (0,−2), (2,0), (10,6.4), (20,14.4), (30,22.4). The kink is the point at which positive after-management profit starts attracting incentive fees.

![4.17](figures/4.17.svg)

## 05　金融工具 / Financial Instruments

### 5.1　远期的多头和空头 / Long and short forwards

题 / Q p. 124　书末 / Key p. 708

**多头承诺到期按约定价买入，空头承诺按同价卖出。**

交割价 K，到期市价 S。每单位多头收价值 S 的资产、付 K，净额 S−K。空头交付资产收 K，净额 K−S。若 K = 50、S = 55，多头赚 5、空头亏 5。

> 两个方向的合同收益相加为零。即使价格不利，远期双方仍负履约义务。

**English**

The long must buy at K and receives net value S−K at maturity. The short must sell and receives K−S. If K = 50 and S = 55 the long gains 5 and the short loses 5. Neither has a right to walk away solely because price moved adversely.

### 5.2　套期保值、投机与套利 / Hedging, speculation and arbitrage

题 / Q p. 124　书末 / Key p. 708

**套保抵消已有敞口，投机主动承担方向等风险，套利通过组合交易锁定无风险收益。**

进口商本来就要买外币，用远期锁定成本属于套保。没有付款需求却因看涨外币买入远期属于投机。若能借钱买现货并同时高价远期卖出，交割收入超过偿债和持有成本，就能锁定套利收益。

> 交易目的须结合已有资产负债判断。想靠价差将来回归获利，只要价差可能继续扩大，就还承担风险。

**English**

An importer buying currency forward offsets a payable and hedges. The same trade without an offsetting exposure can be speculation. A financed spot purchase paired with a forward sale above all carrying costs can lock in arbitrage profit. A hoped-for convergence with downside risk is still risky.

### 5.3　50 美元远期多头与看涨多头 / A forward versus a call at $50

题 / Q p. 124　书末 / Key p. 708

**远期必须按 50 买入，看涨期权只赋予以 50 买入的权利，通常要支付权利金。**

设到期价为 S，远期每单位到期给付 S−50，看涨到期给付 max(S−50,0)。S = 40 时前者亏 10，后者放弃行权。S = 60 时两者给付均为 10，但期权还需扣除权利金成本。

> 相同执行价不能保证相同利润。看涨买方用权利金换取下行保护。

**English**

The forward requires purchase and pays S−50. The call allows purchase and pays max(S−50,0) before premium. At 40 the forward loses 10 and the call lapses. At 60 each pays 10, but the call buyer must still account for the premium.

![5.3](figures/5.3.svg)

### 5.4　卖出看涨和买入看跌 / Writing a call versus buying a put

题 / Q p. 124　书末 / Key p. 708

**两者均偏向看跌，但前者收取权利金并承担被动出售义务，后者支付权利金取得出售权。**

忽略资金成本，执行价为 K，卖出看涨利润为 c−max(S−K,0)，买入看跌利润为 max(K−S,0)−p。标的下跌时，空头看涨最多赚 c，看跌买方可随跌幅获益。

> 裸卖看涨在价格大涨时损失理论上无上限，买看跌最多损失 p。两种头寸的保证金压力不同。

**English**

A short call earns premium c and owes delivery if exercised. Its profit is c−max(S−K,0) with potentially unbounded loss. A long put pays p for the right to sell and earns max(K−S,0)−p. Loss is limited to p. Both have bearish exposure but different tails.

### 5.5　卖出 10 万英镑远期的损益 / Short sterling forward

题 / Q p. 124　书末 / Key p. 708

**(a) 赚 1,000 美元，(b) 亏 2,000 美元。**

以美元/英镑报价，空头锁定每英镑收 1.3000 美元。到期与按市场卖出的差额为 100,000×(1.3000−S)。

(a) 100,000×0.0100 = 1,000。(b) 100,000×(−0.0200) = −2,000。

> 英镑升值时卖方按原合同少收美元，所以亏损。若另有英镑应收款，两条腿需合并评估。

**English**

A sale of £100,000 locks in $1.3000 per pound. Profit is 100,000(1.3000−S) in dollars. (a) At 1.2900 the gain is $1,000. (b) At 1.3200 the loss is $2,000. A sterling receivable would move in the opposite direction.

### 5.6　棉花期货空头与报价换算 / Short cotton futures

题 / Q p. 124　书末 / Key p. 708

**(a) 赚 900 美元，(b) 亏 650 美元。**

空头累计期货损益为（开仓价−到期价）×50,000 磅，报价单位是美分。

(a) (50−48.20)×50,000/100 = 900 美元。(b) (50−51.30)×50,000/100 = −650 美元。

> 每变化 1 美分/磅，合约损益变化 500 美元。这里忽略每日结算资金的利息。

**English**

For 50,000 pounds, a one-cent decline gains $500 on the short. (a) (50−48.20)×50,000/100 = $900. (b) (50−51.30)×50,000/100 = −$650. Dividing by 100 converts cents to dollars. This totals daily settlements without interest.

### 5.7　卖出一张执行价 40 的看跌合约 / Writing a $40 put on 100 shares

题 / Q p. 124　书末 / Key p. 708

**若被行权，须按每股 40 美元买入 100 股。最大收益为整张权利金，最大净损失为 4,000 美元减权利金。**

令每股权利金为 p，忽略资金成本。若持至三个月后到期，S 低于 40 时买方行权可获得每股 40−S 的给付，S 达到或超过 40 时通常不行权。到期利润 = 100[p−max(40−S,0)]。若股价为 30，行权产生毛损失 1,000，净利润为 100p−1,000。若跌至零，需付 4,000 买入无价值股份。

> 盈亏平衡价为 40−p。现价 41 只说明当前虚值，无法由此推出权利金或将来不会被行权。

**English**

If assigned, buy 100 shares at $40. At expiry in three months the holder benefits from exercising if S is below $40. With premium p per share, expiration profit is 100[p−max(40−S,0)]. At $30 gross exercise loss is $1,000. At zero maximum net loss is $4,000−100p. Maximum gain is 100p and break-even is $40−p. Today's $41 does not determine the premium.

### 5.8　场外市场和交易所交易的产品 / Trading venues

题 / Q p. 124　书末 / Key p. 708

**按教材常见交易场所，(a) 远期在场外，(b) 期货在交易所，(c) 期权两者都有，(d) 互换通常场外，(e) 奇异期权通常场外。**

交易所预先规定规模、到期和交割等合约条款。场外交易可由客户与交易商协商名义金额、支付日或复杂触发条件，因此定制性强的产品较常见于场外。

> 交易场所与清算方式是两个问题。部分场外合约成交后同样交由中央对手方清算。

**English**

Exchanges specify standardized contracts, while OTC dealers and customers can tailor terms. Typical venues are (a) forwards OTC, (b) futures on exchanges, (c) options both, (d) swaps usually OTC and (e) exotic options usually OTC. Centrally clearing an OTC trade does not make its original execution exchange-traded.

### 5.9　用 5,800 美元买股票还是买看涨 / Stock or calls with $5,800

题 / Q p. 124　书末 / Key p. 709

**可买 200 股，或买覆盖 2,000 股的看涨期权，按每张 100 股为 20 张。两者最大损失均为 5,800 美元，期权更容易全损。**

忽略利息与股息，三个月后股价 S。股票利润 = 200(S−29)，期权利润 = 2,000max(S−30,0)−5,800，分别在 29 和 32.90 盈亏平衡。

S = 40 时股票赚 2,200、期权赚 14,200。S = 25 时股票亏 800、期权亏 5,800。令两式在 S 超过 30 时相等，交点为 33.33 美元左右。

> 两者上涨收益理论上无上限。只有强涨超过约 33.33 时，期权利润才超过股票。仅判断会上涨，无法据此断定期权更优。

**English**

Buy 200 shares or 2,000 call units, usually 20 contracts. Profits are 200(S−29) and 2,000max(S−30,0)−5,800, breaking even at $29 and $32.90. At $40 they gain $2,200 and $14,200. At $25 they lose $800 and $5,800. Both have unlimited upside and maximum loss $5,800. Calls lose the full premium at or below $30 and outperform only above about $33.33.

![5.9](figures/5.9.svg)

### 5.10　用保护性看跌给股票持仓设底线 / Protective puts

题 / Q p. 124　书末 / Key p. 709

**买入四个月后到期、执行价 25 美元、覆盖 5,000 股的看跌期权，按每张 100 股共 50 张。**

期末合计价值为 5,000[S+max(25−S,0)] = 5,000max(S,25)。例如跌到 20，股票值 10 万，期权补 2.5 万，合计仍为 12.5 万美元。涨过 25 则保留股票上涨收益。

> 12.5 万是到期价值下限，净回报仍需扣权利金。若选更低执行价，保费一般更低，自己承担首段下跌。

**English**

Buy four-month $25 puts covering 5,000 shares, or 50 standard contracts. Terminal value is 5,000max(S,25). At $20 the shares are worth $100,000 and the puts add $25,000. Upside remains available. The $125,000 floor is before premium costs.

### 5.11　交易股票期权是否给公司融资 / Does a stock option finance the company?

题 / Q p. 124　书末 / Key p. 709

**普通投资者之间交易的股票期权不会直接为标的公司筹资。**

公司新发股票时从认购者收款。普通股票期权由交易者写出，权利金从买方流向卖方。即使行权需要交付股票，通常也由交易对手提供已有股份。

> 应区分公司自己发行、行权时可能增发股票的认股权证等安排。判断关键是公司是否作为发行人收到现金。

**English**

New stock subscriptions send cash to the issuing company. An ordinary traded option sends premium to the writer and exercise normally transfers existing shares between market participants. No funding reaches the issuer directly. Company-issued warrants that create shares on exercise can differ.

### 5.12　买入看涨的行权点与盈利点 / Call exercise versus profit

题 / Q p. 124　书末 / Key p. 709

**到期股价超过 50 美元即值得行权，超过 52.50 才有净利润。**

忽略资金成本，每股利润 = max(S−50,0)−2.50。S = 51 时行权收回 1，仍净亏 1.50。S = 52.50 时给付正好覆盖权利金，利润为零。

> 行权时权利金已经支付。到期恰等于 50 时行权与否经济结果相同，通常放弃。

**English**

Profit is max(S−50,0)−2.50 ignoring interest. Exercise is valuable above $50 because premium is sunk. At $51 exercise recovers $1 but the trade loses $1.50. Break-even is $52.50 and profit requires a higher price. Exercise at exactly $50 has zero value.

![5.12](figures/5.12.svg)

### 5.13　卖出看跌的行权点与盈利点 / Short put profit

题 / Q p. 125　书末 / Key p. 709

**股价低于 60 美元买方会行权，股价超过 56 美元卖方即有利润。**

每股空头利润 = 4−max(60−S,0)。低于 60 时简化为 S−56，等于 56 刚好持平。达到或超过 60 时卖方保留全部 4 美元。

> 56 至 60 之间买方会行权而卖方仍赚，例如 S = 58 时卖方赚 2。行权由持有人决定。

**English**

The writer earns 4−max(60−S,0). The holder exercises below $60. There the writer earns S−56, breaking even at $56 and making a profit above it. At $58 exercise still leaves $2 profit. At or above $60 the writer retains the full $4 premium.

![5.13](figures/5.13.svg)

### 5.14　四个月后收外币怎样用期权套保 / Hedging a foreign receivable

题 / Q p. 125　书末 / Key p. 709

**买入四个月后到期、金额与应收款相同的外币看跌期权。**

用每单位外币折合多少本币报价，令外币金额 Q、执行汇率 K。到期本币收入 = Q[S+max(K−S,0)] = Qmax(S,K)。外币贬值时按 K 卖出，升值时按市场价卖出。

> 实际最低净收入还要扣权利金。若收款时间或数量不确定，合约与应收款可能不完全匹配。

**English**

Buy a four-month put on the amount Q of foreign currency. Quote S in home currency per foreign unit. Receipts plus the put equal Qmax(S,K), with a floor QK before premium. Currency appreciation still helps. A timing or amount mismatch leaves some exposure.

### 5.15　美国企业六个月后支付 100 万加元 / Hedging a CAD 1m payable

题 / Q p. 125　书末 / Key p. 709

**(a) 买入六个月加元远期，(b) 买入六个月加元看涨期权。**

以美元/加元报价。远期交割率 F 将美元成本固定为 100 万×F。看涨执行价 K 时，美元采购净额为 100 万×[S−max(S−K,0)] = 100 万×min(S,K)，另付权利金。

> 加元升值时两者都提供保护。加元贬值时远期仍须照约买，看涨买方可放弃行权，按较低现汇价购入。

**English**

(a) Buy CAD 1m forward for six months, fixing USD cost at 1m×F. (b) Buy a six-month CAD call. Quoting USD per CAD, the purchase cost after option payoff is 1m×min(S,K) plus premium. The call preserves savings from a weaker Canadian dollar, unlike the binding forward.

### 5.16　拆解日元挂钩 ICON 的本金结构 / Replicating the yen-linked ICON

题 / Q p. 125　书末 / Key p. 709

**持有一张到期付 1,000 美元的普通债券，同时卖出低执行价日元看涨、买入高执行价日元看涨，二者均覆盖 169,000 日元。**

原报价 S 为日元/美元，改用 X = 1/S 美元/日元。总给付为 1,000 − 169,000max(X−1/169,0) + 169,000max(X−1/84.5,0)。

S ≥ 169 时两期权均无给付，得 1,000。84.5 至 169 间只有卖出的看涨有内在价值，得 2,000−169,000/S。S = 84.5 时买入的看涨恰为平值。S ≤ 84.5 时两份看涨的净扣款为 169,000(1/84.5−1/169) = 1,000，故本金归零。

> 高执行价看涨封住进一步损失。若直接在日元/美元报价上套普通看涨，会遗漏倒数关系。

**English**

Let X = 1/S in dollars per yen. Combine a $1,000 zero with a short yen call struck at 1/169 and a long yen call struck at 1/84.5, each on ¥169,000. The payoff is 1,000−169,000max(X−1/169,0)+169,000max(X−1/84.5,0). For S ≥ 169 it is $1,000. In between it is 2,000−169,000/S. At 84.5 the long call is at the money. At or below 84.5 the spread costs $1,000, exhausting the principal.

![5.16](figures/5.16.svg)

### 5.17　英镑欧式期权是否低于无套利下限 / Sterling option lower bounds

题 / Q p. 125　书末 / Key p. 710

**(a) 买 180 天看涨并卖同期限英镑远期。(b) 买 90 天看跌并买同期限英镑远期。若美元融资成本满足下述界限，两组均有套利空间。**

每英镑权利金均为 0.02 美元，设 Gₜ 为美元融资至到期的本息因子。(a) 组合到期给付 = max(S−1.27,0)+1.3018−S，至少 0.0318。借入权利金后最低利润为 0.0318−0.02G₁₈₀。

(b) 给付 = max(1.34−S,0)+S−1.3056，至少 0.0344。最低利润为 0.0344−0.02G₉₀。忽略利息分别至少赚 1.18、1.44 美分。

> 严格锁定正利润要求对应 G 小于 1.59 和 1.72，且忽略交易成本。题目未给美元利率，不能把未扣融资的差价当精确净利润。

**English**

(a) Buy the 180-day call and sell £1 forward. The payoff max(S−1.27,0)+1.3018−S is at least $0.0318. (b) Buy the 90-day put and buy £1 forward. The payoff max(1.34−S,0)+S−1.3056 is at least $0.0344. Subtract the financed $0.02 premium in each case. Minimum gains ignoring interest are 1.18 and 1.44 cents. The minimum gains are strictly positive if dollar accumulation factors are below 1.59 and 1.72 respectively, absent costs.

### 5.18　将五年 3% 固定投资变为浮动收入 / Turning a 3% investment into floating income

题 / Q p. 125　书末 / Key p. 710

**做五年期付固定、收 SOFR 互换，净收入为 SOFR−0.30%。**

表 5.5 以做市商视角报价。客户付固定，采用卖价 3.30%。原资产收 3%，互换付 3.30%、收 SOFR，相加为 3%−3.30%+SOFR。

> 原资产是收入，抵消它需在互换里支付固定。若名义本金、计息周期不匹配，会留下残余风险。

**English**

Receive 3% on the asset, pay the dealer's five-year fixed ask of 3.30% and receive SOFR. Net income is SOFR−0.30%. Matching principal and payment dates is needed to avoid residual exposure.

### 5.19　将五年 5% 固定借款变为浮动成本 / Turning 5% debt into floating debt

题 / Q p. 125　书末 / Key p. 710

**做五年期收固定、付 SOFR 互换，净借款成本为 SOFR+1.74%。**

原债务每年付 5%，客户从做市商收固定利率用买价 3.26%，同时付 SOFR。以支出为正，净成本 = 5%−3.26%+SOFR。

> 不要用 3.28% 中间价。资产题与负债题互换方向相反，因而用到不同报价。

**English**

Pay 5% on the original debt. Receive the dealer's five-year fixed bid of 3.26% and pay SOFR on the swap. Total cost is 5%−3.26%+SOFR = SOFR+1.74%. The fixed receiver uses the bid. The quoted 3.28% midpoint is only a reference.

### 5.20　将浮动加 1% 借款变成三年固定成本 / Fixing floating debt plus 1%

题 / Q p. 125　书末 / Key p. 710

**三年互换收 SOFR、付固定 3.00%，合并后年成本 4.00%。**

原借款成本为 SOFR+1%。为抵消浮动支出，互换收相同浮息，付表 5.5 三年卖价 3.00%。合计为 SOFR+1%−SOFR+3.00% = 4%。

> 1% 信用加点仍然保留。若借款与互换采用不同浮息基准或重置日，净成本未必完全固定。

**English**

Receive SOFR and pay the three-year ask of 3.00%. Combining costs gives SOFR+1%−SOFR+3.00% = 4.00% annually. The borrowing spread remains. Different benchmarks or reset dates would leave basis risk.

### 5.21　农民是否应按预期产量卖期货 / Hedging an uncertain crop

题 / Q p. 125　书末 / Key p. 710

**不宜机械地按预期产量全额做空。应先判断产量与价格的联合风险。**

设产量 Q、现价 S，提前以 F 卖出 h 单位期货，忽略基差，则总收入为 QS+h(F−S) = hF+(Q−h)S。若区域歉收使 Q 低于 h、S 大涨，期货亏损会进一步压低收入。若绝收，甚至没有现货收入对冲追保。

> 可以对较有把握的产量分批套保，并另评估作物保险。若仅个体绝收、市场价格不变，期货也不能赔付产量损失。

**English**

With harvest Q, spot S and a short hedge of h at F, revenue is hF+(Q−h)S absent basis risk. Regional crop failure may raise S precisely when Q is below h. A full expected-output hedge can magnify losses and margin needs. Consider conservative quantities and separate yield insurance. Futures cannot replace a lost crop.

### 5.22　航空公司为何要对冲燃油 / Why an airline may hedge

题 / Q p. 126　书末 / Key p. 710

**即使衍生品赚钱与亏钱的概率各半，降低燃油支出和现金流的波动仍有价值。**

若计划买 Q 单位燃油并以 F 做等量多头，忽略基差，到期实际成本 QS−Q(S−F) = QF。油价上涨时套保收益补贴采购，油价下跌时衍生品亏损伴随更便宜的采购。

> 看采购加对冲的总损益，并评估航班取消、替代油品基差和追保现金。赢亏等概率也不能推出期望收益为零，还取决于幅度。

**English**

A matched long hedge at F reduces purchase cost to QS−Q(S−F) = QF without basis risk. Gains offset expensive fuel and losses accompany cheaper fuel. Budget stability can be valuable even with zero expected derivative profit. Equal win and loss probabilities alone say nothing about magnitudes. Volume, basis and margin risks remain.

### 5.23　微软的亚式篮子看跌为何便宜 / Microsoft's Asian basket put

题 / Q p. 126　书末 / Key p. 710

**跨币种及跨日期先抵消，再对总缺口赔付，通常比每项各自单独保险便宜。**

案例 5.3 中，微软每月把多币种净收入换回美元，所需保护取决于各月、各币种合计的美元收入。令各期各币种的折算缺口为 dᵢ，正权重 wᵢ 包括平均和名义金额。相同支付时点和可比执行条件下，max(Σwᵢdᵢ,0) ≤ Σwᵢmax(dᵢ,0)。例如两个等额缺口 +3、−2，合计保护只付 1，单项保护合计付 3。

> 篮子允许币种互抵，亚式平均允许时间互抵。节省权利金的同时，也放弃某个币种或日期单独亏损时的部分保护。

**English**

Microsoft converts net receipts from multiple currencies into dollars each month, so its annual exposure depends on the combined proceeds. After matching notionals, settlement dates and strikes, max(Σwᵢdᵢ,0) ≤ Σwᵢmax(dᵢ,0) for positive weights and shortfalls dᵢ. Shortfalls +3 and −2 pay 1 together versus 3 separately. Basket and averaging features permit offsets across currencies and dates. Lower premiums buy less protection against individual shortfalls.

### 5.24　油、气、电价格的均值回归 / Energy mean reversion

题 / Q p. 126　书末 / Key p. 711

**高于长期正常水平时倾向回落，低于时倾向回升。书中比较通常是电力最快，石油最慢，天然气居中。**

可把预期价格变化近似写成 κ(θ−S)Δt，θ 表示正常价，κ 越大回复越快。电力短期储存受限，供需紧张造成的尖峰在负荷恢复后常迅速消退。石油较易储运，库存可跨期调节。

> 这是有条件的平均趋势。正常水平会受季节或供给结构影响，均值回归不保证某一天必然回到旧价。

**English**

Expected change can be modeled as κ(θ−S)Δt. Prices tend back toward normal level θ, faster for larger κ. In the chapter's ranking power reverts fastest because transient shortages and limited storage generate short-lived spikes. Storable oil reverts slowest, with gas between. The normal level can shift.

### 5.25　敲出期权观察得越频繁越贵吗 / Knock-out monitoring frequency

题 / Q p. 126　书末 / Key p. 711

**无敲出补偿且新增观察日保留旧观察日时，看涨敲出期权价值只会下降或持平。**

对同一条价格路径，原先已敲出的仍敲出。原先存活的可能在新增日期触碰障碍，从正给付变为零。于是每条路径上的新给付不超过旧给付，折现期望也不超过旧值。

> 关键是比较嵌套观察日。若增加敲出补偿或同时改变障碍，需按新条款重新比较。

**English**

With no rebate and nested monitoring dates, every previously knocked-out path remains knocked out. Some surviving paths may now pay zero. Payoff is therefore weakly lower path by path, as is present value. Changing rebates or replacing the date set can invalidate that comparison.

### 5.26　7 月累计制冷度日看涨 / July cooling degree-day call

题 / Q p. 126　书末 / Key p. 711

**累计 310 个制冷度日，到期给付 30 万美元。**

日均温按最高最低平均为 (68+82)/2 = 75°F。以 65°F 为基准，每日 CDD = max(75−65,0) = 10。7 月 31 天合计 310。给付为 5,000×max(310−250,0) = 300,000 美元。

> 执行门槛针对整月累计值，且只对超出门槛的 60 个度日支付。权利金未给，不能算净利润。

**English**

Daily mean is (68+82)/2 = 75°F. Daily CDD is max(75−65,0) = 10. July totals 31×10 = 310. The monthly call pays $5,000×max(310−250,0) = $300,000 before premium. Apply the strike once to the cumulative index.

### 5.27　5×8 电力合约逐日行权与逐月行权 / Daily versus monthly power exercise

题 / Q p. 126　书末 / Key p. 711

**两者都覆盖 2024 年 5 月每周一至周五的约定低谷 8 小时，即 23:00 至次日 07:00。逐日行权通常更值钱。**

逐日合约可按约提前一天通知，分别决定各合格日期是否按执行价购电。逐月合约则在月初一次决定整月全部约定时段要不要电。若首个日行权决定可使用与月初决定相同的信息，逐日合约既可复制整月全买或全不买，还可随信息变化选择部分日期。

> 相同交割和费用条件下，增加选择权使价值不低于逐月合约。提前通知意味着不能假设每天事后看到全部现货价再决定。

**English**

The May 2024 block covers five weekdays per week and eight off-peak hours, 11 p.m. to 7 a.m. Daily exercise chooses each eligible block with one day's notice. Monthly exercise commits to all or none at the start of the month. If the first daily decision has the same information as the monthly decision, daily rights can copy either monthly choice and adapt later, so they are worth at least as much.

### 5.28　卖出五张无备兑看涨的初始保证金 / Initial margin on five uncovered calls

题 / Q p. 126　书末 / Key p. 711

**按第 114 页规则，总保证金为 5,950 美元，其中 1,750 可用收到的权利金，另需 4,200 美元。**

每股虚值额为 max(60−57,0) = 3，共 500 股。算法一为 500×(3.50+0.20×57−3) = 5,950。算法二为 500×(3.50+0.10×57) = 4,600。两者取较大者。

> 题问保证金总额，另筹现金才扣收到的 500×3.50。若另有股票形成备兑头寸，不能照用裸卖规则。

**English**

Under the chapter's formula the calls are $3 out of the money. Take the larger of 500(3.50+0.20×57−3) = $5,950 and 500(3.50+0.10×57) = $4,600. Required margin is $5,950. Premium received is $1,750, so $4,200 in additional collateral is needed.

### 5.29　卖空股票的保证金与追保价 / Short-stock margin

题 / Q p. 126　书末 / Key p. 711　· 口径核对 / Check

**初始另缴 15,000 美元，账户合计 40,000。追保临界价约 61.5385 美元，按美分报价首个触发价为 61.54。**

卖空所得 500×50 = 25,000 美元留在账户。初始要求为 1.60×25,000 = 40,000，故另缴 15,000。忽略利息和股息，追保条件为 40,000 低于 1.30×500×S，解得 S 超过 40,000/650 ≈ 61.53846。

> 空头价格上涨时风险增加。不能把 160% 全部看成客户另缴款。书末写成“超过 61.54”，这里要保留未舍入的临界价。报价 61.54 时维持要求已达 40,001 美元，差 1 美元。

**English**

Short-sale proceeds of $25,000 remain on deposit. Total required is 1.60×25,000 = $40,000, so post $15,000 extra. A call occurs when 1.30×500S exceeds $40,000, or S exceeds 40,000/650 ≈ 61.53846. The answer key rounds the boundary before comparing. At $61.54 required funds already reach $40,001, a $1 shortfall. This is the first triggering cent price. Ignore dividends and interest.

### 5.30　清算会员与期货客户的保证金差异 / Clearing member versus customer margin

题 / Q p. 126　书末 / Key p. 711

**按本章的简化规则，清算所对会员要求持续达到同一保证金标准，客户通常有初始和较低维持两条线。**

客户开户先缴足初始额，亏损后若余额低于维持额，通常追缴至初始额。会员层按书中设定初始额等于维持额，每日结算后需保持足额。

> 若初始 3,000、维持 2,000，客户余额 2,500 通常尚未触发追保。会员若需始终维持 3,000 则须补 500。

**English**

In the chapter's simplified treatment the clearing house keeps member initial and maintenance levels equal after settlement. A broker's customer may fall below initial margin but must restore it when below maintenance. At 2,500 against levels of 3,000 and 2,000 the customer need not top up, while a member held to 3,000 needs 500.

### 5.31　小麦期货空头何时追保、何时可以提款 / Wheat futures margin thresholds

题 / Q p. 126　独立解答 / Further

**价格上涨超过 20 美分/蒲式耳，即超过 270 美分时追保。降至 220 美分或以下时可取出至少 1,500 美元。**

设 F 为当前期货价，单位美分。未发生此前划款时余额 B = 3,000 + 5,000(250−F)/100。令 B = 2,000 得 F = 270，继续上涨才跌破维持线。

提款 1,500 后要余下初始额 3,000，所以 B 至少 4,500，须累计赚 1,500，即价格跌 30 美分。

> 每美分对应 50 美元损益。若中途已经补过或提过款，须用最新账户余额重新判断。

**English**

With F in cents per bushel and no prior transfers, balance is $3,000 + 50(250−F). It falls below $2,000 when F exceeds 270 cents, a rise of more than 20 cents. Withdrawing $1,500 while leaving initial margin requires at least $4,500, reached at 220 cents or lower, a fall of at least 30 cents.

### 5.32　融资买股的自有资金与追保临界价 / Buying stock on margin

题 / Q p. 126　独立解答 / Further

**初始自付 2,400 美元，借入 1,600。股价低于约 11.4286 美元时追保，按美分报价为 11.42 或以下。**

股价 20、数量 200，总市值 4,000。按 60% 初始比例自付 0.6×4,000。忽略借款利息，价格为 S 时权益为 200S−1,600。令权益/市值 = (200S−1,600)/(200S) = 0.30，解得 S = 1,600/140。

> 维持比例的分母是当前市值，不能用初始 4,000。股价越低，固定借款对权益的挤压越大。

**English**

Initial cash is 60%×200×$20 = $2,400, leaving a $1,600 loan. Ignoring interest, solve (200S−1,600)/(200S) = 30% to obtain S = $11.42857. A lower price triggers a call, first $11.42 at penny increments. Maintenance uses current market value.

### 5.33　相同本金下什么时候看涨比股票更赚 / When do calls beat stock?

题 / Q p. 126　独立解答 / Further

**到期股价超过 100 美元时看涨组合严格胜出，100 时两者均赚 600 美元。**

股票利润为 100(S−94)，看涨利润为 2,000max(S−95,0)−9,400。S ≤ 95 时期权全损，股票除跌至零外均较好。S 高于 95 时令两者相等，2,000(S−95) = 100S，解得 S = 100。

股票盈亏平衡点为 94，期权为 95+4.70 = 99.70。即使涨到 98，股票赚 400，期权仍亏 3,400。

> 若只预期温和上涨，股票对涨幅的要求较低。若愿意承担三个月内本金全损的可能以换取大涨时的杠杆，看涨才符合该偏好。

**English**

Profits are 100(S−94) and 2,000max(S−95,0)−9,400. Calls lose everything at or below $95. Above $95 solve 2,000(S−95) = 100S for $100. Both then earn $600. Calls outperform strictly above $100, though their own break-even is $99.70. Shares better suit a modest rise. Calls offer greater upside only at a higher risk of total loss.

![5.33](figures/5.33.svg)

### 5.34　石油挂钩债券的封顶给付 / Capped oil-linked bond

题 / Q p. 127　独立解答 / Further

**复制组合为一张到期付 1,000 美元的零息债，另买入执行价 25、卖出执行价 40 的原油看涨，各对应 170 桶。**

总给付 = 1,000 + 170[max(S−25,0)−max(S−40,0)]。当 S ≤ 25 时只收 1,000。25 至 40 之间每涨 1 美元多收 170。S ≥ 40 时价差固定为 15，给付为 1,000+170×15 = 3,550。

> 2,550 是额外收益上限。卖出的高执行价看涨抵消 40 以上的进一步上涨，债券本金仍由发行人信用支持。

**English**

Hold a zero paying $1,000 and a call spread on 170 barrels, long at $25 and short at $40. Payoff is 1,000+170[max(S−25,0)−max(S−40,0)]. It is $1,000 up to $25, rises $170 per dollar up to $40 and then stays at $3,550. The $2,550 cap applies only to the supplement.

![5.34](figures/5.34.svg)

### 5.35　黄金远期高于持有成本的套利 / Cash-and-carry gold arbitrage

题 / Q p. 127　独立解答 / Further

**按一年借款到期付 5% 利息，每盎司锁定一年后利润 125 美元。**

今日借 1,500 美元买入 1 盎司黄金，同时签一年远期，以 1,700 卖出。无仓储费、无持有收入。到期交金收款，偿还 1,500×1.05 = 1,575，净剩 125，与届时现货价无关。

> 题目未指定连续复利。若 5% 采用连续复利，偿款 1,500×exp(0.05) ≈ 1,576.91，利润约 123.09。关键是用同一融资口径比较远期和持有成本。

**English**

Borrow $1,500 to buy one ounce and sell it forward for $1,700. Deliver in one year and repay $1,500×1.05 = $1,575, locking in $125 with annual compounding and no storage cost or income. If 5% is continuously compounded, repayment is 1,500exp(0.05) and profit is about $123.09.

### 5.36　浮动减 0.5% 的资产换成固定收入 / Fixing a floating asset below SOFR

题 / Q p. 127　独立解答 / Further

**(a) 三年 2.47%，(b) 五年 2.76%，(c) 十年 2.98%。**

原投资收 SOFR−0.50%。互换付 SOFR、收固定，采用表 5.5 做市商买价。浮动部分抵消后各期限为 2.97%−0.50% = 2.47%，3.26%−0.50% = 2.76%，3.48%−0.50% = 2.98%。

> 三个期限是三种备选转换。固定端收取方使用 bid，前提是浮动指标、名义金额与结息日均匹配。

**English**

Pay SOFR and receive the fixed dealer bid. Combined with SOFR−0.50%, the result is the bid less 0.50%. (a) Three years gives 2.97−0.50 = 2.47%. (b) Five gives 3.26−0.50 = 2.76%. (c) Ten gives 3.48−0.50 = 2.98%. Match floating terms on both legs.

### 5.37　买入远期加买入看跌等于什么 / A long forward plus a long put

题 / Q p. 127　独立解答 / Further

**等价于一份同标的、同到期日、同执行价 K 的欧式看涨多头。**

到期相加为 S−K + max(K−S,0)。若 S 低于 K，看跌收益抵消远期损失，合计为零。若 S ≥ K，看跌失效，剩 S−K。两段合为 max(S−K,0)。

> 这是到期给付恒等式。若 K 偏离当前公平远期价，已有远期价值不为零，比较初始成本时也要计入。

**English**

The sum S−K+max(K−S,0) equals max(S−K,0), a European call with the same underlying, strike and maturity. Below K the put cancels the forward loss. Above K only the forward pays. An off-market forward's current value must be included when comparing prices.

### 5.38　估算 P&G 的 5/30 结构互换利率 / P&G's 5/30 leveraged swap

题 / Q p. 127　独立解答 / Further　· 口径核对 / Check

**按剩余约 30 年、半年复利估算，含结构利差的各期 P&G 支付年率约为 (a) 5.75%，(b) 35.39%。首期利差依约为零。**

以面值 100、票息 6.25% 的债券估价。令 r 为平坦国债收益率，i = r/2，P = 3.125[1−(1+i)⁻⁶⁰]/i + 100(1+i)⁻⁶⁰。额外年利差小数 s = max(98.5×r/0.0578−P,0)/100，支付年率 = CP−0.75%+s。

(a) r = 6% 时 P ≈ 103.459，前项 102.249 较低，s = 0，付 6.50%−0.75% = 5.75%。

(b) r = 7% 时 P ≈ 90.646，前项 119.291，s ≈ 28.6449%，付 7.50%−0.75%+28.6449% ≈ 35.3949%。

> 案例首期若套两组 CP 则分别付 5.75%、6.75%。之后扣掉收到的 5.30%，互换净付约 0.45%、30.09%。案例债券实际剩余年限随定价日缩短，故 60 期为估算。

**English**

Approximate the 6.25% Treasury by 60 semiannual periods. With i = r/2 its price is P = 3.125[1−(1+i)⁻⁶⁰]/i + 100(1+i)⁻⁶⁰. Add max(98.5r/0.0578−P,0)/100 to CP−0.75%.

(a) At 6%, 102.249 is below P = 103.459, so pay 5.75%. (b) At 7%, 119.291 less 90.646 adds 28.6449 percentage points, giving 35.3949%. Subtract the 5.30% receipt for net rates of 0.45% and 30.09%. The initial payment excludes the spread and would be 5.75% or 6.75%. Actual remaining maturity can alter estimates.

## 06　场外衍生品市场 / The OTC Derivatives Market

### 6.1　ISDA 双边安排与 CCP 清算 / Bilateral ISDA terms versus a CCP

题 / Q p. 143　书末 / Key p. 712

**双边交易中 A 和 B 互为对手方。中央清算由 CCP 介入，直接清算会员分别与 CCP 建立相反合约。**

在双边模式下，ISDA 主协议规定违约和终止处理，信用支持附件 CSA 约定抵押。A 仍要评估 B 的信用及净敞口。若 CCP 接受交易，则 A 对 CCP、CCP 对 B 各有一份合约，原市场风险方向可以保持。

> ISDA 是合同框架，CCP 是清算机构。清算改变信用风险集中在哪里，不能消除市场风险或所有违约风险。

**English**

Under bilateral clearing, A and B remain exposed to each other. The master agreement governs closeout and a CSA governs collateral. A CCP interposes itself through offsetting trades with clearing members. This changes the counterparty and netting set while leaving the underlying market position intact.

### 6.2　危机后的两类衍生品清算要求 / Two post-crisis clearing reforms

题 / Q p. 143　书末 / Key p. 712

**(a) 适用范围内的标准化合约实行中央清算，(b) 适用的未集中清算交易要求交换变动和初始保证金。**

按 §6.3 的历史框架，双方为金融机构，或一方为金融机构、另一方为具有系统重要性的非金融企业时，适用下列规则。标准利率互换、信用指数互换等经 CCP 清算，以减少交易商之间的直接信用敞口。双边交易中，变动保证金 VM 补当前市值变化，双方初始保证金 IM 由第三方分别隔离保管，用于覆盖违约至替换交易间可能增加的敞口。

书中双边 IM 的模型口径为压力条件下 10 日、99% 置信水平的潜在敞口增量。

> 不能将书中的概括套用到所有公司和合约。题目描述的是指定交易及对手方范围，双边 10 日参数也不能直接当作 CCP 的保证金参数。

**English**

The chapter covers trades between financial institutions or between one and a systemically important nonfinancial firm. (a) Standardized interest rate swaps and credit index swaps go through CCPs, reducing direct dealer exposures. (b) Covered bilateral trades require variation margin for current values. A third party segregates both sides’ initial margins against potential exposure growth through closeout. The chapter's model uses a stressed 10-day 99% exposure measure for bilateral IM. Scope and CCP conventions differ.

### 6.3　降低交易对手风险为何可能增加流动性压力 / Why margin can create liquidity stress

题 / Q p. 143　书末 / Key p. 712

**更多可动用资产被初始保证金和违约基金占用，行情不利时还要迅速追加可接受的抵押品。**

若一个组合虽有远期应收款，今天却要交变动保证金，该应收款未必能及时变现。多家清算机构同时追保时，资金错配尤为明显。若卖券补款又压低价格，可能进一步触发追保。

> 偿付能力充足仍可能缺少当日现金。应核对追保截止时点、未质押资产、折扣和借款到账时点。

**English**

Initial margin and default-fund contributions encumber liquid assets. Variation margin can then be due before offsetting cash arrives. Several simultaneous calls may force asset sales and further calls. Even solvent firms must track eligible collateral, settlement deadlines and funding availability.

### 6.4　抵押品折扣如何计算 / Collateral haircut

题 / Q p. 143　书末 / Key p. 712

**折扣率 h 是把抵押品市价折减为可认可价值时扣去的比例。**

市值 V 的认可价值为 V(1−h)。若 V = 100、h = 10%，可抵 90。反过来，要满足 100 的要求，至少需 100/0.9 ≈ 111.11 的市值，若按分向上取整则为 111.12。

> 折扣为平仓期价格下跌与变现成本留出缓冲。折扣上调即使市价不动也可能触发补仓。

**English**

A haircut h reduces recognized collateral value to V(1−h). A security worth 100 with a 10% haircut covers 90. To cover 100 requires 100/0.90 ≈ 111.11, or 111.12 if rounded up to cents. A larger haircut can create a collateral call even at unchanged market prices.

### 6.5　违约事件和提前终止的区别 / Default event and early termination

题 / Q p. 143　书末 / Key p. 712

**违约事件是约定的触发事实，提前终止是依据合同结束交易并计算结算额的安排。**

未按时付款、未按要求交抵押品或破产等可构成违约事件。按书中简化情形，经适用宽限期和程序后，守约方可终止同一主协议下的相关未结交易，重估后按净额结算。

> 出现触发事实不等于所有合约立即自动平仓。需分别看通知、补救期、自动终止条款及可能的处置暂停。

**English**

Nonpayment, missing collateral or bankruptcy can constitute contractual default events. After applicable notice and cure procedures, the nondefaulting party may close the covered trades and value the net settlement. A trigger is distinct from exercising the remedy. Automatic termination clauses or stays can change timing.

### 6.6　图 6.3 中把 A 欠 B 的 50 移至 CCP / Moving 50 of A's obligation to the CCP

题 / Q p. 143　书末 / Key p. 712

**(a) 含 CCP 的平均正敞口从 110 降到 86.67。(b) 不含 CCP 的平均值从 70 降到 53.33。**

由图右侧，双边 A→B 的 100 减为 50，A→C 仍为 90，C→B 仍为 20。双边正敞口按 A、B、C 排为 (0,70,90)。

原 CCP 净头寸为 (+120,−20,−100)。将 50 从 A 付至 B 改由 CCP 清算后为 (+70,+30,−100)。逐户只取正数，得 (70,30,0)。

(a) 合计敞口 (70,100,90)，均值 260/3。(b) 只看双边则均值 160/3。

> B 原来欠 CCP 20，转入应收 50 后净应收 30。不能把 50 全部当新增 CCP 正敞口，也不能把对 CCP 的负值冲抵其他对手的正值。

**English**

Bilateral claims become (0,70,90) for A, B, C. Signed CCP values (+120,−20,−100) change by (−50,+50,0) to (+70,+30,−100). Count only positive claims per netting set. (a) Including CCP gives (70,100,90) and average 260/3 = 86.67 versus 110. (b) Excluding CCP gives 160/3 = 53.33 versus 70. B's prior 20 payable offsets part of the new 50 receivable.

### 6.7　加入 CCP 后还承担哪些信用风险 / Credit risk of CCP membership

题 / Q p. 143　书末 / Key p. 712

**一是 CCP 自身不履约，二是其他会员违约导致共同分摊的损失。**

若 CCP 违约，会员对它的正市值债权或应返资产可能受损。若另一会员违约，平仓损失先由其保证金和违约基金份额抵补。若仍有不足，按具体清偿顺序，守约会员的基金份额也可能被动用，甚至被要求追加。

> 即使本机构从未直接与违约会员交易，也可能因共同违约基金承受损失。应评估集中度和额外缴款上限。

**English**

A CCP default can impair positive claims and delay or prevent the return of posted collateral. Another member's default can also matter if its margin and fund contribution fail to cover closeout losses. Mutualized resources or additional assessments may then hit surviving members, even without a direct trade with the defaulter.

### 6.8　净额结算如何同时影响抵押与终止结算 / Netting during the trade and at closeout

题 / Q p. 143　书末 / Key p. 712

**有效净额集把相反市值合并。存续期按净市值计算变动保证金，组合风险抵消还可能减少初始保证金。终止时按净额结算。**

从 A 看，两笔与 B 的交易分别为 +100、−80。忽略门槛和交易成本，净值 +20，按足额 VM 需由 B 交 20。若未交就违约，则按净应收 20 申报。若已收到可全额使用的 20 抵押品且价格不变，未覆盖金额为零。

> 抵押品在终止时要计入，不能既保留 20 又重复申报 20。不同法律实体或无可执行净额安排的交易不能任意互抵。

**English**

For two enforceably netted trades worth +100 and −80 to A, current VM is 20 absent thresholds. Risk offsets may also lower portfolio initial margin. At immediate closeout A has a net claim of 20 before collateral. If A already holds 20 of usable collateral and prices are unchanged, unsecured exposure is zero. Avoid double counting collateral or netting across unrelated agreements.

### 6.9　什么是抵押品再使用 / Rehypothecation

题 / Q p. 143　书末 / Key p. 712

**在合同允许时，B 将 A 交给自己的抵押品再交给 C，满足 B 自己的担保要求。**

同一笔证券形成 A→B→C 的抵押链，减少 B 另找证券融资的需要。若 B 遇到困难，A 向 B 索回时，资产可能已在 C 手中，返还取决于再取回或替换的能力。

> 允许再使用和在独立账户隔离保管的流动性效果不同。风险管理要追踪资产是否能按时返还。

**English**

Where permitted, B reuses collateral posted by A to secure B's own obligations to C. The chain reduces B's funding needs, but if B fails, A may struggle to recover assets held further down the chain. Segregation changes that trade-off.

### 6.10　为什么 CCP 的业务比较容易监管 / Why CCP supervision may be simpler

题 / Q p. 143　书末 / Key p. 712

**相对综合银行，CCP 业务范围集中、头寸和风险控制流程较标准化。**

中央清算在双方履约时通常持有配对合约。按 §6.5，监管重点是会员准入、交易估值、初始保证金和违约基金缴款的确定，还要关注集中度和违约处置。银行还涉及信贷承销、期限转换、存款稳定性和多条交易业务。

> 较易界定监管对象并不表示失败后果较轻。清算集中可能使单个 CCP 成为共同依赖点。

**English**

A CCP normally holds matched contracts while members perform. Supervisors can focus on member admission, trade valuation, initial margin and default fund contributions, as well as concentration and closeout. A universal bank also underwrites loans, transforms maturities and runs many businesses. Simpler scope does not mean smaller systemic consequences.

### 6.11　提前终止时守约方如何估计索赔额 / Closeout amount for the nondefaulting party

题 / Q p. 143　书末 / Key p. 712

**按 §6.2.5 的替换成本简化法，以守约方视角逐笔中间价加半个买卖价差，之后净额结算并处理抵押品。**

例如买价 18、卖价 22，中间价 20、半价差 2。交易若对守约方价值 +20，替换需按 22 买入。相反方向价值 −20 时，调整后为 −18。两种调整都向守约方有利，补偿替换交易成本。

> 终止净额若仍为负，守约方也可能需要支付。具体合同的估值条款可能比本题例子更复杂。

**English**

Under the chapter's replacement-cost illustration, adjust each signed mid-value upward by half the spread. A bid of 18 and ask of 22 mean a half-spread of 2. A +20 value becomes +22 and a −20 value becomes −18. Net the adjusted trades and account for collateral. A negative net balance can still be payable.

### 6.12　新规则为什么可能同时增加和减少抵押需求 / Offsetting effects on collateral

题 / Q p. 143　独立解答 / Further

**保证金覆盖扩大、净额集割裂会增加占用，集中在同一 CCP 的多边净额结算又可能减少占用。**

增加的一边包括以往只交 VM 的交易又要交 IM、双边 IM 隔离限制再使用、不同 CCP 与双边组合间的相反敞口无法净额。违约基金还额外占用资源。

减少的一边如 A 对 B 应收 100、对 C 应付 90。若同属一个 CCP 的同一合格净额集，A 对 CCP 仅净应收 10。组合抵消也可能降低模型 IM。

> 应按实际清算分布分别比较 VM、IM 和违约基金，不能只凭“集中清算”判断净效果。第 6 章报告的总体方向是保证金需求上升。

**English**

More initial margin, segregated bilateral IM and split netting sets increase collateral needs. Default funds tie up additional resources. Conversely, a 100 receivable from B and a 90 payable to C can become a 10 net claim through one eligible CCP set. Portfolio offsets can also reduce IM. Compare each component separately. The chapter reports an overall increase.

### 6.13　A 对 C 新增 140 双边应收的影响 / A new bilateral claim of 140 for A on C

题 / Q p. 143　独立解答 / Further

**按图 6.3 右侧，含 CCP 的三方敞口为 (170,120,0)，平均 96.67。不含 CCP 为 (50,120,0)，平均 56.67。**

原双边 A 欠 C 90，新增 A 应收 140 在同一净额集抵消后，变成 C 欠 A 50。A 的双边正敞口从 0 到 50，C 从 90 到 0，B 仍为 120。平均从 70 降至 170/3。

CCP 正敞口仍为 (120,0,0)，加入后平均从 110 降至 290/3。两口径的总敞口均减少 40。

> 新增交易可降低组合正敞口。若误把原来 CCP 内 A 与 C 的交易也参与抵消，就改变了题设清算安排。

**English**

In the right panel, A previously owed C 90 bilaterally. Netting the new 140 claim leaves A owed 50 and removes C's 90 claim. B retains 120. Excluding CCP gives (50,120,0), averaging 56.67 versus 70. Add unchanged positive CCP claims (120,0,0) for (170,120,0), averaging 96.67 versus 110. Total exposure falls by 40 under either measure. Keep centrally cleared trades separate.

## 07　证券化与全球金融危机 / Securitization and the Global Financial Crisis

### 7.1　为什么房贷发起人缺少核验动机 / Why originators skipped checks

题 / Q p. 160　书末 / Key p. 713

**贷款可迅速出售，核实收入等信息的成本由发起人承担，而未来损失较多地转给他人。**

按书中危机前的简化案例，后续证券化主要关注 FICO 信用分和贷款价值比 LTV。若收入和就业核验不影响转售价，按放贷笔数或规模收取费用的机构就缺少严格核验的财务激励。房价上涨又使抵押物看似足够。

> 分析激励应追问谁收发起费、谁承担信用损失、哪些资料传给最终买家。该机制不能推成所有证券化贷款均未核验。

**English**

In the chapter's pre-crisis example, securitization emphasized FICO scores and loan-to-value ratios. Verification cost the originator money but often added little to the sale price. Volume fees, risk transfer and apparently ample collateral weakened incentives to check income or employment. This does not characterize every securitized loan.

### 7.2　房价上涨为什么被称为泡沫 / Why a housing bubble?

题 / Q p. 160　书末 / Key p. 713

**放宽信贷和预期继续涨价带来难以持续的额外需求，使价格越涨越依赖进一步借贷和再融资。**

原本不符合条件的人凭低初始利率等进入市场，房价上涨令抵押品显得更安全，放贷进一步扩大。等利率重置、融资收紧或房价停涨，部分借款人无法靠再融资维持还款，止赎增加供给，价格与信用质量相互拖累。

> 价格上涨本身不能证明泡沫。关键是需求是否依赖不断升值，而非收入和长期偿付能力。

**English**

Easier mortgages and low introductory rates brought in buyers who could not sustain payments without refinancing. Rising collateral values encouraged still more lending. Once refinancing tightened or appreciation stopped, defaults and foreclosures increased supply. A bubble arises when demand depends on further appreciation. Price growth alone is insufficient evidence.

### 7.3　按表 7.1 重算 5% 与 12% 底层损失 / Two loss scenarios in Table 7.1

题 / Q p. 160　书末 / Key p. 713

**依次列 ABS 夹层、CDO 权益、CDO 夹层、CDO 优先层损失率。(a) 5% 时为 (0,0,0,0)。(b) 12% 时为 (35%,100%,100%,13.33%)。**

设各底层池均损失 L。第一层 ABS 权益吸收最初 5%，夹层损失率 m = min[1,max(0,(L−5%)/20%)]。这也是第二层 CDO 的资产损失率。

(a) 5% 全被 ABS 权益层吸收，m = 0。(b) 12% 时 m = 7/20 = 35%。第二层先耗尽 5% 权益与 20% 夹层，余 10% 由宽 75% 的优先层承担，损失率 10/75。

> 每穿过一层，分母都改为该档自己的本金。底层亏损 5% 时第一层权益已全损，表列四项仍可全为零。

**English**

ABS mezzanine loss m = min[1,max(0,(L−5%)/20%)] becomes the CDO pool loss. (a) At L = 5% the original equity is exhausted, yet m and all three CDO losses are zero. (b) At L = 12%, m = 7/20 = 35%. CDO equity and mezzanine each lose 100%. The senior loss is (35−5−20)/75 = 13.33%. Each tranche uses its own principal as denominator.

### 7.4　同评级结构分层和公司债为何风险不同 / Equal ratings, different loss shapes

题 / Q p. 161　书末 / Key p. 713

**评级相同不保证损失分布、极端损失或对共同冲击的敏感度相同。**

若夹层只覆盖资产池损失率 5% 至 7%，底层损失率从 5% 升至 7% 就使该层从无损变为全损。普通公司债发生违约后还可能有部分回收。结构化分层尤其受底层违约相关性影响。

> 应另看起损点、耗尽点、回收率和联合压力情景。只比较评级会遗漏一旦受损可能损失多少。

**English**

As the pool loss rate rises from 5% to 7%, a thin tranche covering just that interval goes from intact to wiped out. An ordinary corporate bond can retain recovery value after default. The same rating need not capture loss severity, correlation sensitivity or tail shape. Check attachment and exhaustion points.

### 7.5　ABS 与 ABS CDO 的底层资产 / ABS versus ABS CDO

题 / Q p. 161　书末 / Key p. 713

**(a) ABS 通常将原始资产池分层。(b) ABS CDO 再把多笔 ABS 中选出的分层作为资产池重新分层。**

第一层的资产可包括房贷、贷款或其他应收款。第二层例如收集多个 ABS 的 BBB 夹层，先承受各原始池在夹层区间内的损失，然后按 CDO 自己的顺序分配损失。

> 第二层面对的是已经截断和放大的分层损失。估值时不能直接把原始平均房贷损失率当作 CDO 的资产损失率。

**English**

(a) An ABS allocates cash flows from a pool such as mortgages or receivables to tranches. (b) An ABS CDO pools selected ABS tranches, often BBB mezzanine slices, and tranches them again. Calculate losses through both waterfalls. Raw mortgage losses cannot be applied directly to the CDO.

### 7.6　市场如何低估 ABS CDO 风险 / Why ABS CDO risk was underestimated

题 / Q p. 161　书末 / Key p. 713

**主要误差是低估共同违约、忽略薄夹层的非线性，以及把相同评级误当作相同风险分布。**

许多房贷池共同依赖房价和再融资条件。压力时多个池可能同时跨越夹层起损点。按图 7.4，底层各亏 15%，原 ABS 夹层损失 (15−5)/20 = 50%，第二层优先档损失 (50−25)/75 ≈ 33.33%，而第一层优先档尚无本金损失。

> 多买几只名称不同的 ABS 未必能分散共同房价因素。要进行穿透式情景分析。

**English**

Shared housing and refinancing shocks made defaults cluster. Thin underlying tranches then suffered large simultaneous losses. At a common 15% mortgage loss, ABS mezzanine loses 50% and CDO senior loses (50−25)/75 = 33.33%, while original ABS senior has no principal loss. Similar ratings and different pool names concealed shared tail risk.

### 7.7　证券化中的代理成本 / Agency costs

题 / Q p. 161　书末 / Key p. 713

**代理成本来自决策者与承担后果者利益不一致，包括行为造成的价值损失和为防止偏离付出的监督成本。**

例如发起人按放贷规模收费，投资者承担多年信用风险。放松审查能提高当期业务量，却可能增加投资者日后的损失。估价人为争取后续业务高估房价，评级机构受发行人付费影响，也会产生类似冲突。独立核验、审计与激励约束同样耗费资源。

> 正常发生的信用损失不全是代理成本。应比较利益一致、信息充分时本可避免的损失及治理代价。

**English**

Agency costs arise when parties’ incentives diverge. Originators paid on volume can loosen checks while investors bear long-run defaults. Appraisers seeking repeat business and issuer-paid rating agencies may face similar conflicts. Agency costs include the resulting avoidable value loss and resources spent monitoring or aligning incentives. Ordinary credit losses that would occur even with aligned interests should not all be labeled agency costs.

### 7.8　证券化的现金流瀑布 / Cash-flow waterfall

题 / Q p. 161　书末 / Key p. 713

**瀑布规定各档收取利息、本金及吸收损失的顺序。简化情形下现金先付高顺位，损失先由低顺位承担。**

按图 7.3，利息先满足优先档未偿本金的约定收益，余款再给夹层，最后归权益。本金也先偿优先，再偿夹层和权益。若资产本金不足，则权益先受损，耗尽后轮到夹层，最后才是优先档。

> 利息与本金通常分开分配。真实合同还可能有费用、覆盖测试和触发后现金改道规则。

**English**

Under Figure 7.3, interest first meets senior coupons on outstanding principal, then mezzanine coupons, with the residual to equity. Principal is repaid in the same priority order. Principal losses work backward, reaching equity first. Separate interest and principal rules or triggers can modify actual distributions.

### 7.9　为什么再证券化 ABS 的夹层 / Why re-securitize mezzanine tranches?

题 / Q p. 161　书末 / Key p. 713

**夹层较难出售，将其重新打包可创造更多满足部分投资者评级要求的优先证券。**

按图 7.4，把多只 ABS 各占 20% 的夹层集中，再分为 75% 优先、20% 夹层、5% 权益。若两层优先均获 AAA，原资产对应的 AAA 本金比例为 75% + 20%×75% = 90%。

> 这解释了销售动机。再分层重排损失承担顺序，未减少原始贷款池在给定情景下的总损失。

**English**

Hard-to-place ABS mezzanine slices are pooled and split into new senior, mezzanine and equity claims. In Figure 7.4, if both senior tiers receive AAA, AAA principal is 75% + 20%×75% = 90% of original assets. More senior securities may find buyers, but slicing cannot eliminate the underlying losses.

### 7.10　如何从地区数据识别房贷标准放松 / Evidence of relaxed mortgage standards

题 / Q p. 161　书末 / Key p. 714　· 口径核对 / Check

**Mian 与 Sufi 先用 1996 年的房贷拒绝率界定过去较难获得贷款的邮编地区，再比较以后各地的房贷发放增速。**

按题目与书末的 2000–2006 年口径，原先高拒贷地区的新发房贷增长尤为快。若以往受约束客群突然更容易取得贷款，这与信贷供给门槛放松相符。第 147 页正文把观察期延伸到 2007 年，还指出这些地区发放量随时间增加，符合逐步放宽标准的解释。

> 关键是按扩张前的信息分组。仅看全国房贷总量上升，无法区分信贷标准放松与普遍需求上升。

**English**

Mian and Sufi first identified ZIP codes with high denial rates in 1996. Over 2000–2006, the question's window, originations grew particularly fast in those previously constrained areas. This pattern supports easier access to credit. National loan growth alone could also reflect stronger demand. Page 147 extends the window to 2007, noting continued growth consistent with a gradual relaxation of standards.

### 7.11　什么是夹层 / Mezzanine tranche

题 / Q p. 161　书末 / Key p. 714

**夹层在受偿顺序上低于优先层、高于权益层。损失先越过权益层，后穿过夹层才到优先层。**

图 7.4 中权益层占 5%，夹层占 20%，故夹层起损点为 5%，耗尽点为 25%。若底层损失 9%，夹层承担 4 个资产池百分点，相对于本档本金损失 4/20 = 20%。

> 夹层是一种受偿顺位。不同结构的夹层宽度、起损点和评级都可能不同。

**English**

It ranks below senior but above equity for payments. In Figure 7.4 it absorbs pool losses from 5% to 25%. At 9% pool loss the tranche loses (9−5)/20 = 20% of its own principal. Mezzanine identifies payment rank. Thickness and rating may vary.

### 7.12　违约相关性上升如何改变各档风险 / Higher default correlation

题 / Q p. 161　书末 / Key p. 714

**保持单笔违约率及回收假设不变，在书中共同冲击框架下，(a) 权益层预期损失通常下降，(b) 优先层尾部损失风险上升。**

设池损失率为 L，权益厚度为 e，优先层在 a 处起损。两档损失占池本金的比例分别是 min(L,e) 和 max(L−a,0)。若违约更集中使 L 的分布在均值不变下向两端扩散，前者有上限，期望损失不升，后者只承担超过 a 的损失，期望损失不降。

若违约完全同步、各笔违约率相同且零回收，所有档要么全损，要么无损，各自预期损失率收敛到共同违约概率。

> 书中“权益风险下降”要明确指标。期望损失降低并不保证方差或所有尾部概率都降低。

**English**

Assume fixed default probabilities and recoveries, with clustering causing a mean-preserving spread of pool loss L. (a) Equity loss min(L,e), capped at equity thickness e, is concave, so expected loss cannot rise. (b) Senior loss max(L−a,0) above attachment a is convex, so expected loss cannot fall. Under identical perfectly synchronized defaults and zero recovery, every tranche loses all or nothing. Lower equity expected loss need not mean lower variance.

### 7.13　年度奖金如何鼓励短期行为 / Short horizons in annual bonuses

题 / Q p. 161　书末 / Key p. 714

**若今年获利立刻计奖，而未来损失不追索，员工会偏向收益前置、风险后置的交易。**

例如当年持续收取小额保费，未来承担少数巨额赔付。年度利润好看时员工已领取奖金，日后尾部损失却落到股东或继任团队。即使长期风险调整回报很差，个人仍可能获利。

> 递延奖金、按风险资本扣费、多年绩效考核和追回安排，可使报酬与风险兑现期更一致。

**English**

A trader may book recurring premium income now while rare losses emerge years later. An immediate annual award can be retained even when the bank ultimately loses, making a poor long-run trade personally attractive. Deferral, risk charges, multiyear evaluation and clawbacks align rewards with risk realization.

### 7.14　两层都改为 70%、20%、10% 后重算表 7.1 / Rebuilding Table 7.1 with 70/20/10 at both levels

题 / Q p. 161　独立解答 / Further

**按底层损失 10%、15%、20%、25% 排列，CDO 优先层损失率分别变为 0%、0%、28.57%、64.29%。**

两层的权益、夹层、优先本金均为 10、20、70。以百分数 L 表示底层损失，第一层夹层损失百分数 m = min(100,max(0,100×(L−10)/20))。第二层先用 10 承担 m，再用 20，最后用 70。

列序为 ABS 夹层、CDO 权益、CDO 夹层、CDO 优先，均为各档损失百分数。

底层 10% → (0,0,0,0)。底层 15% → (25,100,75,0)。底层 20% → (50,100,100,28.57)。底层 25% → (75,100,100,64.29)。

> 第二层优先档要在 m 超过 30% 才开始损失，即原始池损失超过 10% + 20%×30% = 16%。核验最后一行，(75−30)/70 = 64.29%。

**English**

Use losses in percentage units. ABS mezzanine loss m = min(100,max(0,100(L−10)/20)). Allocate m to CDO tranches of widths 10, 20 and 70 in that order.

Rows give ABS mezzanine, CDO equity, CDO mezzanine and CDO senior losses as percentages of their own principal. L = 10 gives (0,0,0,0). L = 15 gives (25,100,75,0). L = 20 gives (50,100,100,28.57). L = 25 gives (75,100,100,64.29). The CDO senior starts losing above 10%+20%×30% = 16% underlying loss.

### 7.15　只缩窄第一层 ABS 夹层，损失如何变化 / Narrowing only the ABS mezzanine layer

题 / Q p. 161　独立解答 / Further

**夹层以底层损失 15% 为中心变薄。10% 情景的夹层损失下降，15% 保持 50%，20% 情景的损失上升，25% 始终全损。夹层越窄，第二层优先损失在起损至耗尽之间上升越快。**

用百分数作单位，第一层夹层宽度 w 从 20 减小且保持正数。削减额均分后权益宽度为 15−w/2，优先为 85−w/2。设 C(x) = min(100,max(0,x))，则第一层夹层损失 m = C[50+100(L−15)/w]。第二层保持 5、20、75，三档损失百分数依次为 C(100m/5)、C[100(m−5)/20]、C[100(m−25)/75]。

按表 7.1 的底层损失 10、15、20、25，四元组依次列 ABS 夹层、CDO 权益、CDO 夹层、CDO 优先。w = 15 时依次为 (16.67,100,58.33,0)、(50,100,100,33.33)、(83.33,100,100,77.78)、(100,100,100,100)。

w ≤ 10 时依次为 (0,0,0,0)、(50,100,100,33.33)、(100,100,100,100)、(100,100,100,100)。

> 第二层优先起损点从底层的 10% 升至 (15−w/4)%，耗尽点却降至 (15+w/2)%。优先层开始受损更晚，但从初损到全损的区间更短。w = 0 时已无夹层可供再证券化。

**English**

Use percentage units. If width w falls from 20 but stays positive, equity becomes 15−w/2 and senior 85−w/2. Define C(x) = min(100,max(0,x)). ABS mezzanine loss m = C[50+100(L−15)/w]. Keep CDO widths at 5,20,75. CDO percentage losses are C(100m/5), C[100(m−5)/20], C[100(m−25)/75].

For L = 10,15,20,25 the rows (m, CDO equity, mezzanine, senior) at w = 15 are (16.67,100,58.33,0), (50,100,100,33.33), (83.33,100,100,77.78), (100,100,100,100). For positive w ≤ 10 the rows become (0,0,0,0), (50,100,100,33.33), (100,100,100,100), (100,100,100,100). Senior CDO losses start above 15−w/4 and become total at 15+w/2. Narrower tranches delay first loss but accelerate exhaustion.

![7.15](figures/7.15.svg)

## 08　波动率 / Volatility

### 8.1　三日波动率的时间换算 / Scaling volatility to three days

题 / Q p. 190　书末 / Key p. 714

**三日收益率的标准差约为 3.46%。**

将三日收益近似为三个单日收益之和。若每日方差相同、跨日协方差为零，三日方差为 3×0.02²=0.0012，开方得 0.03464。

> 对数收益可精确相加。简单收益忽略复利交叉项。若收益有正自相关，平方根法通常低估风险。

**English**

With constant daily variance and uncorrelated returns, the variance of a three-day sum is 3×0.02². Taking the square root gives 3.46%. Log returns add exactly, while adding simple returns ignores compounding. Positive serial correlation raises the variance.

### 8.2　从年化波动率到单日预测区间 / Annual volatility and a daily prediction interval

题 / Q p. 190　书末 / Key p. 714

**日标准差为 1.575%，零均值正态分布下的中央 95% 区间约为 −3.09% 至 +3.09%。**

按每年 252 个交易日，σ日=0.25/√252=0.015749。两端各留 2.5% 概率，故临界值为 Φ⁻¹(0.975)=1.960，区间端点为 ±1.960×0.015749。

> 这是明天收益率的模型预测区间。若只求单侧 95% 损失分位，应乘 1.645。

**English**

Divide 25% by √252 to get 1.575% per trading day. The central 95% normal interval leaves 2.5% in each tail, giving 0 ± 1.960×1.575%, or about −3.09% to +3.09%. A one-sided 95% quantile uses 1.645.

### 8.3　为什么年化常用 252 天 / Why 252 trading days?

题 / Q p. 190　书末 / Key p. 714

**常规交易所一年约有 252 个交易日，收盘到收盘样本也按交易日计。**

价格在活跃交易时段通常波动较大。周一相对周五的收益已包含周末信息。如果用 252 个收盘间隔估算的日波动乘 √365，等于假定一年有 365 个同样的风险间隔。

> 周末风险依然存在。全天候交易品种、节假日日历和跨市场时间差都需要单独约定。

**English**

Prices generally fluctuate more when the exchange is open. Close-to-close returns normally provide about 252 exchange-trading intervals per year. A Monday return already incorporates weekend news. Multiplying that volatility by √365 assumes too many equivalent observations. A continuously traded asset may warrant a different clock.

### 8.4　从期权价格反推隐含波动率 / Inferring volatility from option quotes

题 / Q p. 190　书末 / Key p. 714

**隐含波动率是让选定定价模型重现市场价格的波动率输入。不同合约的隐含波动率可形成波动率曲面。**

在 Black–Scholes–Merton 模型中固定现价、行权价、期限、利率、股息等，求解 C模型(σ)=C市场。对正常报价的普通欧式期权，期权价值通常随 σ 上升，可二分搜索。若同一标的各执行价给出不同 σ，单一恒定波动率难以解释所有报价。

> 偏斜与期限结构还反映尾部定价、风险溢价和供需。不能把每个隐含值直接当作未来实现波动率。

**English**

In Black–Scholes–Merton, hold spot, strike, rates, dividends and maturity fixed. Solve Cmodel(σ)=Cmarket, for example by bisection when vega is positive. A smile or skew across strikes or variation across maturities means a single constant volatility cannot fit the surface. Implied volatility incorporates market risk pricing.

### 8.5　用 11 个汇率水平估计日波动 / Volatility from eleven FX closes

题 / Q p. 190　书末 / Key p. 714

**式 (8.2) 得 0.5469%，式 (8.4) 得 0.5301%。**

11 个价格给 10 个收益。先取 ℓᵢ=ln(Sᵢ/Sᵢ₋₁)，均值 −0.00112054，离均差平方和 0.000269203，故 √(0.000269203/9)=0.005469。

再取 rᵢ=Sᵢ/Sᵢ₋₁−1，平方和 0.000280960。按零均值近似，√(0.000280960/10)=0.005301。

> 差异同时来自收益定义、是否去均值和分母。把对数收益直接带入两式会错过第一处区别。

**English**

There are ten returns. Log returns average −0.00112054 and their centered sum of squares is 0.000269203. Equation (8.2) gives √(0.000269203/9)=0.5469%. Equation (8.4) uses uncentered simple returns, giving √(0.000280960/10)=0.5301%. Both the returns and the denominators change.

### 8.6　幂律下的高流量网站比例 / Power-law traffic tails

题 / Q p. 190　书末 / Key p. 714

**（a）0.25%。 （b）0.0625%。**

设尾概率 P(X≥x)=Kx⁻²。已知 P(X≥500)=0.01，故 K=0.01×500²=2500。于是 2500/1000²=0.0025，2500/2000²=0.000625。

> 阈值每翻倍，尾概率变为四分之一。0.000625 是概率小数，写成百分数需乘 100。

**English**

Fit P(X≥x)=Kx⁻² at 500 visitors, giving K=0.01×500²=2,500. At 1,000 visitors this gives (a) 0.0025 or 0.25%. At 2,000 it gives (b) 0.000625 or 0.0625%. Each doubling of the threshold divides tail probability by four.

### 8.7　指数加权移动平均怎样更新波动率 / Updating an EWMA estimate

题 / Q p. 190　书末 / Key p. 714

**EWMA 用新收益的平方和上一次的方差预测做加权平均。**

以 vₜ 表示第 t 日开盘前预测的方差。观察 rₜ 后，vₜ₊₁=λvₜ+(1−λ)rₜ²。展开后，最近三天的平方收益权重依次是 1−λ、λ(1−λ)、λ²(1−λ)。递推 m 次后，初始值还保留 λᵐ 的权重。

> 报告波动率要取 √vₜ₊₁。若用 rₜ 预测同一日的 vₜ，回测会提前用到尚未知晓的信息。

**English**

For a variance forecast vₜ formed before day t, set vₜ₊₁=λvₜ+(1−λ)rₜ² after observing the return. The kth most recent squared return gets weight (1−λ)λ^(k−1), and the initial forecast retains weight λᵐ after m updates. Report √vₜ₊₁ and preserve the forecast date.

### 8.8　EWMA 与 GARCH 的长期预测 / EWMA versus GARCH

题 / Q p. 190　书末 / Key p. 715

**平稳 GARCH(1,1) 的预期方差回归长期水平，EWMA 的多步条件方差预测保持在当前水平。**

GARCH 递推为 vₜ₊₁=ω+αrₜ²+βvₜ。用 Eₜ₋₁(rₜ²)=vₜ，得到长期日方差 V=ω/(1−α−β)，其中 α+β<1。EWMA 对应 ω=0、α=1−λ、β=λ，故 α+β=1，递推没有固定的长期锚点。

> EWMA 的预测曲线平坦，但真实新收益到来后预测仍会更新。

**English**

In GARCH(1,1), vₜ₊₁=ω+αrₜ²+βvₜ. With zero conditional mean, Eₜ₋₁(rₜ²)=vₜ. For α+β<1 the forecast tends to ω/(1−α−β). EWMA sets ω=0, α=1−λ and β=λ. Its multi-step variance forecast is flat until new returns arrive.

### 8.9　股价从 30 涨至 30.50 后的 EWMA / Updating after a price rise

题 / Q p. 190　书末 / Key p. 715　· 口径核对 / Check

**新的日波动率约 1.5105%。**

简单收益 r=0.50/30=0.0166667。新方差为 0.94×0.015²+0.06×(0.50/30)²=0.0002281667，开方得 0.0151052。

> 收益绝对值略高于原波动率，更新后小幅上升。使用式 (8.8)，书末误标为 (10.8)。书末 1.5103% 来自先截短方差，保留全精度会有微小不同。

**English**

The return is 0.50/30=1.6667%. The new variance is 0.94×0.015²+0.06×(0.50/30)²=0.0002281667, giving 1.5105% daily volatility. Use (8.8), mislabeled (10.8) in the key. The book's 1.5103% follows from truncating the variance to 0.0002281. The shock slightly exceeds the previous volatility.

### 8.10　将衰减参数从 0.95 降到 0.85 / Lowering the EWMA decay factor

题 / Q p. 191　书末 / Key p. 715

**模型反应更快，预测也更易上下波动。预测值的方向取决于新收益。**

最新平方收益权重从 5% 升至 15%。历史冲击的权重半衰期为 ln(0.5)/ln(λ)，从约 13.5 天缩至 4.3 天。固定原方差 v 时，新旧预测之差为 0.10(r²−v)。

> 大冲击后新模型上调更多，平静日下调更多。调低 λ 不会让所有日期的限额都趋紧。

**English**

The newest squared return gets 15% instead of 5%. The weight half-life ln(0.5)/ln(λ) falls from 13.5 to 4.3 days. For the same prior v, the new forecast minus the old one equals 0.10(r²−v). Forecasts respond faster in either direction.

### 8.11　指数上涨后的 GARCH 单步更新 / GARCH after an index rally

题 / Q p. 191　书末 / Key p. 715

**新日波动率为 1.0779%，约 1.078%。**

先算收益 r=(1060−1040)/1040=0.0192308。代入 v新=0.000002+0.06r²+0.92×0.01²，得 0.0001161893，再开方。

> 长期方差 0.000002/(1−0.98)=0.0001，原波动率恰处于长期水平。本次上升源于超出常态的日收益。

**English**

The index return is 20/1,040=1.9231%. Compute vnew=0.000002+0.06×(20/1,040)²+0.92×0.01²=0.0001161893. Its square root is 1.0779%. The old daily volatility matched the long-run 1%, so the above-normal shock drives the increase.

### 8.12　英镑下跌后的 EWMA / EWMA after sterling weakens

题 / Q p. 191　书末 / Key p. 715

**新的日波动率为 0.5789%。**

收益 r=(1.4950−1.5000)/1.5000=−0.0033333。更新方差 0.9×0.006²+0.1×r²=0.0000335111，开方得 0.0057889。

> 本次跌幅绝对值小于原日波动率 0.6%，所以波动率下降。对称 EWMA 只使用冲击的平方。

**English**

The FX return is −0.005/1.50=−0.3333%. The new variance is 0.9×0.006²+0.1×(−0.005/1.50)²=0.0000335111. Taking its square root gives 0.5789%. The absolute return was smaller than the prior volatility, so the estimate falls.

### 8.13　分别提高三个 GARCH 参数 / Changing individual GARCH parameters

题 / Q p. 191　书末 / Key p. 715

**提高 ω 抬高方差基准，提高 α 加强对最新冲击的反应，提高 β 增加历史方差的延续性。**

固定当前 r、v，下一期方差对 ω、α、β 的偏导分别是 1、r²、v。长期方差 V=ω/(1−α−β)。若其他参数不动，增加任一参数都会提高 V。增加 α 或 β 还会减小长期水平的权重 1−α−β，放慢预期方差回归。

> 上述比较要求调参后仍有 α+β<1、ω>0。若把长期方差固定做方差目标估计，就需同时改动 ω。

**English**

Holding today's return and variance fixed, the sensitivities of next variance to ω, α and β are 1, r² and v. A higher ω lifts the baseline, α strengthens shock response, and β carries more old variance forward. Each raises ω/(1−α−β) with other parameters fixed. Higher α or β reduces the weight 1−α−β on long-run variance and slows reversion. Require α+β<1.

### 8.14　从年化 20% 预测第 20 日的波动率 / Forecasting the day-20 volatility

题 / Q p. 191　书末 / Key p. 715

**长期日波动为 1.1547%，第 20 日约为 1.2130%，折年约 19.26%。**

长期方差 V=0.000004/(1−0.05−0.92)=0.000133333。式 (8.14) 给 E[vₖ]=V+0.97ᵏ(v₀−V)。初始日方差为 0.20²/252，代入 k=20 得 0.000147144，再开方。

> 题中采用预期方差的平方根。严格说 √E[v] 和 E[√v] 可以不同。参数是日频，切勿把 20% 当日波动率。

**English**

Long-run daily variance V=0.000004/0.03=0.000133333 gives volatility 1.1547%. Use E[vₖ]=V+0.97ᵏ(v₀−V), starting at v₀=0.20²/252. Day 20 gives 0.000147144, or 1.2130% daily and 19.26% annualized. The textbook reports √E[v], which can differ from E[√v].

### 8.15　将英镑股指折算成美元 / Converting the FTSE 100 to dollars

题 / Q p. 191　书末 / Key p. 716

**美元计价的 FTSE 100 日波动率约为 2.312%。**

美元价值为英镑指数 X 乘美元／英镑汇率 Y。乘积的简单收益 r美元=rX+rY+rXrY，忽略二阶乘积项。方差近似为 0.018²+0.009²+2×0.4×0.018×0.009=0.0005346，开方即得。

> 正相关使本币股价和汇率风险相互强化。若汇率改为每美元兑多少英镑，换算是除法，对数收益要相减。

**English**

Multiply the sterling index by dollars per pound. Ignoring the product of the two simple returns gives rUSD≈rindex+rFX. Thus σ²=0.018²+0.009²+2×0.4×0.018×0.009=0.0005346. Daily volatility is 2.312%. Positive correlation amplifies risk. Inverting the quote changes the transformation.

### 8.16　第 30 日的 GARCH 波动率 / Day-30 GARCH forecast

题 / Q p. 191　书末 / Key p. 716　· 口径核对 / Check

**约 1.1078% 每日。**

α+β=0.98，长期日方差 V=0.000003/0.02=0.00015。按式 (8.14)（书末误标为 (10.14)），第 30 日的预期方差为 0.00015+0.98³⁰(0.01²−0.00015)=0.000122726。开方得到预测日波动率。

> 起点为 1%，长期水平为 1.225%，中间时点的预测应落在两者之间。这不是 30 天累计收益的标准差。

**English**

With persistence 0.98 the long-run variance is 0.000003/0.02=0.00015. By (8.14), printed as (10.14) in the key, the day-30 forecast is 0.00015+0.98³⁰(0.01²−0.00015)=0.000122726. Its square root is 1.1078% per day, between 1% and the long-run 1.225%. This is a point forecast.

### 8.17　20 日到期期权该用什么波动率 / Volatility for a 20-day option

题 / Q p. 191　书末 / Key p. 716　· 口径核对 / Check

**按教材式 (8.15)（书末误标为 (10.15)），年化波动率为 19.88%。**

V=0.000002/(1−0.98)=0.0001，a=−ln(0.98)=0.020203。到期前平均方差的权重 B=(1−0.98²⁰)/(20a)=0.822642。故 σ=√{252[0.0001+B(0.013²−0.0001)]}=0.198756。

> 期权存续期覆盖整个区间，须先平均方差，再年化开方。这个历史模型估计未必等于当日市场隐含波动率。

**English**

Use average variance over the option's life. With V=0.0001 and a=−ln(0.98), B=(1−0.98²⁰)/(20a)=0.822642. Equation (8.15), printed as (10.15) in the key, gives √{252[V+B(0.013²−V)]}=19.88% annualized. This GARCH estimate need not equal market-implied volatility.

### 8.18　用 15 个股价计算两种波动率 / Two volatility estimates from fifteen prices

题 / Q p. 191　独立解答 / Further

**式 (8.2) 得 2.2771% 每日，式 (8.4) 得 2.2190% 每日。**

从 15 个收盘价生成 14 个收益。第一笔对数收益为 ln(32/30.2)，第一笔简单收益为 32/30.2−1。对数收益均值 −0.000952395，离均差平方和 0.006740599。开方 √(0.006740599/13)=0.0227708。

简单收益不去均值，平方和为 0.006893641，故 √(0.006893641/14)=0.0221902。

> 若用表格核算，第一组可用 STDEV.S，第二组可用 SQRT(SUMSQ(收益列)/14)。STDEV.P 仍会去均值。

**English**

Fourteen log returns starting at ln(32/30.2) average −0.000952395. Their centered sum of squares is 0.006740599, so (8.2) gives √(0.006740599/13)=2.2771%. The simple returns have uncentered sum of squares 0.006893641. Formula (8.4) gives √(0.006893641/14)=2.2190%. STDEV.P would center the data.

### 8.19　同一笔股价下跌的两种更新 / Two updates after the same decline

题 / Q p. 191　独立解答 / Further

**（a）EWMA 为 1.2709%。 （b）GARCH 为 1.2753%。均为日波动率。**

收益 r=−2/300，原方差 v=0.013²。（a）0.94v+0.06r²=0.0001615267。（b）0.000002+0.04r²+0.94v=0.0001626378。分别开方。

> 两式旧方差权重相同。GARCH 把 2% 权重放在长期方差 0.0001 上，替代部分较小的 r²，故略高。

**English**

Use r=−2/300 and v=0.013². (a) EWMA gives √(0.94v+0.06r²)=1.2709%. (b) GARCH gives √(0.000002+0.04r²+0.94v)=1.2753%. GARCH transfers 2% weight from this small squared return to the higher long-run variance of 0.0001.

### 8.20　以未来实现方差校准 EWMA / Calibrating EWMA to future realized variance

题 / Q p. 192　独立解答 / Further　· 口径核对 / Check

**选作者 ForEx&IndexData.xls 两张表的 B 列。按 25 日零均值实现方差，欧元汇率最优 λ≈0.94631，标普 500 约 0.87540。**

每列有 1000 个价格、999 个简单收益。以 v₂=r₁² 起步，vᵢ₊₁=λvᵢ+(1−λ)rᵢ²。令 bᵢ 为从 rᵢ 到 rᵢ₊₂₄ 的平方均值。i 从 2 到 975，有 974 个误差。

在 Excel 新建工作表，把价格放 B2:B1001。C3=B3/B2-1 填至第 1001 行，D4=C3^2，D5=$H$1*D4+(1-$H$1)*C4^2，E4=SUMSQ(C4:C28)/25，F4=(D4-E4)^2。将 D5、E4、F4 各自向下填至第 977 行，H1 初值填 0.9，H2 输入 =10^8*SUM(F4:F977)。用 Solver 的 GRG 非线性法最小化 H2，调整 H1 且 0≤H1≤1。放大目标有助于防止过早收敛，报告的平方和再除以 10⁸。配套代码按同一目标独立优化，最小平方和依次为 1.09313×10⁻⁶、0.000130653。

> 题目窗口边界存在不同解释。若含首尾共 26 个收益，两值变为 0.94551、0.87447。用 25 日去均值样本方差则为 0.94739、0.87369。未来数据只用于评价。

**English**

Use column B of Forex and Indices in ForEx&IndexData.xls. Each has 999 simple returns. Set v₂=r₁² and update vᵢ₊₁=λvᵢ+(1−λ)rᵢ². For i=2,…,975 compare vᵢ to the mean squared return from i through i+24. On a clean sheet put prices in B2:B1001, then fill C3=B3/B2-1 to row 1001. Use D4=C3^2 and fill D5=$H$1*D4+(1-$H$1)*C4^2, E4=SUMSQ(C4:C28)/25 and F4=(D4-E4)^2 to row 977. Start H1 at 0.9. Enter =10^8*SUM(F4:F977) in H2. Use Solver (GRG Nonlinear) to minimize H2 over 0≤H1≤1. Scaling improves numerical resolution. Divide H2 by 10⁸ to report the SSE. The Python check uses the same objective. The euro and S&P 500 optima are 0.94631 and 0.87540, with SSE 1.09313×10⁻⁶ and 0.000130653. Including both endpoints through i+25 gives 0.94551 and 0.87447. A 25-day centered sample variance gives 0.94739 and 0.87369. Future observations only score the forecast.

### 8.21　波动率冲击如何改变期限结构 / A volatility shock across maturities

题 / Q p. 192　独立解答 / Further

**按 20、40、60 日顺序，初始日波动率 1.5% 时，到点日波动为 1.3544%、1.2478%、1.1713%，期权年化输入为 22.608%、21.635%、20.846%。**

（a）V=0.000002/(1−0.03−0.95)=0.0001，长期日波动为 1%，年化 15.87%。

（b）第 T 日取 √[V+0.98ᵀ(0.015²−V)]。（c）令 B=(1−0.98ᵀ)/[−T ln(0.98)]，分别为 0.82264、0.68592、0.57950。期权输入为 √{252[V+B(0.015²−V)]}。

（d）将起点换为 0.02，得到 1.7329%、1.5288%、1.3757% 每日，相比原预测增加 0.3784、0.2809、0.2044 个百分点。

（e）期权年化输入变成 29.562%、27.759%、26.270%，分别增加 6.954、6.124、5.424 个百分点。

> 这里直接重算冲击后的水平。若依式 (8.16) 做一阶近似，以 σ_T 表示冲击前的年化期权输入，则 Δσ_T≈B×252×0.015×0.005/σ_T，（e）的增幅为 6.877、5.992、5.254 个百分点。远期的方差均值回归会削弱短期冲击。

**English**

In 20, 40, 60-day order, (a) V=0.000002/0.02=0.0001 gives 1% long-run daily volatility. (b) √[V+0.98ᵀ(0.015²−V)] gives 1.3544%, 1.2478%, 1.1713% daily. (c) B=(1−0.98ᵀ)/[−T ln(0.98)]. Annual option inputs √{252[V+B(0.015²−V)]} are 22.608%, 21.635%, 20.846%.

Replace 0.015 by 0.02. (d) Daily forecasts rise to 1.7329%, 1.5288%, 1.3757%, up 0.3784, 0.2809, 0.2044 percentage points. (e) Annual inputs rise to 29.562%, 27.759%, 26.270%, up 6.954, 6.124, 5.424 points. With σ_T the pre-shock annual option input, (8.16) gives Δσ_T≈B×252×0.015×0.005/σ_T, or 6.877, 5.992, 5.254 points. Mean reversion dampens longer-horizon effects.

### 8.22　用五年欧元汇率拟合条件波动率 / Fitting five years of EUR/USD data

题 / Q p. 192　独立解答 / Further

**EWMA 最优 λ≈0.958383。GARCH 最优 ω≈1.33034×10⁻⁷、α≈0.044464、β≈0.953433，使用日简单收益小数。**

作者 EURUSDExchangerates.xls 的 Sheet1 第 3–1281 行涵盖 2005-07-27 至 2010-07-27。1279 个价格形成 1278 个收益。按表 8.4 用 v₂=r₁²，逐日先计分再更新。最大化式 (8.13) 的 Σ[−ln(vᵢ)−rᵢ²/vᵢ]，共 1277 项。

EWMA 令 ω=0、α=1−λ、β=λ，最优得分 11806.477。GARCH 约束 ω>0、α、β≥0、α+β<1，得分 11811.196。可把 ω 乘 10⁵ 后作为优化变量改善数值尺度。

> GARCH 持续性约 0.99790，长期水平对估计误差很敏感。两种模型参数个数不同，样本内得分更高不保证样本外预测更好。

**English**

Rows 3–1281 of EURUSDExchangerates.xls give 1,278 decimal simple returns. Initialize v₂=r₁² and maximize Σ[−ln(vᵢ)−rᵢ²/vᵢ] over 1,277 forecasts, updating variance only after scoring. EWMA sets ω=0, α=1−λ, β=λ and gives λ=0.958383, score 11,806.477. Positive stationary GARCH gives ω=1.33034×10⁻⁷, α=0.044464 and β=0.953433, score 11,811.196. Persistence near one makes long-run variance sensitive to parameter error. Compare out of sample too.

### 8.23　从 5% 尾部损失外推到 1% / Extrapolating from a 5% to a 1% tail

题 / Q p. 192　独立解答 / Further

**（a）零均值正态约为 1,414.32 万美元。 （b）幂律约为 1,709.98 万美元。**

以百万美元为单位。（a）10=σΦ⁻¹(0.95)，故 99% 损失分位点为 10×2.326348/1.644854=14.1432。（b）两点尾概率之比为 0.01/0.05=(x/10)⁻³，得 x=10×5^(1/3)=17.0998。

> 同一条 95% 分位信息不足以决定更深的尾部。幂律结果依赖指数 3 在目标区间内仍成立。

**English**

In USD millions, (a) the zero-mean normal model gives σ=10/1.644854 and q₉₉=10×2.326348/1.644854=14.1432. (b) The power law gives 0.01/0.05=(x/10)⁻³, hence x=10×5^(1/3)=17.0998. Identical 95% quantiles can imply very different deeper-tail losses.

## 09　相关性与 Copula / Correlations and Copulas

### 9.1　从相关系数恢复协方差 / Recovering covariance

题 / Q p. 214　书末 / Key p. 716

**还要知道两个变量各自的标准差，或至少它们的乘积。**

定义 ρ=Cov(X,Y)/(σXσY)，移项即 Cov(X,Y)=ρσXσY。例如两项日收益波动率为 1%、2%，相关为 0.3，协方差为 0.3×0.01×0.02=0.00006。

> 相关系数无量纲，协方差有单位。两个波动率必须对应同一期间，且非零才能定义相关系数。

**English**

Obtain both standard deviations or their product. Rearrange the correlation definition to get Cov(X,Y)=ρσXσY. With daily volatilities of 1% and 2% and ρ=0.3, covariance is 0.00006. Use matching horizons. Correlation requires nonzero standard deviations.

### 9.2　零相关能否排除依赖 / Zero correlation and dependence

题 / Q p. 214　书末 / Key p. 716

**本题 Corr(X,X²)=0，但 Y 完全由 X 决定。**

标准正态分布关于零对称，E[X]=E[X³]=0，E[X²]=1。因此 Cov(X,X²)=E[X³]−E[X]E[X²]=0。标准正态的四阶矩 E[X⁴]=3，故 Var(X²)=3−1²=2。分母为 √(1×2)，故相关为零。另一方面，知道 X=2 就确定 Y=4。

> 线性相关衡量直线关系。类似期权凸性这样的非线性敞口可能在相关矩阵中不明显。

**English**

For X standard normal, E[X]=E[X³]=0 and E[X²]=1. Thus Cov(X,X²)=0. Since E[X⁴]=3, Var(X²)=3−1²=2. The correlation denominator is √2, so correlation is zero. Yet Y=X² is determined by X. A linear statistic can miss nonlinear dependence such as a convex payoff.

### 9.3　用因子模型简化相关矩阵 / Why use a factor model?

题 / Q p. 214　书末 / Key p. 716

**把共同波动归于少数系统性因子，剩余变动归于特有风险，可减少参数并保证结构一致。**

令标准化收益 Xᵢ=aᵢF+√(1−aᵢ²)εᵢ，F 和所有 ε 方差为 1 且两两不相关。于是不同资产之间 Corr(Xᵢ,Xⱼ)=aᵢaⱼ。100 项资产的 4950 对相关性可由 100 个载荷表示。

> 单因子会忽略行业内的额外共振。可扩展为多因子模型并检验残差相关。

**English**

For standardized returns set Xᵢ=aᵢF+√(1−aᵢ²)εᵢ with mutually uncorrelated unit-variance factors and shocks. Then Corr(Xᵢ,Xⱼ)=aᵢaⱼ for i≠j. One hundred loadings replace 4,950 separate correlations. Check residual dependence because a single factor may miss industry clusters.

### 9.4　相关矩阵为什么必须半正定 / Positive semidefiniteness

题 / Q p. 214　书末 / Key p. 716

**实对称矩阵 R 满足任意 w 的 wᵀRw≥0 时为半正定，等价于所有特征值非负。**

对一组方差均为 1 的收益，wᵀRw 是线性组合的方差。若 R 有负特征值，取对应特征向量作权重即可得到负方差，说明这些两两相关估计无法共同成立。

> 逐对相关均在 −1 和 1 之间仍不够。零特征值允许完全线性依赖，常规 Cholesky 可能失败，可用特征分解。

**English**

A real symmetric matrix R is positive semidefinite if wᵀRw≥0 for every w, equivalently if all eigenvalues are nonnegative. This quadratic form is portfolio variance for standardized inputs. A negative eigenvalue would imply negative variance along its eigenvector. Zero eigenvalues are valid but may require an eigenfactorization instead of ordinary Cholesky.

### 9.5　双资产 EWMA 相关性更新 / EWMA update for two assets

题 / Q p. 214　书末 / Key p. 716

**（a）原日收益协方差为 0.0001。 （b）新相关系数约 0.27226。**

（a）c₀=0.25×0.016×0.025=0.0001。（b）当日收益是 0.5/20=0.025 和 0.5/40=0.0125。c₁=0.95c₀+0.05×0.025×0.0125=0.000110625。

同期两个方差用 0.95v旧+0.05r² 更新，得 0.00027445 和 0.0006015625。新相关等于 c₁/√(vA vB)=0.27226。

> 分子和分母均需更新。若沿用旧波动率，会得到偏高的 0.27656。

**English**

(a) The old covariance is 0.25×0.016×0.025=0.0001. (b) Returns are 0.025 and 0.0125. New covariance is 0.95×0.0001+0.05×0.025×0.0125=0.000110625. Updating both variances by 0.95v+0.05r² gives 0.00027445 and 0.0006015625. Divide the new covariance by the square root of their product to obtain 0.27226.

### 9.6　GARCH 协方差截距与方差截距 / Separate GARCH intercepts

题 / Q p. 214　书末 / Key p. 717

**更新后的相关系数为 0.56894，两个日波动率为 1.1893% 和 1.2424%。**

收益 x=1/30、y=1/50，原协方差 0.5×0.01×0.012=0.00006。用协方差截距 0.000001 得 c新=0.000001+0.04xy+0.94×0.00006=0.0000840667。

两个方差分别用 0.000003+0.04r²+0.94v旧 更新为 0.0001414444、0.00015436。将 c新 除以 0.011893×0.012424 即得。

> 题中的相关更新参数用于协方差递推。直接把 0.5 当作旧协方差会混淆量纲。

**English**

With x=1/30, y=1/50, old covariance is 0.5×0.01×0.012=0.00006. Update it to 0.000001+0.04xy+0.94×0.00006=0.0000840667. Updating each variance by 0.000003+0.04r²+0.94v gives 0.0001414444 and 0.00015436. Normalize by both new volatilities for correlation 0.56894. The smaller intercept belongs to covariance.

### 9.7　跨币种股指的相关性 / Correlation after currency translation

题 / Q p. 214　书末 / Key p. 717

**标普 500 与美元计价 FTSE 100 的日收益相关约为 0.6617。**

记英镑股指收益为 X、美元／英镑汇率收益为 Y、美股收益为 Z。由 8.15，美元英股收益近似 X+Y，波动率 √0.0005346。Cov(Z,X+Y)=0.7×0.016×0.018+0.3×0.016×0.009=0.0002448。

再除以 0.016√0.0005346，得 0.6617。

> 换基准货币会同时改变协方差和波动率。美股波动率在比值里抵消，不能简单相加两个相关系数。

**English**

Let X be the sterling equity return, Y the dollar-per-pound return and Z the US return. Dollar UK returns are approximately X+Y with volatility √0.0005346. Cov(Z,X+Y)=0.7×0.016×0.018+0.3×0.016×0.009=0.0002448. Divide by 0.016√0.0005346 for 0.6617. Covariances add, and the US volatility cancels.

### 9.8　均匀边际下的高斯 Copula 联合表 / Gaussian copula with uniform margins

题 / Q p. 214　书末 / Key p. 718

**行设为 V₁ 上限，列设为 V₂ 上限，顺序均为 0.25、0.50、0.75。每格是联合累计概率。**

均匀边际的分位水平等于数值本身。把两轴映为 z=Φ⁻¹(v)，即 −0.67449、0、0.67449，再算相关参数 0.3 的二元正态 CDF。

行 0.25　0.09510，0.16335，0.21576

行 0.50　0.16335，0.29849，0.41335

行 0.75　0.21576，0.41335，0.59510

> 中间格可由 1/4+arcsin(0.3)/(2π)=0.29849 核对。每格都不大于较小的边际概率。

**English**

For row and column limits 0.25, 0.50, 0.75, use Φ⁻¹(v)=−0.67449, 0, 0.67449 and evaluate the bivariate normal CDF with ρ=0.3. The joint cumulative probabilities by row are

0.25　0.09510, 0.16335, 0.21576

0.50　0.16335, 0.29849, 0.41335

0.75　0.21576, 0.41335, 0.59510.

Check the middle cell with 1/4+arcsin(0.3)/(2π).

### 9.9　三维 Cholesky 采样的系数推导 / Deriving a three-dimensional Cholesky draw

题 / Q p. 215　书末 / Key p. 718

**令 s=√(1−ρ₁₂²)、b=(ρ₂₃−ρ₁₂ρ₁₃)/s、c=√(1−ρ₁₃²−b²)。则 ε₁=z₁，ε₂=ρ₁₂z₁+sz₂，ε₃=ρ₁₃z₁+bz₂+cz₃。**

三个 z 独立且方差为 1，因此两行系数的内积就是协方差。第一行固定后，第二行和第三行首项由 ρ₁₂、ρ₁₃ 决定。再由 ρ₁₂ρ₁₃+sb=ρ₂₃ 解 b，最后令第三行平方和等于 1 解 c。

> 假设 s>0 且矩阵半正定。若 ρ₁₂=±1，第二项完全由第一项决定，需降维或重排。

**English**

Set ε₁=z₁, ε₂=ρ₁₂z₁+sz₂ with s=√(1−ρ₁₂²), and ε₃=ρ₁₃z₁+bz₂+cz₃. Independent standard normals make row inner products equal covariances. Thus ρ₁₂ρ₁₃+sb=ρ₂₃, giving b=(ρ₂₃−ρ₁₂ρ₁₃)/s. Unit variance gives c=√(1−ρ₁₃²−b²). Require a feasible matrix and s>0. For perfect dependence reduce dimension.

### 9.10　什么是尾部依赖 / Tail dependence

题 / Q p. 215　书末 / Key p. 718

**尾部依赖描述一项变量已处于极端分位时，另一项也落在相应极端分位的程度。**

令 U、V 为边际分位。下尾系数为 q 下降至 0 时 P(V≤q 给定 U≤q) 的极限。非完全相关的高斯 Copula 该极限为 0，有限自由度的 t Copula 有共同随机尺度，通常产生正的上下尾依赖。

> 极限为零仍允许两个变量同时落在最差 1%。固定边际分布后改变 Copula，才能单独观察依赖结构的影响。

**English**

For uniform ranks U,V, the lower-tail coefficient is the limiting probability of V≤q given U≤q as q decreases to zero. A nonsingular Gaussian copula gives zero in that limit. A finite-degree t copula uses a shared random scale and exhibits positive joint tails. At a finite 1% threshold even a Gaussian copula allows simultaneous extremes.

### 9.11　用 t Copula 生成两个标准正态边际 / Normal margins with a t copula

题 / Q p. 215　书末 / Key p. 718

**先生成相关的 t 变量，再按各自分位映回标准正态。**

抽独立标准正态 A、B 和独立的 W∼χ²(4)。令 Z₁=A，Z₂=0.5A+√0.75 B，两个分量都乘 √(4/W) 得 T₁、T₂。令 F₄ 为 t₄ 累积分布，输出 Vᵢ=Φ⁻¹(F₄(Tᵢ))。

> 共用同一个 W 才有指定的 t 依赖结构。每个 Vᵢ 均为标准正态，变换后的线性相关不必等于 Copula 参数 0.5。

**English**

Draw independent A,B∼N(0,1) and W∼χ²(4). Multiply both A and 0.5A+√0.75 B by the same √(4/W) to get T₁,T₂. Output Vᵢ=Φ⁻¹(F₄(Tᵢ)), where F₄ is the t₄ CDF. Each marginal is normal, and the shared scale preserves the t copula. Pearson correlation need not equal its parameter.

### 9.12　给定 V₁<0.1 时 V₂ 的条件密度 / Conditional density of V₂ given V₁<0.1

题 / Q p. 215　书末 / Key p. 718　· 口径核对 / Check

**在 0<y<1，令 z=Φ⁻¹(F₂(y))、a=Φ⁻¹(0.05)。条件密度为 f₂(y)Φ[(a−0.5z)/√0.75]/0.05，区间外为 0。**

表 9.3 有 F₁(0.1)=0.05。表 9.4 的三角分布给出 y≤0.5 时 F₂=2y²、f₂=4y，另一半 F₂=1−2(1−y)²、f₂=4(1−y)。已知对应潜变量 U₂=z，U₁ 的条件正态均值为 0.5z、方差 0.75。用贝叶斯公式把边际密度乘以事件条件概率，再除以事件概率 0.05。

用表 9.5 第一行除以 0.05，在 0.1、0.2、0.5 处得到条件累计概率约 0.12、0.34、0.88，无条件值依次为 0.02、0.08、0.50。

> 书末给出的是累计概率示例。题目要求密度，须再求导或用上述条件概率公式。密度比 Φ[(a−0.5z)/√0.75]/0.05 随 y 递减，条件分布偏向较小的 V₂。

**English**

Table 9.3 gives F₁(0.1)=0.05. For 0<y<1, let z=Φ⁻¹(F₂(y)), a=Φ⁻¹(0.05). Given U₂=z, U₁ is normal with mean 0.5z and variance 0.75. Bayes' rule gives density f₂(y)Φ[(a−0.5z)/√0.75]/0.05, zero outside. Below 0.5 use F₂=2y² and f₂=4y, above use F₂=1−2(1−y)² and f₂=4(1−y).

The book illustrates the CDF. Dividing the rounded first row of Table 9.5 by 0.05 gives about 0.12, 0.34, 0.88 at y=0.1, 0.2, 0.5 versus 0.02, 0.08, 0.50 unconditionally. The ratio of the conditional to unconditional density decreases with y, shifting mass toward lower values.

### 9.13　给定 V₁=0.2 的条件中位数 / Conditional median at V₁=0.2

题 / Q p. 215　书末 / Key p. 718

**V₂ 的条件中位数约为 0.4105。**

表 9.3 给 F₁(0.2)=0.2，故 U₁=Φ⁻¹(0.2)=−0.84162。条件正态 U₂ 的中位数等于其均值 0.5U₁=−0.42081。转回分位为 Φ(−0.42081)=0.33695。解 2y²=0.33695 得 y≈0.4105。

> 单调映射保持中位数。给定一个确切值和给定落在某区间内的条件不同，不能照搬上一题的比值。

**English**

Table 9.3 maps 0.2 to U₁=Φ⁻¹(0.2)=−0.84162. The conditional normal median of U₂ is 0.5U₁=−0.42081. Its unconditional normal rank is 0.33695. Invert the lower branch of the triangular CDF, 2y²=0.33695, to get 0.4105. Monotone transformations preserve quantiles.

### 9.14　Vasicek 模型下的 99.5% 违约率 / Vasicek default-rate quantile

题 / Q p. 215　书末 / Key p. 718　· 口径核对 / Check

**违约率的 99.5% 分位约 12.75%。若另外求恒定回收率下的损失率，则约 8.92%。**

大而同质的组合中，给定共同因子后，特有违约风险通过分散化减弱。代入 q=Φ{[Φ⁻¹(0.015)+√0.2 Φ⁻¹(0.995)]/√0.8}=0.127493。若敞口等额、回收率为 30%，损失率为 0.127493×0.7。

> 书末末句把 12.7% 称为损失率，实际公式算的是违约比例。回收率只在下一步把违约转成损失时使用。

**English**

For a large homogeneous pool the 99.5th default-rate percentile is Φ{[Φ⁻¹(0.015)+√0.2 Φ⁻¹(0.995)]/√0.8}=12.7493%. Recovery does not enter that probability. With equal exposures and fixed 30% recovery, the loss rate is 0.7×12.7493%=8.92%. The book labels the default fraction as a loss rate in its final sentence.

### 9.15　十年违约率估计 PD 和因子相关 / Fitting Vasicek parameters over ten years

题 / Q p. 215　书末 / Key p. 718

**极大似然估计为 PD=3.9157%，ρ=11.1774%。**

设每年违约率为 d，令 z=Φ⁻¹(d)。由式 (9.14)，z 服从均值 m=Φ⁻¹(PD)/√(1−ρ)、方差 v=ρ/(1−ρ) 的正态分布。变量变换的雅可比与参数无关，可直接求正态极大似然。

十个 z 的样本均值为 −1.868045，以 10 作分母的方差为 0.125840。反解 ρ=v/(1+v)，PD=Φ(m/√(1+v))。

> 假设各年份独立且组合构成稳定。只有十个年度观察值，尾部资本估算需另做参数敏感性测试。

**English**

Transform each default rate d to z=Φ⁻¹(d). By (9.14) this is normal with m=Φ⁻¹(PD)/√(1−ρ) and v=ρ/(1−ρ). The transformation Jacobian is parameter-free. The ten z values give mean −1.868045 and MLE variance 0.125840 using denominator 10. Invert to obtain ρ=v/(1+v)=11.1774% and PD=Φ(m/√(1+v))=3.9157%. Ten independent years offer limited tail precision.

### 9.16　一项资产下跌、另一项不变时更新相关性 / Updating when one return is zero

题 / Q p. 215　独立解答 / Further

**（a）EWMA 的 X、Y 日波动率为 1.2709%、1.4543%，相关为 0.79337。（b）GARCH 为 1.2753%、1.4612%，相关为 0.79768。**

x=−2/300，y=0，原协方差 c=0.8×0.013×0.015=0.000156。（a）用 0.94 乘旧方差或协方差，再加 0.06 乘 x²、y²、xy。得到 vX=0.0001615267、vY=0.0002115、c新=0.00014664。

（b）按题意三条递推均取截距 0.000002，加 0.04 倍相应收益乘积和 0.94 倍旧值，得 0.0001626378、0.0002135、0.00014864。两种方法均用 c新/√(vXvY) 归一化。

> 实际中两个资产的长期波动通常不同，故方差截距 ω=(1−α−β)V 不宜强行相同。协方差截距还要与长期相关结构相容。

**English**

x=−2/300, y=0 and c=0.8×0.013×0.015=0.000156. Update (vX,vY,c) with products (x²,y²,xy). (a) The 0.94/0.06 EWMA yields (0.0001615267,0.0002115,0.00014664). Taking roots and normalizing c gives 1.2709%, 1.4543% and 0.79337.

(b) Using 0.000002+0.94×old+0.04×product gives (0.0001626378,0.0002135,0.00014864), hence 1.2753%, 1.4612%, 0.79768. Different long-run variances generally require different intercepts. The covariance intercept must also fit the long-run dependence structure.

### 9.17　指数边际配负相关高斯 Copula / Exponential margins and a negative Gaussian copula

题 / Q p. 215　独立解答 / Further

**行、列上限依次为 0.25、0.50、0.75、1.00、1.25、1.50。以下为两个变量同时不超过相应上限的概率。**

对行 x 和列 y，先取 u=1−exp(−x)、v=1−exp(−2y)，再算二元标准正态累计概率 Φ₂(Φ⁻¹(u),Φ⁻¹(v), −0.2)。

0.25　0.06461，0.11679，0.15303，0.17724，0.19309，0.20333

0.50　0.12528，0.21930，0.28217，0.32301，0.34914，0.36571

0.75　0.17674，0.30342，0.38621，0.43908，0.47245，0.49337

1.00　0.21930，0.37135，0.46911，0.53082，0.56941，0.59341

1.25　0.25404，0.42576，0.53483，0.60308，0.64547，0.67168

1.50　0.28217，0.46911，0.58674，0.65986，0.70504，0.73286

> 两边际速率不同，故表格不对称。左上角小于独立时的 (1−exp(−0.25))(1−exp(−0.5))≈0.0870，符合负依赖。

**English**

For row limit x and column limit y calculate u=1−exp(−x) and v=1−exp(−2y). Evaluate the bivariate normal CDF at Φ⁻¹(u), Φ⁻¹(v) with ρ=−0.2. Columns use the same limits as rows.

0.25　0.06461, 0.11679, 0.15303, 0.17724, 0.19309, 0.20333

0.50　0.12528, 0.21930, 0.28217, 0.32301, 0.34914, 0.36571

0.75　0.17674, 0.30342, 0.38621, 0.43908, 0.47245, 0.49337

1.00　0.21930, 0.37135, 0.46911, 0.53082, 0.56941, 0.59341

1.25　0.25404, 0.42576, 0.53483, 0.60308, 0.64547, 0.67168

1.50　0.28217, 0.46911, 0.58674, 0.65986, 0.70504, 0.73286

Distinct rates explain the asymmetry. Negative dependence lowers the first value below the independent 0.0870.

### 9.18　相同 t 边际下比较两种 Copula / Two copulas with identical t margins

题 / Q p. 216　独立解答 / Further

**两个图的边际均为 t₄，左图因共用随机尺度，在同侧极端区域出现更多点。右图高斯 Copula 的渐近尾部依赖为 0。**

在空白 Excel 工作表第 2 行令 A2=NORM.S.INV(RAND())，B2=0.5*A2+SQRT(0.75)*NORM.S.INV(RAND())，C2=CHISQ.INV(RAND(),4)。第一组 D2=A2*SQRT(4/C2)，E2=B2*SQRT(4/C2)。

第二组 F2=T.INV(NORM.S.DIST(A2,TRUE),4)，G2=T.INV(NORM.S.DIST(B2,TRUE),4)。填充至第 5001 行，固定为数值后对 D/E、F/G 分别画同尺度散点图。横纵各画 ±3.747 的 1% 尾线。

> 配套工作簿 Samples 表的 B/C、D/E 列分别保存两组固定抽样（第 8 至 5007 行），与附图相同。共同下尾、共同上尾计数分别为 12、12 和 4、4。次数随抽样变化。第一组理论尾依赖系数为 2F₅(−√(5/3))≈0.253。

**English**

On a blank Excel sheet draw A=NORM.S.INV(RAND()), B=0.5*A+SQRT(0.75)*NORM.S.INV(RAND()) and C=CHISQ.INV(RAND(),4). For the bivariate t plot, scale both A and B by √(4/C). For the Gaussian copula plot, map each Z through T.INV(NORM.S.DIST(Z,TRUE),4). Fill 5,000 rows, freeze values and plot both pairs with equal axes and ±3.747 tail guides.

The accompanying workbook stores the seeded draws in Samples!B8:C5007 and D8:E5007, respectively. The plotted sample has 12 joint lower and 12 joint upper extremes versus 4 and 4. Counts vary. The common scale gives limiting same-tail dependence 2F₅(−√(5/3))≈0.253, versus zero for the Gaussian copula.

![9.18](figures/9.18.svg)

### 9.19　共同因子相关性如何改变极端违约率 / Extreme default rate versus dependence

题 / Q p. 216　独立解答 / Further

**在 PD=1.2%、置信度 99.97% 下，ρ 越大，极端违约率越高，极限趋于 100%。**

用 q(ρ)=Φ[(−2.25713+3.43161√ρ)/√(1−ρ)]。选取 ρ 为 0、0.05、0.10、0.20、0.30、0.40、0.50、0.70、0.90 时，违约率分位分别为 1.20%、6.32%、10.83%、20.96%、32.59%、45.54%、59.47%、86.88%、99.92%。

令 t=√ρ，括号内函数对 t 的导数为 (3.43161−2.25713t)/(1−t²)^(3/2)，在 0≤t<1 恒正。

> 组合足够大可分散个体风险，但无法分散经济周期的共同冲击。ρ 为潜变量的相关性，违约指示变量的相关性通常不同。

**English**

With PD=1.2% and confidence 99.97%, q(ρ)=Φ[(−2.25713+3.43161√ρ)/√(1−ρ)]. At ρ=0, .05, .10, .20, .30, .40, .50, .70, .90 the percentages are 1.20, 6.32, 10.83, 20.96, 32.59, 45.54, 59.47, 86.88, 99.92. For t=√ρ, the inner derivative is (3.43161−2.25713t)/(1−t²)^(3/2)>0. The quantile tends to 100% as dependence approaches one. A large pool retains systematic risk.

![9.19](figures/9.19.svg)

### 9.20　用十五年样本拟合完整违约率分布 / Fitting the full default-rate distribution

题 / Q p. 216　独立解答 / Further

**PD≈6.4789%，ρ≈8.5940%。违约率 D 的 99.9% 分位约为 26.18%。**

将十五个百分数转成小数，求 zᵢ=Φ⁻¹(dᵢ)。据 (9.14)，zᵢ 的均值为 Φ⁻¹(PD)/√(1−ρ)，方差为 ρ/(1−ρ)。变换的雅可比与待估参数无关，故可用正态似然。样本平均 m=−1.585426，极大似然方差 v=Σ(zᵢ−m)²/15=0.09402045。由 ρ=v/(1+v)、PD=Φ(m/√(1+v)) 得估计。

分布可写成 D=Φ(−1.585426+0.306628 Z)，Z 为标准正态。于是 0<d<1 时累计概率为 Φ[(Φ⁻¹(d)+1.585426)/0.306628]。代入 Z 的 99.9% 分位 3.090232，得 D=0.261777。

> 十五个年度只能提供很有限的尾部证据。26.18% 是模型外推，实际样本中最高的 14% 并不会构成理论上限。

**English**

Apply zᵢ=Φ⁻¹(dᵢ) to all 15 rates. By (9.14), z has mean Φ⁻¹(PD)/√(1−ρ) and variance ρ/(1−ρ). Its transformation Jacobian is parameter-free, so use the normal likelihood. The MLE has m=−1.585426 and v=Σ(zᵢ−m)²/15=0.09402045. Thus ρ=v/(1+v)=8.5940% and PD=Φ(m/√(1+v))=6.4789%. The fitted rate is D=Φ(−1.585426+0.306628 Z) for standard normal Z, giving CDF Φ[(Φ⁻¹(d)+1.585426)/0.306628]. Substituting Z=3.090232 gives the 99.9th percentile 26.18%. This extrapolates beyond 15 observations.

## 10　估值与情景分析 / Valuation and Scenario Analysis

### 10.1　两年后股价超过 70 美元的概率 / Probability of exceeding $70 in two years

题 / Q p. 228　书末 / Key p. 719

**约 31.47%。**

按几何布朗运动模型，ln(S₂/50) 的均值为 (0.12−0.20²/2)×2=0.20，标准差为 0.20√2。阈值 ln(70/50)=0.33647，标准化后 z=(0.33647−0.20)/(0.20√2)=0.48250。上尾概率为 1−Φ(z)。

> 这是实际表现的预测，使用真实漂移 12%。若直接对价格采用正态分布，会漏掉复利和对数漂移修正。

**English**

Under geometric Brownian motion, ln(S₂/50) has mean (0.12−0.20²/2)×2=0.20 and standard deviation 0.20√2. The threshold is ln(70/50)=0.33647. Standardize to z=0.48250 and take the upper tail 1−Φ(z)=31.47%. A real-world forecast uses the 12% drift.

### 10.2　只有 5% 概率被超过的股价 / Price exceeded with 5% probability

题 / Q p. 228　书末 / Key p. 719

**约 97.25 美元。**

上尾 5% 即累计 95% 的分位点，z=Φ⁻¹(0.95)=1.644854。沿用 10.1 的对数收益均值 0.20、标准差 0.20√2，故 S₉₅=50 exp(0.20+0.20√2×1.644854)=97.2474。

> 若直接用 Φ⁻¹(0.05) 并加到均值上，会得到下尾分位点。阈值应高于中位数 50exp(0.2)。

**English**

A 5% upper tail means the 95th percentile. Using z=1.644854 and the log-return parameters from 10.1 gives 50 exp(0.20+0.20√2×1.644854)=$97.25. Adding the negative 5th-percentile z would select the wrong tail.

### 10.3　风险中性估值的依据 / Why risk-neutral valuation works

题 / Q p. 228　书末 / Key p. 719

**在无套利模型中，用等价鞅测度 Q 计算贴现后现金流的期望，可为可复制合约定价。**

若利率固定、期限 T、到期支付 H，则 V₀=exp(−rT)E_Q[H]。在 Q 下，无股息股票的预期增长率为 r。若交易组合能逐状态复制 H，二者价格必须相同，否则可买低卖高并抵消未来现金流。

> Q 是与市场价格一致的定价概率，实际投资者仍可厌恶风险。市场不完备时，不可复制风险的价格可能需要额外校准。

**English**

For constant r and terminal cash flow H, V₀=exp(−rT)E_Q[H]. Discounted tradable gains are martingales under Q, so a non-dividend stock grows at r in expectation. A replicating portfolio and its claim must have the same price by no arbitrage. Actual investors can be risk averse. Nonreplicable risks may require additional pricing assumptions.

### 10.4　股票指数的真实预期值与定价预期值 / Comparing real-world and pricing expectations

题 / Q p. 228　书末 / Key p. 719

**若股票风险溢价为正，真实世界 P 下的指数预期值通常更高。**

设 μ 为预期总回报率、q 为连续股息率。P 下的预期指数点位为 S₀exp[(μ−q)T]，Q 下为 S₀exp[(r−q)T]。两者之比为 exp[(μ−r)T]，正风险溢价使其大于 1。

> 这是对典型股权风险溢价的经济假设。若 μ=r 两者相等，若溢价为负方向可反转。

**English**

Let μ be expected total return and q the dividend yield. Expected index levels under P and Q are S₀exp[(μ−q)T] and S₀exp[(r−q)T]. Their ratio exp[(μ−r)T] exceeds one under the usual positive equity premium. Equality or a reversal is possible for a zero or negative premium.

### 10.5　两张互补违约合约反推利率与违约概率 / Complementary default claims

题 / Q p. 228　书末 / Key p. 719

**年复利无风险利率为 2.0408%，风险中性违约概率为 3.0612%。**

两张合约的事件互补，合计成本 3+95=98 美元，无论违约与否，一年末总支付 100。于是贴现因子 D=98/100=0.98，年利率 1/D−1=2/98。

违约腿价格 3=100D×Q(违约)，故概率为 3/98。存续概率 95/98，与前者之和为 1。

> 若采用连续复利，利率为 −ln(0.98)=2.0203%。这里隐含合约履约无风险且支付时点相同。

**English**

The claims together cost $98 and guarantee $100 in one year. Hence the discount factor is 0.98, the annually compounded rate is 100/98−1=2.0408%, and the continuous equivalent is −ln(0.98)=2.0203%. From 3=100×0.98×Q(default), the risk-neutral default probability is 3/98=3.0612%. Both legs must settle at the same date.

### 10.6　现金二元期权价格与实际获付概率 / Pricing a cash binary and forecasting payout

题 / Q p. 228　书末 / Key p. 719　· 口径核对 / Check

**现价约 10.66 美元，真实获付概率约 13.05%。**

T=0.25，σ√T=0.15。定义 d(b)=[ln(25/30)+(b−0.30²/2)×0.25]/0.15。用 b=r=0.03 得 d=−1.24048、Q(获付)=Φ(d)=0.1073995，价格为 100exp(−0.03×0.25)×0.1073995。

换成 b=μ=0.10，d=−1.12381，P(获付)=0.130547。

> 书末代入式在 25/30 前漏写 ln，数值实际用了对数。定价用 Q 并贴现，计算实际概率用 P。

**English**

Set d(b)=[ln(25/30)+(b−0.30²/2)×0.25]/0.15. With b=0.03, d=−1.24048 and Q(payout)=0.1073995, so the price is 100exp(−0.0075)×0.1073995=$10.66. With b=0.10, d=−1.12381 and P(payout)=13.05%. The logarithm is missing from the printed substitution but is necessary for the reported result.

### 10.7　为什么情景分析需要 P 和 Q / Combining P and Q in scenarios

题 / Q p. 228　书末 / Key p. 719

**用 P 确定一年后各市场状态的可能性，用 Q 在每个状态下重新估值剩余合约。**

第一步，在 P 下模拟至一年后的股价、利率、信用利差等。第二步，在每条路径的终点按剩余期限、当时曲线和波动率用 Q 定价，若统计含分配的总财富，还应按再投资假设把期内现金流折算到一年末。第三步，在这些组合价值上按 P 的权重取区间端点。

> 例子是一年后仍有一年存续期的期权。直接按此时内在价值结算会漏掉剩余时间价值。

**English**

Simulate market states through the one-year horizon under P. In each state use Q and the remaining maturity, curves and volatility to mark outstanding contracts. For total wealth, also carry interim cash flows to year-end under the reinvestment assumption. Take quantiles using the P scenario weights. Treating a still-live option as expired would omit time value.

### 10.8　均值回归的经济含义 / Mean reversion

题 / Q p. 228　书末 / Key p. 719

**变量偏离长期水平时，条件期望具有把它拉回的方向，实际路径依旧随机。**

例如 dX=κ(θ−X)dt+σdW，κ>0。高于 θ 时漂移为负，低于 θ 时为正。条件均值 E[Xₜ]=θ+(X₀−θ)exp(−κt)，偏差减半所需时间为 ln(2)/κ。

> 均值回归不保证下一步反向，也不保证历史均值永远不变。利率或商品价格情景需检查结构性变化。

**English**

For dX=κ(θ−X)dt+σdW with κ>0, drift points down above θ and up below θ. Expected Xₜ is θ+(X₀−θ)exp(−κt), so the deviation half-life is ln(2)/κ. A random shock can still move the process farther away. The target level may change over time.

### 10.9　Girsanov 定理在估值中的含义 / Girsanov's theorem in pricing

题 / Q p. 228　书末 / Key p. 719

**满足适当可积条件时，可通过等价换测度改变布朗扩散的漂移，同时保留瞬时扩散系数。**

在 P 下 dS/S=μdt+σdW_P。对无股息股票，令 θ=(μ−r)/σ，构造使 dW_Q=dW_P+θdt 成为 Q 下布朗增量的测度。代回得 dS/S=(μ−σθ)dt+σdW_Q=rdt+σdW_Q。

> 这里不变的是同一状态的瞬时扩散项。历史实现波动率与市场隐含波动率仍可能不同，尤其在随机波动率模型下。

**English**

Under suitable integrability conditions an equivalent measure changes Brownian drift while preserving the local diffusion coefficient. Start with dS/S=μdt+σdW_P. For a non-dividend stock set θ=(μ−r)/σ and choose Q so dW_Q=dW_P+θdt is Brownian under Q. Substitution gives dS/S=rdt+σdW_Q. This result does not equate observed implied and realized volatilities.

### 10.10　18 个月后跌破 30 美元的概率 / Probability of finishing below $30

题 / Q p. 229　独立解答 / Further

**约 10.98%。**

用 T=1.5 年。对数收益的均值为 (0.09−0.25²/2)×1.5=0.088125，标准差为 0.25√1.5=0.306186。下尾标准分为 [ln(30/40)−0.088125]/0.306186=−1.22738，代入 Φ 得 0.10984。

> 这里问终点价格。若改问存续期间是否曾跌破 30，需计算首次触及概率，答案会不同。

**English**

For T=1.5 years, log returns have mean (0.09−0.25²/2)×1.5=0.088125 and standard deviation 0.25√1.5=0.306186. Thus Φ([ln(30/40)−0.088125]/0.306186)=Φ(−1.22738)=10.98%. A first-passage question would also count paths that recover before maturity.

### 10.11　持有一万股的半年价值下分位 / One-percent lower value of a stock position

题 / Q p. 229　独立解答 / Further

**半年后组合价值的 1% 分位约为 593,250 美元，较当前 800,000 美元低约 206,750 美元。**

股数固定且组合价值随股价单调上升，可直接把股价的下分位乘股数。z₀.₀₁=−2.326348，单股下分位为 80exp[(0.08−0.20²/2)×0.5−2.326348×0.20√0.5]=59.32503 美元，乘 10,000。

> 题中最坏情景按分位定义，仍有 1% 的概率价值更低。206,750 美元是相对当前价值的损失分位。

**English**

The position is monotone in the stock. Its lower 1% share-price quantile is 80exp[(0.08−0.20²/2)×0.5−2.326348×0.20√0.5]=$59.32503. Multiply by 10,000 for $593,250. The corresponding loss from $800,000 is $206,750. The quantile leaves a further 1% lower tail.

### 10.12　二元期权的现价与真实期望支付 / Binary value and actual expected payoff

题 / Q p. 229　独立解答 / Further

**期权现价约 281.41 美元，真实世界下三个月后的期望支付约 311.87 美元。**

令 d(b)=[ln(61/60)+(b−0.20²/2)×0.25]/0.10。用无风险利率 0.02，d=0.165293，Q(获付)=0.565643，故价格为 500exp(−0.005)×0.565643。

用真实漂移 0.08，d=0.315293，P(获付)≈0.62373041。期望到期支付为 500×0.62373041≈311.8652 美元。

> 第二问要求未来现金流的均值，不再折现。Q 下未贴现期望为 282.82 美元，亦不同于两问的结果。

**English**

Set d(b)=[ln(61/60)+(b−0.20²/2)×0.25]/0.10. With b=0.02, d=0.165293 and Q(payout)=0.565643, giving a price of 500exp(−0.005)×0.565643=$281.41. With b=0.08, d=0.315293 and P(payout)≈0.62373041. The real expected payment at maturity is 500×0.62373041≈$311.8652, or $311.87, with no discounting in that expectation.

## 11　风险价值与预期短缺 / Value at Risk and Expected Shortfall

### 11.1　VaR 与 ES 衡量的损失有何不同 / What do VaR and ES measure?

题 / Q p. 254　书末 / Key p. 720

**VaR 给出损失分位点。ES 衡量最差一段概率内的平均损失，对尾部严重程度更敏感，且满足次可加性。**

令正数表示损失，VaRₐ 是使累计概率至少为 a 的最小损失值。ESₐ=∫ₐ¹ VaRᵤ du/(1−a)。在连续且分位点无概率质量时，也可按超过 VaR 的条件均值理解。

> ES(X+Y)≤ES(X)+ES(Y)。一般分布的 VaR 可能违反该式。离散损失在分位点有跳跃时，平均时只截取凑足尾概率所需的部分。

**English**

For positive losses, VaR at a is the lowest threshold reaching cumulative probability a. ES averages the quantile function from a to 1 and divides the integral by 1−a. It accounts for tail severity and satisfies ES(X+Y)≤ES(X)+ES(Y), which VaR can violate. With atoms include only the boundary mass needed to fill the tail.

### 11.2　分位点权重与次可加性 / Quantile weights and subadditivity

题 / Q p. 254　书末 / Key p. 720

**按损失从小到大排列分位，谱风险度量的标准权重非负、积分为 1，并随分位水平非递减。**

尽量避免给更坏损失更低的权重。ES 的权重在阈值前为零、阈值后为 1/(1−a)，满足条件。更一般的非递减阶梯权重可拆成若干 ES 的非负混合，因此保留次可加性。

> 非递减允许一段内权重相等。VaR 把全部权重给单一分位，越过该点权重又降为零。

**English**

For increasing loss quantiles, use nonnegative weights integrating to one and nondecreasing in quantile level. ES uses zero below a and 1/(1−a) above it. Increasing step weights can be represented by nonnegative mixtures of ES measures, preserving subadditivity. VaR concentrates weight at one percentile and ignores worse ones.

### 11.3　如何解释基金单月 95% VaR / Interpreting a fund's one-month 95% VaR

题 / Q p. 254　书末 / Key p. 720

**对 10 万美元的投资，单月 95% 损失分位为 6,000 美元。**

按持有比例分摊风险，100,000×6%=6,000。若预测损失分布连续，约 5% 的月份损失超过这一数额。若分位点有概率质量，严格超过的概率可能低于 5%。

> 这是单月的概率陈述。无法据此断言最坏只亏 6,000 美元，也无法推出坏月份的平均亏损。

**English**

A proportional $100,000 holding has a 95th loss percentile of $100,000×6%=$6,000 over a month. Under a continuous model about 5% of months exceed it. With an atom, strict exceedance may be less frequent. Neither the maximum loss nor the conditional tail average is given.

### 11.4　如何解释基金单月 95% ES / Interpreting a fund's one-month 95% ES

题 / Q p. 254　书末 / Key p. 720

**对 10 万美元的投资，最差 5% 月份内的平均损失为 6,000 美元。**

按比例缩放 ES，100,000×6%=6,000。设情景等概率，按损失降序排列 1,000 个模拟月份，取最差 50 个损失的平均值，即可对应这项指标。

> 若最差 5% 的损失并非完全相等，其中就会有高于和低于均值的情形。单凭这个数不能得出 95% VaR 或超过 6,000 美元的概率。

**English**

The mean loss over the worst 5% of months is $100,000×6%=$6,000. In 1,000 equally likely months this is the average of the 50 largest losses. Losses within that group can vary. ES alone does not reveal the 95th percentile or the probability of exceeding $6,000.

### 11.5　低频大损失为什么使 VaR 失去次可加性 / Rare losses and subadditivity

题 / Q p. 254　书末 / Key p. 720

**单位为百万美元。（a）单项 VaR=1。（b）单项 ES=9.1。（c）组合 VaR=11。（d）组合 ES=11.0729。（e）仅 ES 满足本例的次可加性。**

单项损失为 1 的概率是 99.1%，已经覆盖 99% 分位。最坏 1% 中有 0.9% 亏 10、0.1% 亏 1，故 ES=(0.009×10+0.001×1)/0.01。

独立时，组合亏 2、11、20 的概率分别为 0.991²=0.982081、2×0.009×0.991=0.017838、0.009²=0.000081。到 2 还不满 99%，到 11 已超过。ES=(0.000081×20+0.009919×11)/0.01。

> 比较 11>1+1，而 11.0729<9.1+9.1。合并后至少一次重损的概率跨过 1% 门槛，VaR 出现跳变。

**English**

In USD millions, (a) a single loss of 1 has probability 0.991, giving VaR=1. (b) ES=(0.009×10+0.001×1)/0.01=9.1. Independent portfolio losses 2, 11, 20 have probabilities 0.982081, 0.017838, 0.000081. (c) Cumulative probability crosses 99% at 11. (d) ES=(0.000081×20+0.009919×11)/0.01=11.0729. (e) VaR violates subadditivity because 11>2. ES satisfies it since 11.0729<18.2. The combined chance of a large loss exceeds 1%.

### 11.6　正态损益的持有期与置信度 / Normal VaR by horizon and confidence

题 / Q p. 254　书末 / Key p. 720

**单位为百万美元。（a）3.920。 （b）8.765。 （c）10.404。**

单日均值为零、标准差为 2，独立同分布时 T 日损失标准差为 2√T。97.5% 和 99% 的正态分位分别为 1.959964 与 2.326348。依次计算 2×1.959964、2√5×1.959964、2√5×2.326348。

> 延长持有期改变的是标准差，提高置信度改变的是分位倍数。中间保留足够精度可避免把五日 99% 结果提前舍入。

**English**

With zero mean and independent normal daily changes, T-day loss volatility is 2√T million dollars. Quantiles are 1.959964 and 2.326348. Thus (a) 2×1.959964=3.920, (b) 2√5×1.959964=8.765, (c) 2√5×2.326348=10.404, in USD millions. Horizon and confidence enter separately.

### 11.7　正自相关如何放大五日 VaR / Positive serial dependence and five-day VaR

题 / Q p. 255　书末 / Key p. 720

**单位为百万美元。（a）单日仍为 3.920。（b）五日 97.5% 变成 9.956。（c）五日 99% 变成 11.818。**

假定多日损益联合正态，按书中 AR(1) 设定，第 k 阶相关为 0.16ᵏ。五日方差相对单日的倍数是 5+2(4×0.16+3×0.16²+2×0.16³+0.16⁴)=6.45129472。五日标准差为 2√6.45129472=5.07988。分别乘 1.959964 和 2.326348。

> 单日边际分布未变，跨日协方差使累计风险增加。若只知道一阶相关，仍须对更高阶相关作假设。

**English**

Assume jointly normal changes with lag-k correlation 0.16ᵏ as in the book. The five-day variance multiplier becomes 5+2(4×0.16+3×0.16²+2×0.16³+0.16⁴)=6.45129472. Five-day volatility is 5.07988 million. In USD millions, (a) the one-day result stays 3.920. Multiplying by 1.959964 and 2.326348 gives (b) 9.956 and (c) 11.818. A lag-one estimate alone does not determine all higher lags.

### 11.8　边际、增量和成分 VaR / Marginal, incremental and component VaR

题 / Q p. 255　书末 / Key p. 720

**边际衡量微小加仓的斜率，增量衡量一整笔变化的影响，成分用于分摊现有总风险。**

写总风险为 V(w)。边际 Mᵢ=∂V/∂wᵢ，故小幅加仓 Δwᵢ 的影响约为 MᵢΔwᵢ。删除现有第 i 项对应的增量是 V(w)−V(w−wᵢeᵢ)。成分 Cᵢ=wᵢMᵢ。若 V 可微且一次齐次，欧拉定理给 ΣCᵢ=V。

> 当风险随头寸非线性变化时，整笔删除的增量一般不等于成分。负成分可提示该仓位有对冲效果。

**English**

For total V(w), marginal VaR is ∂V/∂wᵢ, the local slope. Incremental VaR for an existing position is V(w)−V(w−wᵢeᵢ), a finite removal effect. Component VaR is wᵢ∂V/∂wᵢ. For differentiable degree-one homogeneous V, Euler's theorem makes components sum to V. Finite increments generally do not add up this way.

### 11.9　1,000 天出现 17 次超越的单侧检验 / One-sided test of 17 exceptions

题 / Q p. 255　书末 / Key p. 720

**单侧 p 值约 2.639%，在 5% 显著性水平拒绝模型。**

原假设下每天独立地以 1% 概率超越 VaR，故 X∼Binomial(1000,0.01)，期望为 10 次。观察到 17 次，向上检验算 P(X≥17)=1−P(X≤16)=0.026391。可用 1−BINOM.DIST(16,1000,0.01,TRUE)。

> 尾概率包含恰好 17 次。该检验只针对超越过多，另须检查是否存在连续超越和损益定义差异。

**English**

Under independent correct 99% VaR forecasts, X∼Binomial(1000,0.01) with mean 10. The one-sided p-value is P(X≥17)=1−P(X≤16)=0.026391. Reject at 5%. Include exactly 17 in the tail. This test targets excess exceptions, leaving serial clustering to a separate check.

### 11.10　超越事件成串出现意味着什么 / Bunching of exceptions

题 / Q p. 255　书末 / Key p. 720

**聚集是指超越集中在某些相邻日期，超越的时点表现出依赖。**

令 Iₜ 表示当天是否突破 VaR。统计超越后次日再次超越的频率 p₁₁，与正常日后出现超越的频率 p₀₁ 比较。若 p₁₁ 显著偏高，说明上次超越对下一次有预测力。可用 Christoffersen 独立性检验。

> 即使 1,000 天恰有 10 次超越，若都挤在两周内，也可能说明模型没及时跟上波动率上升。重叠持有期同样会制造相关。

**English**

Bunching means exceptions cluster in time. Compare the next-day exception probability after an exception, p₁₁, with that after a nonexception, p₀₁. An elevated p₁₁ suggests dependence and can be tested using Christoffersen's independence test. Even a correct total count can mask slow volatility updates. Overlapping horizons may also induce dependence.

### 11.11　推导含自相关的时间缩放式 / Deriving equation (11.5)

题 / Q p. 255　书末 / Key p. 720

**式 (11.5) 为 σT=σ√[T+2Σₖ₌₁至T−1(T−k)ρᵏ]。**

设 T 日累计变化 S=ΣᵢΔPᵢ，每日方差 σ²，滞后 k 日的协方差 σ²ρᵏ。展开 Var(S)=Σᵢ Var(ΔPᵢ)+2Σᵢ<ⱼ Cov(ΔPᵢ,ΔPⱼ)。对角线贡献 Tσ²。

固定滞后 k，配对为 (1,1+k) 一直到 (T−k,T)，共有 T−k 对。按滞后汇总得 Var(S)=σ²[T+2(T−1)ρ+2(T−2)ρ²+…+2ρ^(T−1)]，开方即得。

> ρ=0 时退回 σ√T，T=1 时退回 σ。一般自相关结构可用实测的 ρₖ 替换 ρᵏ。

**English**

Let S be the sum of T daily changes with variance σ² and lag-k covariance σ²ρᵏ. Expanding Var(S) gives T diagonal terms and twice the sum over distinct unordered pairs. Lag k occurs T−k times, from (1,1+k) through (T−k,T). Thus SD(S)=σ√[T+2∑(T−k)ρᵏ], summing k=1,…,T−1. This gives σ√T at ρ=0. With another dependence law substitute the actual lag correlations.

### 11.12　三个月的 98% VaR 与 ES / Three-month 98% normal VaR and ES

题 / Q p. 255　书末 / Key p. 720

**VaR 约 711.44 万美元，ES 约 838.63 万美元。**

以百万美元计，月度零均值正态损益相互独立，故季度 σ=2√3=3.46410。z=Φ⁻¹(0.98)=2.053749。VaR=σz=7.11439。由于 ∫从 z 到无穷 xφ(x)dx=φ(z)，尾部均值 ES=σφ(z)/0.02=8.38627。

> φ 是标准正态密度，Φ 是累积分布。ES 用尾部总概率 0.02 归一化，结果应高于 VaR。

**English**

Assume independent zero-mean monthly changes. Quarterly σ=2√3=3.46410 million and z=Φ⁻¹(0.98)=2.053749. VaR=σz=$7.11439 million. Since the integral of xφ(x) above z equals φ(z), ES=σφ(z)/0.02=$8.38627 million. φ is the standard normal density.

### 11.13　含盈利情形的离散组合尾部 / Discrete tails with possible gains

题 / Q p. 255　独立解答 / Further

**单位为百万美元。（a）单项 VaR=1。（b）单项 ES=8.2。（c）组合 VaR=9。（d）组合 ES=9.416。（e）VaR 违反次可加性，ES 满足。**

单项损失 −1、1、10 的概率依次是 0.94、0.02、0.04，累计到 1 时为 0.96。最坏 5% 取全部 4% 的大损和 1% 的小损，ES=(0.04×10+0.01×1)/0.05。

两项独立，组合损失 −2、0、2、9、11、20 的概率依次为 0.8836、0.0376、0.0004、0.0752、0.0016、0.0016。例如净亏 9 对应两种排列，概率为 2×0.94×0.04=0.0752。累计到 2 为 0.9216，到 9 为 0.9968。最差 5% 的均值为 (0.0016×20+0.0016×11+0.0468×9)/0.05。

> 9>1+1，但 9.416<8.2+8.2。盈利 1 必须记成损失 −1。组合中一项亏 10 另一项赚 1，净亏为 9。

**English**

In USD millions, individual losses −1, 1, 10 have probabilities .94, .02, .04. (a) VaR=1 since cumulative probability reaches .96. (b) ES=(.04×10+.01×1)/.05=8.2.

Independent combined losses −2, 0, 2, 9, 11, 20 have probabilities .8836, .0376, .0004, .0752, .0016, .0016. For instance, a loss of 9 arises in two orders and has probability 2×.94×.04=.0752. (c) The CDF jumps from .9216 to .9968 at 9, so VaR=9. (d) ES=(.0016×20+.0016×11+.0468×9)/.05=9.416. (e) VaR violates subadditivity since 9>2. ES satisfies it since 9.416<16.4.

### 11.14　修正已按平方根法算出的十日 VaR / Correcting an existing ten-day VaR

题 / Q p. 255　独立解答 / Further

**约 222.87 万美元，比原先 200 万高约 11.43%。**

原数字已乘 √10，先反推单日 VaR 为 2/√10 百万美元。假设滞后 k 相关为 0.12ᵏ，则 A=10+2Σₖ₌₁至9(10−k)0.12ᵏ=12.417355。修正为 2√(A/10)=2.228664 百万美元。

> 直接把 200 万再乘 √A 会重复计入持有期。此处假设零均值、联合正态且每日方差相同。

**English**

The quoted $2 million already includes √10, so the daily VaR is 2/√10 million. Under the book's AR(1) and zero-mean Gaussian assumptions, A=10+2∑(10−k)0.12ᵏ=12.417355 over k=1,…,9. Adjusted VaR is 2√(A/10)=$2.228664 million, about 11.43% higher.

### 11.15　Kupiec 双侧回测 15 次超越 / Kupiec test with 15 exceptions

题 / Q p. 255　独立解答 / Further

**似然比统计量约 2.189，p≈0.139。在 5% 水平不拒绝覆盖率正确的假设。**

理论超越率 p=0.01，观测值 p̂=15/1000=0.015。比较无约束与原假设下的二项似然，LR=2[15ln(0.015/0.01)+985ln(0.985/0.99)]=2.18925。渐近参考分布为自由度 1 的卡方，95% 临界值为 3.841。

> 异常多与异常少都会增大 LR。统计量已同时考虑两个方向，用卡方上尾概率即可，无需再乘 2。不拒绝不代表模型整体已验证。

**English**

Test p=0.01 against the unrestricted estimate p̂=0.015. The likelihood-ratio statistic is 2[15ln(0.015/0.01)+985ln(0.985/0.99)]=2.18925. The χ²(1) upper-tail probability is 0.139 and the 5% critical value is 3.841. Do not reject coverage. Both directions are built into the statistic, so do not double the p-value.

### 11.16　带正预期收益的季度损失尾部 / Quarterly tails with positive expected P&L

题 / Q p. 255　独立解答 / Further

**99.5% VaR 约 722.75 万美元，ES 约 817.58 万美元。**

以百万美元计，季度价值变化均值为 +0.5，损失 L=−ΔP 的均值为 −0.5、标准差为 3。z=Φ⁻¹(0.995)=2.575829。VaR=−0.5+3z=7.22749，ES=−0.5+3φ(z)/0.005≈8.1758458。

> 题中参数已经对应三个月，毋须再乘 √3。把平均盈利直接加到损失分位会高估 100 万美元。

**English**

In USD millions the loss L=−ΔP has mean −0.5 and standard deviation 3. With z=Φ⁻¹(0.995)=2.575829, VaR=−0.5+3z=7.22749 and ES=−0.5+3φ(z)/0.005≈8.1758458. Both inputs are already quarterly. Reversing the mean incorrectly adds $1 million.

### 11.17　同一 95% VaR 下的两种 99% VaR / Two 99% VaRs from one 95% observation

题 / Q p. 255　独立解答 / Further

**（a）正态约为 1,414.32 万美元。（b）幂律约为 1,709.98 万美元。**

以百万美元计，已知一个月 VaR₉₅=10。正态零均值下按式 (11.6) 得 VaR₉₉=10×Φ⁻¹(0.99)/Φ⁻¹(0.95)=14.1432。幂律 P(L>x)=Kx⁻³，消去 K 得 VaR₉₉=10(0.05/0.01)^(1/3)=17.0998。

> 与题 8.23 相同。两者相差约 296 万美元，表明从较浅尾部外推时，分布假设本身会形成模型风险。

**English**

Given monthly VaR₉₅=$10 million, (a) zero-mean normal scaling gives 10×Φ⁻¹(0.99)/Φ⁻¹(0.95)=$14.1432 million. (b) Cancel K in P(L>x)=Kx⁻³ to get 10(0.05/0.01)^(1/3)=$17.0998 million. As in 8.23, about $2.96 million of difference comes from the tail assumption.

## 12　历史模拟与极值理论 / Historical Simulation and Extreme Value Theory

### 12.1　500 日历史模拟依赖什么假设 / What does a 500-day historical simulation assume?

题 / Q p. 277　书末 / Key p. 721

**过去 500 个交易日的联合市场冲击要能代表下一个交易日面临的风险。**

取 501 个收盘水平生成 500 组同步变化。把每组价格、汇率等变化施加到今天的头寸上，逐情景重估，每组赋予 1/500 的概率。这样保留了历史同日因子的联动。

> 隐含假设是风险因子的联合变化分布足够稳定。若今天已进入不同波动环境，历史高低波动日等权可能低估或高估尾部。

**English**

The past 500 joint shocks must reasonably represent tomorrow's distribution. Derive simultaneous changes from 501 closing levels, revalue today's positions under each shock and give each scenario probability 1/500. This preserves same-day cross-factor dependence but may fail after a volatility regime shift.

### 12.2　证明衰减参数趋于 1 时恢复等权 / Equal weights in the limit

题 / Q p. 277　书末 / Key p. 721

**任一历史日的归一化权重都趋于 1/n。**

按时间先后编号，wᵢ=λ^(n−i)(1−λ)/(1−λⁿ)。利用 1−λⁿ=(1−λ)(1+λ+…+λⁿ⁻¹) 约掉共同因子。令 λ 趋于 1，分子趋于 1，分母 n 项各趋于 1。

> 若最新日编作 1，指数改成 i−1，极限不变。直接代入原式会出现 0/0。

**English**

Index days oldest first. Cancel 1−λ in wᵢ=λ^(n−i)(1−λ)/(1−λⁿ), leaving λ^(n−i)/(1+λ+…+λⁿ⁻¹). As λ approaches one the numerator tends to one and all n terms in the denominator tend to one. Thus wᵢ→1/n. Reversing the day numbering gives the same limit.

### 12.3　历史分位点的标准误 / Standard error of a historical quantile

题 / Q p. 277　书末 / Key p. 721

**约 0.6892 百万美元，即约 68.92 万美元。**

用 §12.2 的渐近标准误 SE=√[q(1−q)/n]/f(x)。代入 q=0.95、n=1000、f(5)=0.01，得 √(0.95×0.05/1000)/0.01=0.6892。

> 密度的单位是每百万美元。尾部密度越低，小幅概率误差折算成的金额误差越大。VaR 估计值 5 的作用是确定密度的取值点。

**English**

Apply SE=√[q(1−q)/n]/f(x). At the estimated $5 million quantile, density is 0.01 per million. Hence √(0.95×0.05/1000)/0.01=0.6892 million dollars. Low tail density turns a small probability error into a large dollar error.

### 12.4　复算原四指数持仓的 95% 与 97% 尾部 / Checking 95% and 97% historical risk

题 / Q p. 277　书末 / Key p. 721　· 口径核对 / Check

**（a）95% VaR 为 163,620 美元。（b）95% ES 约 330,360 美元，书末的 320,360 有误。（c）97% VaR 为 229,683 美元。（d）97% ES 为 428,667 美元。**

对原表 1. Data 的 D、H、L、P 列求 500 组美元简单收益，以千美元头寸 w=(4000,3000,1000,2000) 算 Lᵢ=−wᵀrᵢ，降序排列。

按 §12.1 及书末约定，95% 取第 25 大和前 24 大均值，后者为 7928.63152/24=330.35965 千美元。97% 取第 15 大和前 14 大均值，后者为 6001.33585/14=428.66685 千美元。

> 在第 3 张表直接核对 AVERAGE(B2:B25)。若改为平均前 25 大会得到 323,690 美元，也得不出书末数值。教材采用的离散样本约定与完整尾部积分有区别。

**English**

Compute USD simple returns from columns D,H,L,P of 1. Data. Sort 500 losses −wᵀr using w=(4000,3000,1000,2000) in USD thousands. At 95%, (a) rank 25 gives $163,620 and (b) the top 24 average 7928.63152/24 thousand, or $330,360. Sheet 3 AVERAGE(B2:B25) disagrees with the book's $320,360. Including rank 25 instead gives $323,690. At 97%, (c) rank 15 gives $229,683 and (d) the top 14 average 6001.33585/14 thousand, or $428,667.

### 12.5　四个指数等额持仓的历史模拟 / Equal positions in the four indices

题 / Q p. 277　书末 / Key p. 721

**一日 99% VaR 为 394,437 美元，ES 为 693,536 美元。**

四个头寸各 250 万美元。第 2 张表 G 列是固定值。将 L2:O2 各改为 2500，把第 1 张表 D504、H504、L504、P504 的期末水平按顺序填入第 2 张表 B502:E502。将 I2 改为 =10000-SUMPRODUCT(L$2:O$2,B2:E2/B$502:E$502) 并填至 I501。对每个共同交易日 i 相当于算 Lᵢ=−2,500,000×Σⱼ rᵢⱼ。最大五项依次约为 934,489、751,823、623,803、464,031、394,437 美元。500×1%=5，按题解取第 5 大作 VaR，前 4 大均值作 ES。

> 调仓后须重新排序。原表的一些列是静态数值，仅改持仓可能不会联动。若把第 5 大也计入尾均值，会得到约 633,716 美元。

**English**

Set L2:O2 on sheet 2 to 2500 each. Column G is static. Enter the last levels from sheet 1 D504, H504, L504, P504 in sheet 2 B502:E502 in that order. Replace I2 with =10000-SUMPRODUCT(L$2:O$2,B2:E2/B$502:E$502) and fill to I501. In dollars, compute each loss as −$2,500,000 times the sum of the four simultaneous USD returns. The largest five are about $934,489, $751,823, $623,803, $464,031 and $394,437. For 500 observations the book uses rank 5 for 99% VaR, $394,437, and the top four average for ES, $693,536. Re-sort after changing positions. Averaging five would give $633,716.

### 12.6　指数加权历史模拟把 λ 降至 0.99 / Exponential weights with λ=0.99

题 / Q p. 277　书末 / Key p. 721

**一日 99% VaR 仍为 653,541 美元，ES 约为 884,559 美元，书末取约 884,560 美元。**

将第 4 张表 F2 改为 0.99。第 5 张表的权重是固定值，应将第 4 张表 A2:C501 复制为数值后按损失降序排列。按日期赋 wᵢ=(1−0.99)×0.99^(500−i)/(1−0.99⁵⁰⁰)，再将权重随损失一起排序。前三大为场景 427、429、424，损失为 922.48388、858.42349、653.54144 千美元，累计概率为 0.00483317、0.00976447、0.01445410。

第 3 项首次跨过 1%，所以它是 VaR。ES 用前两项全部权重及第三项的 0.01−0.00976447，乘损失相加后除以 0.01。

> 截取部分权重可使尾概率恰好为 1%。VaR 排名没变，最坏两天的总权重提高足以推高 ES。

**English**

Set F2 on sheet 4 to 0.99. Sheet 5 contains fixed weights, so copy sheet 4 A2:C501 as values and sort by descending loss. Attach weights (1−0.99)×0.99^(500−i)/(1−0.99⁵⁰⁰) before sorting. The largest losses of 922.48388, 858.42349 and 653.54144 thousand dollars have cumulative weights .00483317, .00976447, .01445410. Rank 3 crosses 1%, so VaR stays $653,541. Take both first weights and .01−.00976447 of the third, then divide the weighted loss by .01. ES is $884,559, about $884,560 in the key. Reweighting alters severity without changing the cutoff.

### 12.7　按组合损失波动率缩放，λ 改为 0.96 / Portfolio volatility scaling at λ=0.96

题 / Q p. 277　书末 / Key p. 721

**一日 99% VaR 为 596,180 美元，ES 为 812,948 美元。**

先按原持仓求 500 个损失，令 v₁ 为这些损失的样本方差。按 vᵢ₊₁=0.96vᵢ+0.04Lᵢ² 更新。在第 9 张表将 K1 改为 0.96，把 G2:G501 复制为数值后降序排列。该列用 Lᵢ√(v₅₀₀/vᵢ) 重新缩放。前五项依次为 1224.980、702.952、690.485、633.376、596.180 千美元。取第 5 项和前 4 项均值。

> 这里缩放的是组合损失。工作表 F 列使用 E501，即第 500 个情景的预测标准差。与逐因子缩放所用的下一日时间点有区别。

**English**

Initialize v₁ with the sample variance of 500 losses and update vᵢ₊₁=0.96vᵢ+0.04Lᵢ². Set K1 on sheet 9 to 0.96 and sort a values-only copy of G2:G501 by descending loss. The sheet uses adjusted losses Lᵢ√(v₅₀₀/vᵢ). The top five in USD thousands are 1224.980, 702.952, 690.485, 633.376 and 596.180. Rank 5 gives VaR $596,180. The first four average to ES $812,948. Use the portfolio's scenario-500 standard deviation in cell E501.

### 12.8　用广义帕累托分布估计超过 40 万的概率 / EVT probability above $400,000

题 / Q p. 277　书末 / Key p. 721

**约 0.00998，即 0.998%。**

以千美元计，阈值 u=160，超阈频率 25/500，拟合形状 ξ≈0.35413、尺度 β≈110.459。按式 (12.8)，P(L>400)=(25/500)[1+ξ(400−160)/β]^(−1/ξ)。超额为 240，代入即得。

> 括号部分只给已知超过 160 后再超出 240 的条件概率。若漏乘 25/500，结果放大 20 倍。

**English**

In USD thousands take u=160, ξ≈0.35413, β≈110.459. Of 500 observations, 25 exceed u. Multiply that frequency by the conditional excess survival probability, giving (25/500)[1+ξ(400−160)/β]^(−1/ξ)=0.00998, or 0.998%. Dropping the prefactor overstates the unconditional probability twentyfold.

### 12.9　EVT 的 97% 一日分位点 / EVT 97th percentile

题 / Q p. 277　书末 / Key p. 721　· 口径核对 / Check

**约 221,851 美元，书末取约 221,850 美元。**

令阈上概率 0.05，目标尾概率 0.03。解 0.03=0.05[1+ξ(x−160)/β]^(−1/ξ)，得 x=160+(β/ξ)[(0.05/0.03)^ξ−1]。以 ξ≈0.354135、β≈110.45936 代入得 221.851 千美元。

> 97% 分位高于 95% 的拟合阈值，适合用该尾部模型。若目标分位低于阈值对应的分位，需其他主体分布估计。

**English**

Equate the target tail 0.03 to 0.05[1+ξ(x−160)/β]^(−1/ξ). Then x=160+(β/ξ)[(0.05/0.03)^ξ−1]. With ξ≈0.354135 and β≈110.45936, the result is $221,851, approximately $221,850 in the book. This percentile lies above the fitted threshold, where the tail model applies.

### 12.10　把极值理论阈值从 160 降至 150 / Lowering the EVT threshold to 150

题 / Q p. 277　书末 / Key p. 722

**以千美元计，ξ 从约 0.3541 增至 0.3911，β 从 110.46 降至 100.13。（a）99% VaR、ES 约为 396.21、718.83。（b）99.9% 为 1130.00、1923.98。**

在第 11 张表设 E1=150，用 Solver 调整 E2（β）和 E3（ξ）使 E8 最大。要求 β>0 且各项 1+ξy/β>0。H2 输入置信度，E6、E7 给出 VaR 和 ES。

新阈值留下 28 个超额 y=L−150。固定位置为零，最大化 −28lnβ−(1+1/ξ)Σln(1+ξy/β)，得 ξ≈0.391125、β≈100.13304。令 p=28/500，代入 VaR=u+(β/ξ){[p/(1−q)]^ξ−1} 和 ES=(VaR+β−ξu)/(1−ξ)。

原 u=160 的对应 VaR、ES 在 99% 为 399.61、702.02，在 99.9% 为 1094.60、1778.08。新结果只有 99% VaR 略降，其余上升。

> 降阈值增加可拟合样本，也可能引入较不极端的数据。形状参数变大主要影响深尾外推。优化精度可引起数美元差异。

**English**

On sheet 11 set E1=150. Use Solver to maximize E8 over E2 (β) and E3 (ξ) with β>0 and 1+ξy/β>0 for each excess. H2 sets confidence and E6:E7 return VaR and ES.

In USD thousands, fit 28 excesses y=L−150 by maximizing −28lnβ−(1+1/ξ)Σln(1+ξy/β). Shape rises from .3541 to .391125 and scale falls from 110.46 to 100.133. With p=28/500 use V=u+(β/ξ){[p/(1−q)]^ξ−1} and ES=(V+β−ξu)/(1−ξ).

(a) At 99%, VaR/ES change from 399.61/702.02 to 396.21/718.83. (b) At 99.9%, they change from 1094.60/1778.08 to 1130.00/1923.98. Higher shape matters most in the deep tail. Solver tolerances account for small dollar differences.

### 12.11　对逐因子波动调整后的损失做 EVT / EVT after factor volatility adjustment

题 / Q p. 277　书末 / Key p. 722

**u=250 千美元时 ξ≈0.076888，β≈139.1445 千美元。99% VaR、ES 约为 506,314 和 678,397 美元，99.9% 约为 906,461 和 1,111,873 美元。超过 60 万美元的概率约 0.5617%。**

按表 12.7，分别以四列美元收益的样本方差初始化，按 vᵢ₊₁=0.94vᵢ+0.06rᵢ² 更新，再按 σ₅₀₁/σᵢ 缩放每个因子的第 i 次收益。组合成 500 个调整损失。取 28 个超过 250 的超额，以位置零做广义帕累托极大似然。可将第 8 张表 B2:B501 的数值复制到第 11 张表 B10:B509，设 E1=250，按 12.10 的方法重新拟合。

令 p=28/500。按 V=250+(β/ξ){[p/(1−q)]^ξ−1} 和 ES=(V+β−250ξ)/(1−ξ) 分别代入两个 q。超越概率为 p[1+ξ(600−250)/β]^(−1/ξ)。

> 须用第 8 张表的逐因子调整损失。第 10 张表按组合波动调整，输入不同。尾均值与书末相差约一美元属于拟合精度。

**English**

Start each USD return variance at its sample variance and update vᵢ₊₁=.94vᵢ+.06rᵢ². Scale each return by its σ₅₀₁/σᵢ and reconstruct losses as in Table 12.7. Copy sheet 8 B2:B501 as values to sheet 11 B10:B509, set E1=250 and refit as in 12.10. Fit a zero-location GPD to 28 excesses over 250 thousand dollars. This gives ξ=.076888, β=139.1445. With p=28/500, V=250+(β/ξ){[p/(1−q)]^ξ−1} and ES=(V+β−250ξ)/(1−ξ).

The 99% pair is $506,314/$678,397 and the 99.9% pair is $906,461/$1,111,873. The probability above $600,000 is p[1+350ξ/β]^(−1/ξ)=0.5617%. Use sheet 8 for factor scaling. A dollar of variation reflects solver precision.

### 12.12　97.5% VaR 估计值的 99% 置信区间 / 99% interval for estimated 97.5% VaR

题 / Q p. 278　独立解答 / Further　· 口径核对 / Check

**按教材例 12.1 的做法，区间约为 1,207.7 万至 1,392.3 万美元。**

金额以百万美元计。用近似正态分布在理论 97.5% 分位 6×1.959964=11.7598 处估密度 f=φ(1.959964)/6=0.00974084。标准误为 √(0.975×0.025/2000)/f=0.358394。

区间围绕实际 VaR 估计值 13 构造，中央 99% 的临界值为 2.575829。故 13±2.575829×0.358394=[12.0768,13.9232]。

> 若直接在经验值 13 处取密度 φ(13/6)/6=0.00635877，另一种代入法给 [11.5858,14.4142]。区别在密度估计位置。97.5% 描述损失分位，99% 描述估计不确定性。

**English**

Following Example 12.1 in USD millions, estimate density at the fitted normal quantile 6×1.959964=11.7598. Then f=φ(1.959964)/6=.00974084 and SE=√(.975×.025/2000)/f=.358394. Center the interval on the observed VaR, giving 13±2.575829×.358394=[12.0768,13.9232]. Evaluating density at 13 instead yields f=.00635877 and [11.5858,14.4142]. These use different density approximations. The interval confidence is distinct from the loss percentile.

### 12.13　把 100 万美元从标普转至日经后重算五组风险 / Shifting $1 million from US to Japanese equities

题 / Q p. 278　独立解答 / Further

**一日 99% 风险均下降。以下每对数字为 VaR / ES，单位均为千美元，箭头从原持仓指向新持仓。**

先由原表 1. Data 的 D、H、L、P 列求美元收益，用 w=(3000,3000,1000,3000) 重算 Lᵢ=−wᵀrᵢ。

（a）基本历史模拟取第 5 大损失与前 4 大均值。422.291 / 731.166 → 384.246 / 677.052。

（b）按日期赋权 wᵢ=0.005×0.995^(500−i)/(1−0.995⁵⁰⁰)。新组合前三大损失为 867.327、782.235、607.226，前两项累计权重 0.00758966，第 3 项取 0.00241034 凑足 1%。653.541 / 833.228 → 607.226 / 772.181。

（c）两法都用样本方差初始化，按 vᵢ₊₁=0.94vᵢ+0.06xᵢ² 更新，xᵢ 分别取指数收益或组合损失。逐因子以 σ₅₀₁/σᵢ 缩放各项收益后重算损失，566.492 / 705.855 → 482.692 / 648.687。组合方式重新估计新损失序列的 sᵢ，按 s₅₀₀/sᵢ 缩放损失，517.195 / 650.354 → 487.525 / 608.298。

（d）等权原始新损失中 25 项超过 160，重新拟合 GPD 得 ξ=0.31871、β≈104.9486。代入式 (12.9) 和 (12.10)，399.610 / 702.015 → 380.692 / 637.976。

> 新权重会改变各情景的损益及其排序。组合波动和极值参数都应重估。逐因子波动序列只依赖指数本身，可以复用。

**English**

Use USD returns from sheet 1 columns D,H,L,P and recompute losses −wᵀr with w=(3000,3000,1000,3000). All pairs below are one-day 99% VaR/ES in USD thousands, old → new.

(a) Rank 5 and the worst four mean give 422.291/731.166 → 384.246/677.052.

(b) Give day i weight .005×.995^(500−i)/(1−.995⁵⁰⁰). New losses rank 867.327, 782.235, 607.226. The first two consume .00758966, leaving .00241034 of rank 3 to fill the 1% tail. Results are 653.541/833.228 → 607.226/772.181.

(c) Start both EWMA procedures at sample variance and update vᵢ₊₁=.94vᵢ+.06xᵢ², using each index return or the portfolio loss as xᵢ. Scale each return by its σ₅₀₁/σᵢ to obtain 566.492/705.855 → 482.692/648.687. Refit loss volatility and scale by s₅₀₀/sᵢ for 517.195/650.354 → 487.525/608.298.

(d) Fit a GPD to 25 raw excesses over 160. Shape .31871 and scale 104.9486 in (12.9)–(12.10) give 399.610/702.015 → 380.692/637.976. The new positions lower all five pairs.

### 12.14　逐因子缩放后把 EVT 阈值设为 350 / EVT with threshold 350 after factor scaling

题 / Q p. 278　独立解答 / Further

**原持仓下估得 ξ≈0.12559、β≈136.665 千美元。99% VaR / ES 为 500,216 / 678,085 美元，99.9% 为 915,494 / 1,153,008 美元。**

依 §12.3.2 以 λ=0.94 调整各因子。500 个调整损失中有 14 项超过 350 千美元。对超额 y=L−350 拟合零位置广义帕累托分布，最大化 −14lnβ−(1+1/ξ)Σln(1+ξy/β)。设 p=14/500，代入 V=350+(β/ξ){[p/(1−q)]^ξ−1}、ES=(V+β−350ξ)/(1−ξ)。

相比未做 EVT 的 99% 结果 566,492 / 705,855 美元，两值都下降。相比题 12.11 的 u=250，99% ES 变化很小，但 99.9% ES 上升约 4.11 万美元。

> 阈值升高使超额个数从 28 减到 14，极端分位外推更受个别点影响。这里回到原组合，未沿用题 12.13 的改仓。

**English**

Use the original positions and λ=.94 per factor. Fourteen of 500 adjusted losses exceed $350,000. Fit a zero-location GPD to y=L−350 by maximizing −14lnβ−(1+1/ξ)Σln(1+ξy/β), obtaining ξ=.12559, β=136.665 thousand. With p=14/500 use V=350+(β/ξ){[p/(1−q)]^ξ−1} and ES=(V+β−350ξ)/(1−ξ).

At 99% VaR/ES are $500,216/$678,085 versus $566,492/$705,855 before EVT. At 99.9% they are $915,494/$1,153,008. Relative to u=250, 99% ES barely changes but 99.9% ES rises roughly $41,100. The exceedance count halves.

### 12.15　复核 λ=0.99 的加权尾均值 / Rechecking weighted-tail ES at λ=0.99

题 / Q p. 278　独立解答 / Further

**与题 12.6 使用同一组输入。99% VaR 约 653,541 美元，ES 约 884,559 美元。**

权重按历史日期算，wᵢ=0.01×0.99^(500−i)/(1−0.99⁵⁰⁰)。排完损失后，最差两天的概率分别约 0.00483317 和 0.00493130。二者合计 0.00976447，仍需约 0.00023553 才凑足 1%。因此 VaR 落在第 3 大损失。

用千美元数值核算，ES≈0.483317×922.484+0.493130×858.423+0.023553×653.541≈884.56。

> λ 由 0.995 降至 0.99 后，ES 由 833,228 美元提高约 5.13 万美元。这里改变的是场景权重，未缩放每个情景的损失幅度。

**English**

These inputs repeat 12.6. Date weights wᵢ=.01×.99^(500−i)/(1−.99⁵⁰⁰) on the worst two losses total .00976447, leaving .00023553 of the 1% tail to rank 3. Hence VaR is $653,541. In USD thousands, ES≈.483317×922.484+.493130×858.423+.023553×653.541≈884.56, or $884,559 at full precision. Lowering λ from .995 raises ES about $51,300 by changing probabilities alone.

### 12.16　将逐因子 EWMA 参数改为 0.92 / Changing factor EWMA to 0.92

题 / Q p. 278　独立解答 / Further

**一日 99% VaR 约 481,065 美元，ES 约 628,041 美元，均低于 λ=0.94 时的结果。**

第 6 张表 A2 改为 0.92。对每列美元收益用全期样本方差（分母 499）初始化，逐日更新 vᵢ₊₁=0.92vᵢ+0.08rᵢ²。将每个 rᵢ 乘本因子的 √(v₅₀₁/vᵢ)，再按原持仓合成损失。第 7 张表 B:E 是固定值，需把第 6 张表 I、P、W、AD 列的第 3–502 行复制为值至第 7 张表 B2:E501，再把 I2:I501 复制为数值后重新排序。排序前五项为 957.924、541.575、508.174、504.491、481.065 千美元。第 5 项为 VaR，前 4 项均值为 ES。

> 与原结果相比，VaR 下降约 85,427 美元，ES 下降约 77,814 美元。更小的 λ 使模型更依赖近期变化，方向由实际数据决定。

**English**

On sheet 6 set A2 to 0.92. Initialize each USD return series with its sample variance (divisor 499) and update vᵢ₊₁=.92vᵢ+.08rᵢ². Multiply each return by its own √(v₅₀₁/vᵢ), then apply original holdings. Sheet 7 columns B:E are static. Copy values from sheet 6 columns I, P, W, AD, rows 3–502, into sheet 7 B2:E501 and rank a values-only copy of I2:I501. The top five losses in USD thousands are 957.924, 541.575, 508.174, 504.491 and 481.065. Rank 5 gives VaR $481,065 and the top four mean gives ES $628,041. Falls of roughly $85,427 and $77,814 reflect this sample's recent volatility.

### 12.17　用纳斯达克数据比较等权与指数加权历史模拟 / NASDAQ equal and exponential historical simulation

题 / Q p. 278　独立解答 / Further　· 口径核对 / Check

**（a）一日 99% VaR 约 380,406 美元，ES 约 559,517 美元。（b）加权后为 373,079 和 473,368 美元。**

用 Nasdaq Data.xlsx 中 2016-04-18 至 2022-03-31 的 1501 个调整收盘价，以 3 月 31 日收盘为估计时点。生成 1500 个损失 Lᵢ=−10,000,000(Pᵢ/Pᵢ₋₁−1)。

（a）按书中 §12.1 的约定，取第 15 大和前 14 大均值。（b）原日期权重为 (1−0.995)×0.995^(1500−i)/(1−0.995¹⁵⁰⁰)。降序后累计至第 19 项约 0.00966927，第 20 项约 0.01050078。以第 20 大为 VaR，ES 只取其约 0.00033073 的概率，再与前 19 项加权损失合计除以 0.01。

> 最差三次集中于 2020 年 3 月。距估值日已约两年，加权让这些大跌的影响变小，故 ES 降幅比 VaR 明显。若按 3 月 31 日开盘前估计，删去当天收盘价后只余 1499 个收益。仍取第 15 大和前 14 大均值时等权结果不变，加权 VaR 不变，加权 ES 为 473,873 美元。

**English**

Use 1,501 adjusted closes from 18 April 2016 through 31 March 2022 in Nasdaq Data.xlsx. As of the last close, form 1,500 losses −$10m×(Pᵢ/Pᵢ₋₁−1). (a) Section 12.1 uses rank 15 and the top 14 mean for 99% VaR $380,406 and ES $559,517.

(b) Assign .005×.995^(1500−i)/(1−.995¹⁵⁰⁰) by date. Cumulative tail weights reach .00966927 at rank 19 and .01050078 at rank 20. Use rank 20 for VaR $373,079 and only .00033073 of its probability for ES $473,368. The three largest losses occurred in March 2020 and receive less weight, reducing ES substantially. Before the final close, excluding that day leaves 1,499 returns. Keeping rank 15 and the top 14 average, only the weighted ES changes, to $473,873.

## 13　模型构建法 / Model-Building Approach

### 13.1　两个等额头寸的五日风险 / Five-day risk of two equal positions

题 / Q p. 289　书末 / Key p. 722

**五日 97% VaR 约 6,781 美元，ES 约 8,178 美元。**

每个头寸的日损益标准差为 100,000×1%=1,000 美元。组合日方差等于 1,000²+1,000²+2×0.3×1,000²=2,600,000。假设日损益独立同分布、正态且均值为零，五日标准差为 √(5×2,600,000)=3,605.55。

标准正态 97% 分位数 z=1.880794，VaR=3,605.55z=6,781.30。以 φ 表示标准正态密度，ES=3,605.55φ(z)/0.03=8,177.62。

> 正相关增加组合方差，但相关系数低于 1，仍有分散收益。ES 是最差 3% 情形下的平均损失。

**English**

Each position has daily dollar SD 100,000×0.01=1,000. The portfolio variance is 2×1,000²+2×0.3×1,000²=2,600,000. For independent, identically distributed zero-mean normal daily changes, the five-day SD is √(5×2,600,000)=$3,605.55. At 97%, z=1.880794. VaR=z×3,605.55=$6,781.30 and ES=φ(z)×3,605.55/0.03=$8,177.62, using the standard normal density φ. ES averages losses in the worst 3%.

### 13.2　汇率百分比敏感度换算十日风险 / FX delta and ten-day VaR

题 / Q p. 290　书末 / Key p. 722

**十日 99% VaR 约 0.20083，单位与题中组合价值一致。**

设 x=ΔS/S₀，为用小数表示的汇率变动率。由式 13.1，ΔP≈3.9x，所以日标准差为 3.9×0.007=0.0273。忽略漂移，按独立正态日变化计算，十日标准差为 0.0273√10=0.08633，再乘 99% 分位数 2.326348。

> 3.9 已对应相对变化，汇率涨 1% 对应组合涨 0.039。题中没有给金额单位，若组合以百万美元计，VaR 就约为 20.08 万美元。

**English**

Let x=ΔS/S₀ in decimal form. Since ΔP≈3.9x, the daily SD is 3.9×0.007=0.0273. For independent zero-mean normal daily changes, ten-day 99% VaR=2.326348×√10×0.0273=0.20083 in the portfolio's value units. Do not multiply by spot again. A 1% FX rise already produces a change of 0.039.

### 13.3　汇率敞口的二阶近似 / Quadratic approximation for FX exposure

题 / Q p. 290　书末 / Key p. 722　· 口径核对 / Check

**按书末将两个导数都理解为对变动率求导，ΔP≈3.9x+2.15x²，x=ΔS/S₀。若 4.3 对应汇率水平的二阶导数，二次项须改为 2.15S₀²x²。**

在 x=0 附近展开 P(x)−P(0)≈P′(0)x+P″(0)x²/2。书末口径下 P′(0)=3.9、P″(0)=4.3，故二次项系数为 2.15。

题面写的是对汇率求二阶导数。若按字面，S=S₀(1+x)，故 d²P/dx²=S₀²d²P/dS²。题目没给 S₀，此时保留符号。

> 曲率项对上涨和下跌的贡献同号。比较交易系统中的 Delta 和 Gamma 前应确认它们究竟针对价格水平、变动率还是百分点。

**English**

Write x=ΔS/S₀. Expanding P(x) at zero gives ΔP≈P′(0)x+P″(0)x²/2. Taking both derivatives with respect to proportional moves, as the key does, gives 3.9x+2.15x². If 4.3 literally denotes d²P/dS², then S=S₀(1+x) gives d²P/dx²=4.3S₀², so the result is 3.9x+2.15S₀²x². Spot is unspecified. The curvature term contributes the same sign for either direction of move.

### 13.4　风险权重与风险敏感度如何配合 / Risk weights and sensitivities

题 / Q p. 290　书末 / Key p. 722

**风险权重确定因子要冲击多大，敏感度说明单位冲击会使组合价值变多少。两者相乘后得到带方向的金额敞口。**

若风险指标为 β 倍组合标准差，因子 i 的风险权重为 Wᵢ=βσᵢ。设日变化独立同分布、正态且均值为零，令 z=Φ⁻¹(c)。以日波动率计，T 日正态 VaR 对应 β=z√T，ES 对应 β=φ(z)√T/(1−c)，c 为置信水平。敏感度 δᵢ 是因子移动一单位引起的组合价值变化。令 wᵢ=Wᵢδᵢ、R 为相关矩阵，则组合风险为 √(wᵀRw)。

> 例如每升 1 个基点损失 800 美元，权重 12 个基点，对应带符号金额 −9,600 美元。股票按 1% 报敏感度时，权重也要以百分点计。

**English**

If the risk measure equals β times portfolio SD, factor i has weight Wᵢ=βσᵢ. For independent, identically distributed zero-mean normal daily changes, set z=Φ⁻¹(c). With daily σᵢ and horizon T, β=z√T for normal VaR or φ(z)√T/(1−c) for ES at confidence c. Sensitivity δᵢ is the signed change in value per unit factor move. Set wᵢ=δᵢWᵢ and aggregate as √(wᵀRw) with correlation matrix R. For instance, −$800 per basis point times 12 basis points gives −$9,600. Keep shock and sensitivity units consistent.

### 13.5　两个敏感度方向相反，缺少相关系数 / Opposite deltas and missing correlation

题 / Q p. 290　书末 / Key p. 722　· 口径核对 / Check

**沿用书末隐含的零相关假设，五日 90% VaR 约为 355.89 个金额单位。若相关系数未知，结果不能唯一确定。**

两项带符号日敞口为 6×20=120、−4×8=−32。设相关系数为 ρ，日方差为 120²+(−32)²+2ρ×120×(−32)=15,424−7,680ρ。

按零均值正态、跨日独立模型，五日 VaR=1.281552√[5(15,424−7,680ρ)]。取 ρ=0，日标准差为 124.1934，五日标准差为 277.7049。

> 同向移动的两个因子在这组头寸上会互相抵消。ρ 越大，组合风险越小。将负敏感度先取绝对值会把协方差项方向算反。

**English**

Signed daily exposures are 6×20=120 and −4×8=−32. Daily variance is 120²+32²−2ρ×120×32=15,424−7,680ρ. With independent, zero-mean normal daily changes, five-day 90% VaR is 1.281552√[5(15,424−7,680ρ)]. The key implicitly assumes ρ=0, giving daily SD 124.1934 and VaR 355.89 in value units. The question supplies no correlation, so other results are possible. Positive correlation helps offset these exposures.

### 13.6　为什么期权组合的线性 VaR 只是近似 / Why linear VaR is approximate for options

题 / Q p. 290　书末 / Key p. 723

**期权的 Delta 会随标的价格变动，固定 Delta 的模型忽略曲率，尤其容易错估大幅波动时的损失。**

单因子下 ΔP≈δΔS+Γ(ΔS)²/2。线性模型舍去第二项，即沿当前切线估值。即使 ΔS 正态，平方项也会引入非对称性，损益一般不再正态。

例如 Delta 接近零的卖出跨式组合，标的大涨或大跌都可能因负 Gamma 而亏损，线性法却会给出接近零的价格风险。

> 误差方向取决于头寸曲率。可用二阶近似或逐情景完整重估，并核对隐含波动率等其他风险因子是否纳入。

**English**

A local expansion gives ΔP≈δΔS+Γ(ΔS)²/2. Holding delta fixed drops curvature. Even a normal ΔS can produce skewed, non-normal P&L through its square. A nearly delta-neutral short straddle can lose on either large move because its gamma is negative, whereas a delta-only estimate gives little spot risk. The error depends on the sign of curvature. Use a second-order approximation or full revaluation and consider volatility shocks.

### 13.7　把外汇远期拆成两只零息债 / A currency forward as two zero-coupon bonds

题 / Q p. 290　书末 / Key p. 723

**美元计价的合约价值日变动标准差约 537.42 美元，十日 99% VaR 约 3,954 美元。**

六个月后收 100 万英镑、付 150 万美元，等价于做多英镑零息债和做空美元零息债。两腿美元现值的绝对值分别为 A=1,000,000×1.53e^(−0.05×0.5)=1,492,224.17，B=1,500,000e^(−0.05×0.5)=1,462,964.87。

令 a=0.0006A、b=0.0005B。由于两腿方向相反，日方差为 a²+b²−2×0.8ab=288,816.08，开方为 537.416。按零均值正态且跨日独立，十日 VaR=2.326348√10×537.416=3,953.53 美元。

> 英镑债波动率已按美元计，另加汇率波动会重复计算。书末约 3,960 美元来自分位数取 2.33 及中间取整。

**English**

The forward receives GBP 1m and pays USD 1.5m. Long the GBP bond with dollar PV A=1,530,000e^(−0.025)=$1,492,224.17 and short the USD bond with PV magnitude B=1,500,000e^(−0.025)=$1,462,964.87. Set a=0.0006A and b=0.0005B. Daily variance a²+b²−2×0.8ab=288,816.08 gives SD $537.416. With independent zero-mean normal daily changes, ten-day 99% VaR=2.326348√10×537.416=$3,953.53. Rounding z to 2.33 explains the key's roughly $3,960. The GBP bond volatility already includes currency risk.

### 13.8　四个股指改为等额投资 / Equal dollar allocations across four indices

题 / Q p. 290　书末 / Key p. 723

**一日 99% 风险，单位为美元。按历史日等权，VaR 从 279,222 降至 275,757，ES 从 319,894 降至 315,926。用 λ=0.94 的 EWMA，VaR 从 302,459 升至 313,219，ES 从 346,516 升至 358,844。**

按标普、富时、法国 CAC、日经顺序，将仓位从 (4,000,3,000,1,000,2,000) 调为 (2,500,2,500,2,500,2,500)，单位千美元。用作者表中 501 个美元指数水平算 500 组简单收益率 rₜ，每日重算损失 Lₜ=−wᵀrₜ。作者第 13 章模型表的 C3:F503 与配套第 12 章表的美元水平一致。

设 C 为收益协方差矩阵，则 v=wᵀCw。把 C←λC+(1−λ)rₜrₜᵀ 代入便得到下述组合方差递推，可省去逐对估计相关系数。

(a) 取 Lₜ 的总体标准差，分母为 500，得到 120.026→118.537 千美元。(b) 用该总体方差初始化，每天更新 v←0.94v+0.06Lₜ²，最后 √v 为 130.014→134.640 千美元。两种估计都按零均值正态模型，用标准差分别乘 2.326348 和 2.665214 得 VaR、ES。

> 持仓等额是资金分配规则，历史日等权是估计协方差的规则。近期的波动和相关性使这次调仓按两种模型得出了相反方向的风险变化。

**English**

In USD thousands change holdings from (4000,3000,1000,2000) to (2500,2500,2500,2500) in S&P, FTSE, CAC, Nikkei order. Use 500 simple USD return vectors from 501 levels and daily losses Lₜ=−wᵀrₜ. The author’s model-building workbook C3:F503 matches the supplied chapter 12 USD levels.

For covariance C, v=wᵀCw. Substituting C←λC+(1−λ)rₜrₜᵀ gives the scalar update below, incorporating every covariance. For one-day zero-mean normal 99% VaR and ES multiply SD by 2.326348 and 2.665214 respectively.

(a) Equal observation weights with divisor 500 give SD 120.026→118.537, VaR 279.222→275.757 and ES 319.894→315.926. (b) Starting from that population variance, update v←0.94v+0.06Lₜ² chronologically. SD becomes 130.014→134.640, VaR 302.459→313.219 and ES 346.516→358.844. Recent covariance patterns reverse the apparent benefit of equal dollar holdings.

### 13.9　EWMA 衰减系数由 0.94 提高到 0.97 / Raising EWMA lambda from 0.94 to 0.97

题 / Q p. 290　书末 / Key p. 723　· 口径核对 / Check

**原组合一日 99% VaR 从 302,459 升至 393,300 美元，ES 从 346,516 升至 450,590 美元。书末新 VaR 389,300 美元与原表和相应 ES 不符。**

保持原持仓 (4,3,1,2) 百万美元。对 500 组美元收益计算 Lₜ=−wᵀrₜ，用样本全期的总体方差初始化 v，分别取两种 λ（作者模型表 EWMA 页 N3），从最早一天更新至最后一天，v←λv+(1−λ)Lₜ²。预测日标准差由 130,014.43 升至 169,063.32 美元。

取 z=Φ⁻¹(0.99)，保留全精度计算 VaR=σz≈393,300.10、ES=σφ(z)/0.01≈450,589.97。也可以从书末 ES 反推同一标准差再核对 VaR。

> 提高 λ 会让较早的波动保留更久，最新一日的权重从 6% 减至 3%。本样本中预测波动上升，其他时间窗口中方向可能相反。

**English**

Keep the original USD million exposures (4,3,1,2). Set λ in cell N3 of the author’s EWMA sheet. Compute 500 daily losses Lₜ=−wᵀrₜ from USD returns and update v←λv+(1−λ)Lₜ² from the full population variance. Daily SD rises from $130,014.43 to $169,063.32. Use z=Φ⁻¹(.99), VaR=σz and ES=σφ(z)/.01 at full precision. The one-day 99% figures rise from $302,459 to $393,300 for VaR and $346,516 to $450,590 for ES. The key's new VaR of $389,300 conflicts with its ES. Check 450,590÷2.665214×2.326348≈393,300. Increasing λ halves the latest weight from 6% to 3% and keeps older shocks longer. The effect on risk depends on the data.

### 13.10　黄金与白银组合的分散收益 / Gold, silver and diversification

题 / Q p. 290　独立解答 / Further

**十日 97.5% VaR 约 63,219 美元，ES 约 75,406 美元。与两项单独风险之和相比，分别减少 7,438 和 8,871 美元，均下降 10.53%。**

黄金和白银的日金额标准差分别为 300,000×0.018=5,400、500,000×0.012=6,000。组合日标准差为 √(5,400²+6,000²+2×0.6×5,400×6,000)=10,200。按独立同分布的零均值正态日损益，十日标准差为 10,200√10=32,255.23。

取 z=1.959964，ES 系数 φ(z)/0.025=2.337803，得到 VaR=63,219.09、ES=75,406.37。将 10,200 换成两个单项标准差之和 11,400，单项 VaR 之和为 70,656.63、ES 之和为 84,277.71。分别相减即得节省金额。

> 用未分散的单项风险总和作分母。两个指标在此模型下都正比于标准差，所以减少比例同为 1−10,200/11,400。

**English**

Daily dollar SDs are 300,000×0.018=5,400 and 500,000×0.012=6,000. With correlation 0.6 the combined SD is √(5,400²+6,000²+2×0.6×5,400×6,000)=10,200. For independent zero-mean normal daily changes multiply by √10 and then by 1.959964 for 97.5% VaR or 2.337803 for ES. This gives $63,219.09 and $75,406.37.

Replacing 10,200 with the standalone sum 11,400 gives $70,656.63 and $84,277.71. Diversification saves $7,437.54 of VaR and $8,871.34 of ES. Both fall by 1−10,200/11,400=10.53% because both scale with SD.

### 13.11　把价格 Delta 换成收益率 Delta / Converting spot delta to return delta

题 / Q p. 291　独立解答 / Further

**对相对变动的 Delta 为 120 美元，一日 95% Delta 正态 VaR 约 3.95 美元。**

设 x=ΔS/S₀，故 ΔS=S₀x=10x。将绝对变化 Delta 代入 ΔP≈12ΔS=120x。日标准差为 120×0.02=2.40 美元。按零均值正态近似，VaR=1.644854×2.40=3.94765 美元。

> 120 是标的相对变动 1.00 时的线性敞口，标的涨 1% 对应组合涨 1.20 美元。实际损益还可能受 Gamma 和隐含波动率影响。

**English**

Let x=ΔS/S₀. Then ΔP≈12ΔS=12×10x=120x, so proportional delta is $120 per unit decimal return. A 1% move changes value by about $1.20. The daily SD is 120×0.02=$2.40. Under a zero-mean normal return, one-day 95% VaR=1.644854×2.40=$3.95. This ignores gamma and changes in implied volatility.

### 13.12　将一百万美元从标普移至日经 / Moving $1m from the S&P to the Nikkei

题 / Q p. 291　独立解答 / Further

**一日 99% 风险，单位为美元。新组合用等权估计得 VaR 269,185、ES 308,396。用 EWMA 且 λ=0.94 得 300,043、343,748。把 λ 降到 0.90 后变为 249,059、285,338。**

把标普、富时、CAC、日经的仓位从 (4,3,1,2) 改为 (3,3,1,3) 百万美元。取作者表中 500 组美元简单收益，逐日算 Lₜ=−wᵀrₜ。如 13.8 所示，组合损失方差等于 wᵀCw。按正态零均值模型令 z=Φ⁻¹(0.99)，VaR=zσ≈2.326348σ，ES=φ(z)σ/0.01≈2.665214σ。

(a) 用总体方差，即离均差平方和除以 500。日标准差从 120,026 变为 115,711 美元。原 VaR、ES 分别为 279,222、319,894 美元，调仓后两者下降。

(b) 用全期总体方差初始化，按日期更新 v←λv+(1−λ)Lₜ²，σ=√v。λ=0.94 时日标准差从 130,014 降至 128,976，原 VaR、ES 为 302,459、346,516 美元。λ=0.90 时新组合标准差为 107,060 美元，较 λ=0.94 风险下降约 17.0%。在 λ=0.90 下，旧组合的 VaR、ES 为 247,215、283,226 美元，调仓反而略微增加风险。

> 单独看调仓时要固定估计方法和参数。降低 λ 使最新一日权重由 6% 增至 10%，在该样本上的影响比调整持仓更大。

**English**

In USD millions change (4,3,1,2) to (3,3,1,3). Use the author's 500 simple USD return vectors and Lₜ=−wᵀrₜ. As in 13.8, loss variance is wᵀCw. Under a zero-mean normal model use z=Φ⁻¹(.99) and compute one-day VaR=zσ and ES=φ(z)σ/.01, with multipliers 2.326348 and 2.665214. All following amounts are USD thousands.

(a) With equal weights and divisor 500, daily SD changes 120.026→115.711, VaR 279.222→269.185, ES 319.894→308.396. (b) Initialize v with population variance and update v←λv+(1−λ)Lₜ². At λ=0.94, SD changes 130.014→128.976, VaR 302.459→300.043 and ES 346.516→343.748.

At λ=0.90 the new SD is 107.060, VaR 249.059 and ES 285.338, about 17% below the new portfolio at 0.94. The original portfolio at 0.90 gives 247.215 and 283.226, so reallocating slightly raises risk at that decay rate. Cutting λ raises the latest day's weight from 6% to 10%.

## 14　利率风险 / Interest Rate Risk

### 14.1　短借长贷遇到连续加息 / Repeated rate increases and net interest income

题 / Q p. 316　书末 / Key p. 723

**每轮重定价后，年度净利息收入再减少 1 亿美元。**

一年内可重定价的贷款 50 亿、存款 150 亿，利率敏感性缺口为 −100 亿美元。五年期合同仍执行原利率。每次加息 100 bp，两侧同幅传导时，年度增量为 −100 亿×0.01＝−1 亿美元。

> 三次重定价后相对初始年化收入分别少 1、2、3 亿。若年末才重定价，完整影响落在下一计息年度。

**English**

Only the one-year contracts roll over. Repricing assets of $5bn less liabilities of $15bn leave a −$10bn gap. Equal pass-through of each 100 bp rise cuts annualized net interest income by another $100m. After the three resets it is $100m, $200m and $300m below baseline. A year-end reset affects the following accrual year.

### 14.2　为何收益率曲线通常向上，何时倒挂 / Why the yield curve can invert

题 / Q p. 316　书末 / Key p. 723

**按本章流动性偏好理论，长期锁定资金要求正期限溢价。预期降息足够强时，曲线可能倒挂。**

近似把长端收益率拆成未来短利率平均预期与期限溢价。储户重视灵活性，借款人偏好锁定融资成本，这两种偏好都推高长端。若平均预期短率比当前短率低的幅度超过溢价，长率就低于短率。

> 期限溢价也会变化，不能由倒挂直接读出未来降息幅度。

**English**

Approximate a long yield by the average expected future short rate plus a term premium. Savers value flexibility and borrowers value funding certainty, supporting a positive premium under liquidity preference. Inversion occurs when the expected short-rate decline outweighs that premium. A changing premium prevents a unique forecast from the slope.

### 14.3　利率组合如何进入参数法 VaR / Two rate models for parametric VaR

题 / Q p. 316　书末 / Key p. 723

**可以直接建模关键期限，也可以用主成分降维。**

方法一在若干期限节点（书中示例为 10 个）逐点扰动，插值重估，得到敏感度向量 d，再用利率变化的协方差矩阵 Σ 算 dᵀΣd。方法二把 d 投影到水平、斜率、曲率等正交因子，按因子方差加总。

> 节点法保留局部风险。主成分法较简洁，但低方差因子也可能恰好是组合的主要敞口。

**English**

Bump selected curve vertices (ten in the example), interpolate, reprice and compute variance dᵀΣd from sensitivities and the covariance of rate changes. Alternatively project d onto principal components such as level, slope and curvature, summing squared exposures times factor variances. Fewer factors simplify estimation but may miss localized risk.

### 14.4　十二年期敞口映射到关键期限 / Mapping a twelve-year exposure

题 / Q p. 316　书末 / Key p. 723

**十年节点每升 1 bp 增值 30,000 美元，十五年节点增值 20,000 美元，其余为零。**

线性插值得 r₁₂＝(15−12)r₁₀/5＋(12−10)r₁₅/5，即 0.6r₁₀＋0.4r₁₅。将原 50,000 美元每基点的敏感度分别乘以 0.6、0.4。

> 同时上移两个节点 1 bp 应恢复原先的 50,000 美元，是检查权重方向的快捷方法。

**English**

Linear interpolation gives r₁₂ = 0.6r₁₀ + 0.4r₁₅. Multiply the $50,000 gain per basis point by these weights. The ten- and fifteen-year nodes gain $30,000 and $20,000 per bp respectively, all others zero. Moving both by one bp recovers the original sensitivity.

### 14.5　双期限组合的五日 98% ES / Five-day 98% expected shortfall

题 / Q p. 316　书末 / Key p. 724

**正态、零漂移、日变化独立时，ES 约为 688,236 美元。**

以千美元计，两项日波动为 10×7＝70、8×8＝64。日方差 70²＋64²＋2×0.8×70×64＝16,164。五日标准差为 √(5×16,164)＝284.289。

取 z＝Φ⁻¹(0.98)＝2.053749，φ 为标准正态密度。尾部均值 ES＝284.289φ(z)/0.02＝688.236 千美元。

> 超过阈值的平均损失要用密度除以尾部概率。只乘 z 得到的是 VaR。

**English**

In $000s the daily risk contributions are 70 and 64. Their variance sum including covariance is 70² + 64² + 2(0.8)(70)(64) = 16,164. Independent days give five-day σ = √80,820 = 284.289. With zero-mean normal P&L and z = Φ⁻¹(0.98), ES = σφ(z)/0.02 = $688,236. Multiplying σ by z gives VaR instead.

### 14.6　久期能解释哪些利率风险 / What duration measures

题 / Q p. 317　书末 / Key p. 724

**久期给出小幅平行移息时价格相对变化的一阶近似。**

D＝−(1/P)∂P/∂y，所以 ΔP/P≈−DΔy。例如修正久期为 5，收益率上升 20 bp，估计损失约 1%。现金流固定时，连续复利下这一指标也是现金流现值加权平均期限。

> 大幅变动需考虑凸性，曲线扭转需看分期限久期，含提前还款等选择权时还须重估现金流。

**English**

Duration is the negative relative price derivative. A modified duration of five implies roughly a 1% loss for a 20 bp parallel rise. With fixed cash flows and continuous compounding it is also the PV-weighted payment time. Large moves need convexity, twists need key-rate exposures, and embedded options may change cash flows.

### 14.7　连续复利下给五年期债券定价 / Continuous compounding and bond duration

题 / Q p. 317　书末 / Key p. 724

**每 100 面值，(a) 价格 86.8011，(b) 久期 4.2560 年，(c) 估计涨 0.7388，(d) 新价格 87.5434。**

第 1–4 年各收 8，第 5 年收 108。以 vₜ＝CFₜe^(−0.11t) 折现，依次为 7.1667、6.4202、5.7514、5.1523、62.3106。价格 P＝Σvₜ，D＝Σtvₜ/P。

收益率变化 −0.002，一阶变动 −PDΔy＝0.7388。把每笔折现率改为 0.108，实际涨 0.7423。

> 正凸性使本次实际涨幅比切线估计多约 0.0035。

**English**

For 100 face value, discount 8 in years 1–4 and 108 in year 5 at 11% continuously. (a) P = ΣCFₜe^(−0.11t) = 86.8011. (b) PV-weighted time is 4.2560 years. (c) −PD(−0.002) = +0.7388. (d) Repricing at 10.8% gives 87.5434, up 0.7423. Positive convexity explains the 0.0035 difference.

### 14.8　年复利下改用修正久期 / Annual compounding and modified duration

题 / Q p. 317　书末 / Key p. 724

**每 100 面值，(a) 价格 88.9123，(b) 修正久期 3.8431 年，(c) 估计涨 0.6834，(d) 新价格 89.5992。**

同一组 8、8、8、8、108 的现金流，令 vₜ＝CFₜ/(1.11)ᵗ。Σvₜ＝88.9123，Σtvₜ/P＝4.26583。再除以 1.11 得修正久期 3.84309。

一阶涨幅＝88.9123×3.84309×0.002。改用 1.108 折现，实际增加 0.68690。

> 直接把 4.26583 代入敏感度会高估涨幅。相同报价的年复利与连续复利不等价。

**English**

Discount 8, 8, 8, 8 and 108 by (1.11)ᵗ. (a) P = 88.9123. (b) Macaulay duration 4.26583 divided by 1.11 gives modified duration 3.84309. (c) P × 3.84309 × 0.002 = 0.6834. (d) At 10.8% the price is 89.5992, a rise of 0.6869. Annual and continuous yields with the same quoted rate differ economically.

### 14.9　久期加凸性精度如何 / Accuracy of a convexity correction

题 / Q p. 317　书末 / Key p. 724　· 口径核对 / Check

**每 100 面值估计下跌 5.4439，精确下跌 5.4470，差约 0.0031。**

前五期各 5，第六期 105。按连续复利 4% 折现，P＝104.8044，D＝Σtvₜ/P＝5.34735，C＝Σt²vₜ/P＝30.60122。

用式 (14.8)，ΔP≈P[−0.01D＋0.5×0.01²C]＝−5.6043＋0.1604。按 5% 重估为 99.3574。

> 只用久期会多估约 0.1573 的损失。书末所指式 (9.4) 应对照本章式 (14.8)。

**English**

Discount five coupons of 5 and a final 105 at 4% continuously. P = 104.8044, D = Σtvₜ/P = 5.34735 and C = Σt²vₜ/P = 30.60122. Equation (14.8) gives ΔP ≈ −5.6043 + 0.1604 = −5.4439. Repricing at 5% gives 99.3574, down 5.4470. The error is 0.0031. The answer key’s reference to (9.4) appears misplaced.

### 14.10　如何构造多条利率 Delta / Three sets of rate deltas

题 / Q p. 317　书末 / Key p. 724

**依次扰动零息曲线节点、整段期限或建曲线的市场报价。**

① 节点法只移一个节点，邻近期限按插值变动。② 分桶法移动一个期限区间内的所有利率，其他区间不动。③ 报价法只改一项债券或互换报价，重新构建曲线并重估组合。三种方法都用价差除以冲击幅度。

> 对冲若使用构建曲线的交易工具，报价敏感度通常最容易直接换成交易规模。

**English**

Bump a single zero-rate vertex with interpolation, a whole maturity bucket with other buckets fixed, or an individual market quote followed by curve reconstruction. Reprice and divide each change by its bump. Quote deltas are particularly useful when the hedge instruments themselves build the curve.

### 14.11　分期限久期为何更有用 / Why key-rate durations help

题 / Q p. 317　书末 / Key p. 724

**它保留各期限敞口的方向，揭示总久期中相互抵消的风险。**

平移只用 −DΔy，任意小变动可用 −ΣDᵢΔyᵢ。若短端 D＝3、长端 D＝−3，平移近乎无影响，但短升 10 bp、长降 10 bp 时，预计组合损失 0.6%。

> 总久期近零并不保证曲线扭转时安全。分期限数据还能指导选择对冲工具的期限。

**English**

Use −ΣDᵢΔyᵢ for small nonparallel moves. Short- and long-end durations of +3 and −3 cancel under a parallel shift. A 10 bp rise at the short end and a 10 bp fall at the long end produce roughly a 0.6% loss. Separate exposures reveal where to hedge.

### 14.12　利用表 14.10 计算非平行移息损益 / A nonparallel shift using Table 14.10

题 / Q p. 317　书末 / Key p. 724

**组合下跌 0.234%，即损失 23,400 美元。**

按 1、2、3、4、5、7、10 年排序，久期与各节点基点变化点乘得到 0.2×10＋0.6×8＋0.9×7＋1.6×6＋2×5−2.1×3−3×1＝23.4。

ΔP/P≈−23.4×10⁻⁴。再乘 1,000 万美元得金额。

> 七年和十年久期为负，其利率上升会抵消部分短端损失。

**English**

Dot the key-rate durations with changes in bp. The result is 2 + 4.8 + 6.3 + 9.6 + 10 − 6.3 − 3 = 23.4. Apply the negative sign and convert bp to decimals. −0.00234 times $10m is −$23,400. Negative long-end durations offset some losses.

### 14.13　金额久期和金额凸性 / Dollar duration and convexity

题 / Q p. 317　书末 / Key p. 724

**金额久期为 PD＝−∂P/∂y，金额凸性为 PC＝∂²P/∂y²。**

对平行利率冲击 h，ΔP≈−(PD)h＋(PC)h²/2。由相对敏感度乘组合价值即可转回金额。多空头寸可按带符号市值逐项相加。

> 净价值接近零时，除以 P 得到的相对久期可能失真，金额敏感度仍有意义。

**English**

For parallel shift h, ΔP ≈ −(PD)h + (PC)h²/2. Dollar duration PD equals the negative first price derivative and dollar convexity PC the second derivative. These additive sensitivities remain informative for a long–short portfolio whose net value is near zero.

### 14.14　总久期、分期限久期和 DV01 / Duration and DV01

题 / Q p. 317　书末 / Key p. 724

**若节点平移能构成整条曲线平移，D＝ΣDᵢ，DV01＝PD×10⁻⁴。**

在 ΔP/P≈−ΣDᵢΔyᵢ 中令全部 Δyᵢ＝h，便得到总久期。取 h＝0.0001，利率上行 1 bp 的价格变动是 −PD×0.0001。

> 书中 DV01 用上行损失的符号约定。有些系统直接报带符号的上行损益，两者相反。

**English**

If simultaneous vertex bumps span a parallel shift, setting all Δyᵢ = h in −ΣDᵢΔyᵢ gives D = ΣDᵢ. Under the book’s convention DV01 = PD × 10⁻⁴. The signed P&L for a one-bp rise is its negative, so verify the desk convention.

### 14.15　证明两种久期定义的关系 / Equivalence of duration definitions

题 / Q p. 317　独立解答 / Further

**(a) 连续复利下相等。(b) 每年复利 m 次时，价格敏感度为麦考利久期除以 1＋y/m。**

(a) 令 B＝Σvᵢ，vᵢ＝cᵢe^(−ytᵢ)。逐项求导得 B′＝−Σtᵢvᵢ，故 −B′/B＝Σtᵢvᵢ/B。

(b) 此时 vᵢ＝cᵢ(1＋y/m)^(−mtᵢ)。链式求导得 vᵢ′＝−tᵢvᵢ/(1＋y/m)。求和再除以 −B，即得所证。

> 式 (14.4) 写成有限差分，严格等式取 Δy→0 的极限，并假定合同现金流不随收益率而变。

**English**

Take the limit of (14.4) for fixed cash flows. (a) With vᵢ = cᵢe^(−ytᵢ) and B = Σvᵢ, B′ = −Σtᵢvᵢ. Thus −B′/B is Macaulay duration. (b) With vᵢ = cᵢ(1 + y/m)^(−mtᵢ), differentiation gives vᵢ′ = −tᵢvᵢ/(1 + y/m). Summing and dividing by −B produces the modified-duration adjustment.

### 14.16　多大幅度加息会抹去银行利润 / Rate rise that wipes out ROE

题 / Q p. 317　独立解答 / Further

**一年期合同重定价后，利率约上升 137.14 bp 就会把年化 ROE 降到零。**

以十亿美元计，税后利润为 2×12%＝0.24，税前利润为 0.24/0.70＝0.342857。一年期敏感性缺口为 10−35＝−25。令 0.342857−25Δr＝0，得 Δr＝0.0137143。

> 假设五年期利率固定、短期存贷款完全同步重定价、全年受影响，其他损益不变。直接用税后利润抵税前利息会低估所需升幅。

**English**

In $bn, current after-tax earnings are 2 × 12% = 0.24, or 0.342857 before 30% tax. The repricing gap is 10 − 35 = −25. Solving 0.342857 − 25Δr = 0 gives +1.37143 percentage points or 137.14 bp. Assume full-year equal pass-through and fixed five-year contracts. Compare pretax quantities consistently.

### 14.17　哑铃型与单一零息债的久期匹配 / Barbell versus bullet duration

题 / Q p. 318　独立解答 / Further

**(a) 久期约同为 5.95 年。(b) 加 10 bp 时分别跌 0.5918%、0.5932%。(c) 加 500 bp 时分别跌 23.8179%、25.7327%。**

A 现值为 2,000e^(−0.1)＋6,000e^(−1)＝4,016.95。两项现值权重 0.45051、0.54949，对应久期 5.945414。B 现值 5,000e^(−0.595)＝2,757.81，久期恰为 5.95。

对冲击 h，A 的相对变化为 0.45051e^(−h)＋0.54949e^(−10h)−1，B 为 e^(−5.95h)−1。分别代入 0.001 与 0.05。

> 久期都取 5.95 时，(b) 的一阶预测同为 −5.95×0.001＝−0.595%。题目中的“相同”只在舍入和一阶近似下成立。两个初始市值不同，比较的是百分比。

**English**

(a) A has PV $4,016.95 and weights 0.45051 and 0.54949, giving duration 5.945414. B has PV $2,757.81 and duration 5.95. For shock h, A returns 0.45051e^(−h) + 0.54949e^(−10h) − 1 and B returns e^(−5.95h) − 1. (b) At h = 0.001 these are −0.5918% and −0.5932%. (c) At 0.05 they are −23.8179% and −25.7327%. Rounding both durations to 5.95 gives the same first-order return of −0.595% in (b). The exact returns differ slightly.

### 14.18　凸性解释了多少调价差异 / Explaining the return gap with convexity

题 / Q p. 318　独立解答 / Further

**A、B 凸性分别为 55.3996、35.4025 年²。实际 A 少跌 1.9148 个百分点，二阶近似预测少跌 2.5226 个百分点。**

连续复利下 C＝Σwᵢtᵢ²。A 为 0.45051×1²＋0.54949×10²，B 为 5.95²。

(a) 久期差效应＝(5.95−5.945414)×0.05＝0.0229 个百分点。(b) 凸性差效应＝(55.3996−35.4025)×0.05²/2＝2.4996 个百分点。两者合计后比实际差距多约 0.608 个百分点。

> 大冲击使三阶以上误差明显。较分散的付款时间带来更高凸性，解释方向和主要量级。

**English**

Continuous-yield convexity is Σwᵢtᵢ². A gives 55.3996 years² and B gives 5.95² = 35.4025. For h = 5%, (a) the duration difference contributes only 0.0229 percentage points to A’s advantage. (b) Half the convexity difference times h² adds 2.4996 points. The combined 2.5226 points exceed the actual 1.9148 by about 0.608 because higher orders matter.

### 14.19　短端上行、十年端不动的旋转 / A twist anchored at ten years

题 / Q p. 318　独立解答 / Further

**组合价值相对变化约 −26.2e。若 e 是 1 bp，则约损失 0.262%。**

线性插值得节点冲击 (9,8,7,6,5,3,0)e。与表 14.10 久期点乘再取负，得 −(1.8＋4.8＋6.3＋9.6＋10−6.3)e。

也可写为全曲线平移 6e 减去 §14.8 的旋转。平移影响为 −0.2×6e，减去原旋转收益 25e，仍是 −26.2e。

> e 用利率小数表示。对七年和十年节点要按实际期限插值。

**English**

The interpolated bumps are (9,8,7,6,5,3,0)e. The negative dot product with Table 14.10 gives −26.2e. Equivalently take a 6e parallel move and subtract the §14.8 rotation, giving −0.2(6e) − 25e. For e = 1 bp in decimal form the loss is 0.262%. Use each vertex’s maturity to interpolate.

### 14.20　三项主成分的组合敏感度和贡献 / Portfolio principal-component exposures

题 / Q p. 318　独立解答 / Further

**每个因子分数增加 1 bp，组合约增值 9.236、3.990、0.510 百万美元。第一项贡献约 98.26% 的三因子方差。**

按到期顺序排敏感度 s＝(5,−3,−1,2,5,7,8,1)。用表 14.3 前三列分别与 s 点乘。例如第一项为 5×0.083−3×0.210−0.286＋2×0.386＋5×0.430＋7×0.428＋8×0.426＋0.411。

乘表 14.4 的因子标准差 11.54、3.55、1.78，得到金额波动 106.583、14.165、0.908 百万美元。平方后各除以三项平方和，得 98.258%、1.735%、0.007%。

> 因子不相关才可这样分解。上述分母是保留三因子后的组合方差，并非整条利率曲线的原始方差。

**English**

Dot the eight signed bucket sensitivities with each of the first three loading columns in Table 14.3. Deltas are $9.236m, $3.990m and $0.510m per factor bp. Multiplying by factor standard deviations 11.54, 3.55 and 1.78 gives $106.583m, $14.165m and $0.908m. Normalize the squares because the scores are uncorrelated. Shares of retained portfolio variance are 98.258%, 1.735% and 0.007%.

### 14.21　一项或三项主成分下的 VaR / One-factor versus three-factor VaR

题 / Q p. 318　独立解答 / Further

**(a) 一因子约 5,364 万美元。(b) 三因子约 6,914 万美元。两因子按表重算约 5,932 万美元。**

表 14.5 的 (10,4,−8,−7,2) 与表 14.3 对应行点乘，得 (−1.998,−3.067,8.577)。乘以 (11.54,3.55,1.78)，逐项平方累加再开方，标准差依次为 23.057、25.498、29.720 百万美元。

一日正态 99% VaR 为上述标准差乘 2.32635。正文使用较粗的中间数得到 59.2 百万美元。

> 该组合对曲率因子敏感，略去第三项会明显低估风险。

**English**

Multiply the Table 14.5 vector by corresponding loadings to obtain (−1.998, −3.067, 8.577). Scale by (11.54, 3.55, 1.78) and take cumulative root sums of squares. Daily σ values are $23.057m, $25.498m and $29.720m. Multiplying by 2.32635 gives (a) $53.64m and (b) $69.14m versus $59.32m for two factors. The text rounds to roughly $59.2m. Curvature matters for this position.

### 14.22　多空债券组合的分年利率敞口 / Bucket exposures of a bond spread

题 / Q p. 318　独立解答 / Further

**五个期限的净到期现金流依次为 +5、+105、+100、−5、−105 百万美元。金额 Delta 需要各期零息折现因子。**

将两年、三年多头的息票和本金相加，扣掉五年空头的现金流。例如第三年为 105−5＝100。令 dₜ＝e^(−trₜ)，P＝ΣCFₜdₜ。

连续复利零利率各升 1 bp 的一阶损益为 −tCFₜdₜ×10⁻⁴ 百万美元，换成美元依次为 −500d₁、−21,000d₂、−30,000d₃、+2,000d₄、+52,500d₅。

> 5% 是票息。题中没有给折现率，不能默认为 5% 平坦收益率曲线。

**English**

Add the two long bonds’ payments and subtract the five-year short. Net cash flows in $m are (5, 105, 100, −5, −105). For continuous zero rates, dₜ = e^(−trₜ), so a one-bp bump gives −tCFₜdₜ × 10⁻⁴ in $m. In dollars these changes are −500d₁, −21,000d₂, −30,000d₃, +2,000d₄ and +52,500d₅. Exact dollar values require discount factors. The 5% coupon does not specify them.

### 14.23　用久期估计二十日 VaR / Twenty-day duration VaR

题 / Q p. 318　独立解答 / Further

**零均值、独立同分布正态利率变动下，20 日 90% VaR 约 160,934 美元。**

报价波动 0.09 个百分点为 0.0009，即 9 bp。日损益标准差为 6,000,000×5.2×0.0009＝28,080 美元。乘 √20 和 Φ⁻¹(0.9)＝1.28155。

这个模型只允许平移、忽略凸性，并假设波动稳定及日变化独立。改进一是用关键期限敏感度与联合协方差表示曲线扭转，并加二阶项。改进二是重放历史整条曲线的二十日变化，逐情景完整定价。

> 重叠历史窗口会产生相关性。使用更复杂模型仍需足够样本与回测。

**English**

A daily volatility of 0.09 percentage points equals 9 bp. Daily dollar σ = $6m × 5.2 × 0.0009 = $28,080. Multiply by √20 and 1.28155 to obtain $160,934 at 90%. Parallel, linear, independent Gaussian moves with constant volatility ignore twists, curvature and clustering. Alternatives include key-rate covariance with second-order terms or full repricing under historical twenty-day curve shocks. Overlapping windows are dependent.

## 15　衍生品风险 / Derivatives Risk

### 15.1　用指数 Delta 估计损益 / Index delta P&L

题 / Q p. 344　书末 / Key p. 725

**组合估计亏损 10,500 美元。**

指数从 1,000 到 1,005，点位变化为 +5。把每点敏感度 −2,100 乘以 5，得到 ΔV≈−10,500。

> 这里的 Delta 按指数点报价。若按百分比建模，先换成 −2,100×1,000，再乘 0.5%。

**English**

The index rises five points. At −$2,100 per point, estimated P&L is −$10,500. Equivalently multiply the delta by the initial index level 1,000 before applying the 0.5% return. Mixing point and return sensitivities mis-scales the result.

### 15.2　Vega 报价中的一个百分点 / Vega units

题 / Q p. 344　书末 / Key p. 725

**组合估计增值 400 美元。**

波动率从 12% 到 14% 上升 2 个百分点。每个百分点 Vega 为 200，故变化约为 200×2＝400。

> 若把波动率改用小数，Vega 要同步变为 20,000，再乘 0.02。

**English**

Implied volatility rises two percentage points from 12% to 14%. Vega of $200 per point implies a $400 gain. Using decimal volatility requires $20,000 per unit times 0.02. The relative increase in volatility is irrelevant here.

### 15.3　正 Gamma 遇到双向跳动 / Positive gamma on a spot jump

题 / Q p. 344　书末 / Key p. 725

**(a) 上涨 2 美元约赚 60 美元。(b) 下跌 2 美元也约赚 60 美元。**

初始 Delta 为零，瞬时价格冲击主要留下 Γ(ΔS)²/2。代入 30×(±2)²/2＝60。

> 平方项不区分方向。若时间也流逝，还要加入 Theta 及其他因素，不能据此断言持有收益必为正。

**English**

At zero delta the leading instantaneous term is Γ(ΔS)²/2. With Γ = 30, both (a) +$2 and (b) −$2 generate an estimated $60 gain. The squared move removes the sign. Time decay and volatility changes can offset this gain over a holding period.

### 15.4　卖出看涨期权要买多少股票 / Hedging short calls

题 / Q p. 344　书末 / Key p. 725

**按每份对应一股计算，应买入 700 股。**

多头 Delta＝0.7 表示股价每小幅上涨 1 单位，期权价格约涨 0.7 单位。卖出 1,000 份的合计 Delta＝−700。股票每股 Delta 为 1，因此买入 700 股抵消。

> 交易所合约若自带乘数，应再按乘数放大股数。标的变化后还要重新核算 Delta。

**English**

A long call with delta 0.7 changes by about 0.7 times a small stock-price move. The 1,000 short calls contribute −700 delta, so buy 700 shares at one share per option. Apply the contract multiplier if different. The hedge is local and requires rebalancing.

### 15.5　Theta 与平静市场的收益来源 / Time decay in a quiet market

题 / Q p. 344　书末 / Key p. 725

**每天 Theta 为 −100 表示其他条件不变时，一天约损失 100 美元。题设判断对应正 Theta 组合。**

在标的价格和隐含波动率都不变的理想情景下，卖出时间价值衰减快的期权可获得正 Theta，典型是临近到期的平值普通期权。为隔离方向风险可同时对冲 Delta。

> 正 Theta 常伴随负 Gamma。短期剧烈波动可能抵消多日时间收益。

**English**

Theta of −$100 per day means a one-day loss of about $100 with other inputs fixed. In the exercise’s flat spot and volatility scenario a positive-theta position, such as a short near-expiry at-the-money vanilla option with delta hedged, benefits from decay. Negative gamma can overwhelm that carry if prices jump.

### 15.6　Delta 为零为何仍有大额风险 / Why zero delta can be dangerous

题 / Q p. 344　书末 / Key p. 725

**Gamma 衡量 Delta 随标的价格变化的速率。大负 Gamma 意味着两个方向的大幅变动都可能带来损失。**

Γ＝∂Δ/∂S＝∂²V/∂S²。初始 Delta 为零时，短时 ΔV≈Γ(ΔS)²/2。若 Γ＜0，上涨后 Delta 转负，下跌后 Delta 转正，两种情况下继续顺势运动都不利。

> 负 Gamma 动态对冲往往要涨后买、跌后卖。跳空会使调仓来不及执行。

**English**

Gamma is ∂Δ/∂S, or ∂²V/∂S². When initial delta is zero, Γ(ΔS)²/2 is negative for either direction if gamma is negative. A rise makes delta negative and a fall makes it positive. Rehedging then involves buying high and selling low, with extra risk during gaps.

### 15.7　合成与对冲为何方向相反 / Replication versus hedging

题 / Q p. 345　书末 / Key p. 725

**复制目标头寸要取得相同现金流，对冲该头寸要取得相反现金流。**

若动态股票和现金组合 R 复制期权价值 V，持有 R 就合成多头。已有 V 时加入 −R 才能消除净敞口。以多头看跌为例，复制时持负 Delta 股票，对冲时持正 Delta 股票。

> 完全复制还涉及融资和持续调仓，单次 Delta 中性只能局部抵消。

**English**

If a stock-and-cash strategy R replicates an option V, holding R creates synthetic exposure and adding −R to V hedges it. A synthetic long put uses negative stock exposure, whereas hedging the same long put uses positive stock exposure. Full replication also requires financing and ongoing rebalancing.

### 15.8　波动路径如何影响对冲结果 / Realized volatility and hedged options

题 / Q p. 345　书末 / Key p. 725

**净多普通期权偏好 (b) 剧烈波动，净空普通期权偏好 (a) 汇率平稳。**

多头看涨和看跌均为正 Gamma。每个对冲区间的损益约为 ΘΔt＋Γ(ΔS)²/2，大幅变动提高凸性收益。空头符号相反，平稳时更能保留时间价值。

> 若多空混合，要看净 Gamma。最终盈亏还取决于已支付的隐含波动率、实际波动与交易成本。

**English**

Both long vanilla calls and puts have positive gamma. Over a short hedging interval, P&L ≈ ΘΔt + Γ(ΔS)²/2, favoring large moves in (b). A net short-gamma portfolio prefers the stable spot in (a). With mixed positions check net gamma. Profitability also depends on implied volatility paid, realized volatility and costs.

### 15.9　欧元期权组合再平衡 / Rebalancing a euro option book

题 / Q p. 345　书末 / Key p. 725

**先卖空 30,000 欧元，汇率升至 0.93 后买回约 2,400 欧元，剩余空头 27,600 欧元。瞬时估计亏损约 36 美元。**

每欧元美元价涨 0.01，期权组合一阶增值 300 美元，Delta 减少 800。实际上涨 0.03，故新期权 Delta≈30,000−80,000×0.03＝27,600。扣原空头后净 Delta 为 −2,400。

初始对冲抵消一阶项，剩余损益约 −80,000×0.03²/2＝−36 美元。

> 计算忽略利息、时间流逝及波动变化。再对冲只重置未来敏感度，不会冲销已有损失。

**English**

A $0.01 rise per euro adds about $300 to option value at first order and cuts delta by 800. Start short €30,000. At 0.93, option delta ≈ 30,000 − 80,000(0.03) = 27,600, leaving net delta −2,400. Buy back €2,400. Before rehedging the curvature loss is approximately ½(−80,000)(0.03)² = −$36, ignoring carry, time and volatility changes.

### 15.10　静态复制是否必须假定恒定波动率 / Does static replication require constant volatility?

题 / Q p. 345　书末 / Key p. 726

**本章简化做法假设波动率恒定，更广义的静态复制可以增加波动率维度。**

固定波动率时只需在时间与价格构成的平面内，对边界上的若干点匹配价值。若波动率也是风险因子，需要在时间、价格、波动率空间的边界曲面上同时匹配。

> 更多维度意味着更多约束、更难找到有效对冲工具。离散匹配也会留下点间误差。

**English**

The textbook’s implementation fixes volatility and matches values along a boundary in time and spot. With stochastic volatility one could instead match on a boundary surface in time, spot and volatility. The extra dimension increases the required constraints and instruments, while interpolation between matched points leaves residual risk.

### 15.11　匹配十个边界点需要多少期权 / Matching ten boundary points

题 / Q p. 345　书末 / Key p. 726

**一般需要 10 种独立的普通期权头寸。**

第 i 个点满足 ΣⱼVᵢⱼwⱼ＝Eᵢ，Vᵢⱼ 是普通期权价值，Eᵢ 是目标价值，wⱼ 是持仓。十条独立约束通常需要十个未知数，价格矩阵满秩时才有唯一解。

> 十种期权不等于十张合约。若矩阵接近奇异，解可能要求极大持仓。

**English**

Each point gives one equation ΣⱼVᵢⱼwⱼ = Eᵢ in hedge weights. Ten independent constraints normally require ten independent vanilla instruments. A full-rank square matrix gives a unique solution. This counts distinct instrument types. Near-singularity may generate impractically large positions.

### 15.12　平均价期权为何较易对冲 / Hedging an average-price Asian option

题 / Q p. 345　书末 / Key p. 726

**随着定价观察日过去，平均值越来越多地被已知价格锁定，后续风险通常下降。**

若平均价为 N 个定盘价的算术平均，已有 k 个固定，则未确定部分的权重仅为 (N−k)/N。最后一个定盘价的权重仅 1/N，普通欧式期权则完全依赖到期价。

> 结论适用于逐步积累观察值的常见平均价结构，仍要检查定盘日期、权重和临近执行价的风险。

**English**

After k of N equally weighted fixings the uncertain part has weight (N−k)/N. The last fixing contributes only 1/N, whereas a regular European payoff depends fully on terminal spot. This gradual locking-in often eases hedging. Actual risk depends on fixing dates, weights and proximity to the strike.

### 15.13　期权对冲为何存在规模经济 / Economies of scale in option hedging

题 / Q p. 345　书末 / Key p. 726

**可先把同一风险因子的正负敏感度抵消，再用一笔交易对冲剩余风险。**

若两组头寸 Delta 为 +900 和 −850，净 Delta 只有 +50。只需卖出 50 单位标的，而分笔操作合计会交易 1,750 单位，也会增加买卖价差和手续费。

> 不同标的、不同币种或不能合并管理的账簿之间，须先确认基差和净额管理限制。

**English**

Aggregate sensitivities to the same underlying before trading. Deltas of +900 and −850 require selling only 50 units. Separate trades would total 1,750 units. Net hedging reduces spreads and fixed costs. Basis risk and restrictions on combining books limit the savings.

### 15.14　美式外汇看跌的百步树与敏感度 / American FX put on a 100-step tree

题 / Q p. 345　书末 / Key p. 726　· 口径核对 / Check

**独立百步二叉树得到价格 0.0217073、Δ −0.39605、Γ 5.41472、每日 Θ −0.00006252。按 RMFI v1.00a 的单边差分口径，Vega 为 +0.002027、Rho 为 −0.001202，均按每个百分点计。**

用附录 F，时间步 h＝0.5/100，u＝exp(0.14√h)，d＝1/u，p＝[exp((0.05−0.03)h)−d]/(u−d)。每节点取立即执行 0.74−S 与折现继续价值中的较大者。第一层斜率求 Δ，第二层相邻斜率差除以两中点距离求 Γ，中间节点与根节点差除以 2h×365 求每日 Θ。

S 从 0.75 升至 0.751，线性预测降 0.000396，重建树价格 0.0213017，实际降 0.0004056。

> 书末 Rho 为 −0.00119。核对工作簿算法后，保持外币利率 3% 不变，将本币利率从 5% 调到 6%，新价格为 0.0205058，减去原价得 −0.00120154。这个差异不能仅用末位舍入解释。

**English**

With h = 0.005, u = exp(0.14√h), d = 1/u and p = [exp((0.05−0.03)h)−d]/(u−d), roll back the larger of exercise and discounted continuation. The independent tree gives 0.0217073. The first slope gives Δ = −0.39605. Second-level slope differences give Γ = 5.41472 and the middle-node time difference gives daily Θ = −0.00006252. Reproducing RMFI v1.00a’s separate one-percentage-point bumps gives vega +0.002027 and rho −0.001202. With foreign rate 3% fixed, raising the domestic rate to 6% gives 0.0205058. The difference from the key’s rho of −0.00119 exceeds rounding. At 0.751 the price is 0.0213017, down 0.0004056 versus a delta estimate of 0.000396. Finite grids and bump sizes matter.

### 15.15　联合冲击下的 Gamma 与 Vega / Joint spot and volatility shock

题 / Q p. 345　独立解答 / Further

**组合价值约增加 325 美元。**

Delta 为零。价格项为 50×(−3)²/2＝225，波动率上升 4 个百分点的贡献是 25×4＝100。相加得 325。

> 此处按题中每个百分点报价。若两因子同时大幅跳动，价格与波动率的交叉项以及 Vega 的非线性也可能重要。

**English**

With zero delta, the spot contribution is ½ × 50 × (−3)² = $225. A four-percentage-point volatility increase contributes 25 × 4 = $100. Total estimated gain is $325. The approximation omits spot–volatility cross terms and volatility curvature.

### 15.16　欧式看涨定价并逐个核对希腊值 / Checking a European call’s Greeks

题 / Q p. 345　独立解答 / Further

**独立用 BSM 得价格 3.700800，Δ 0.627409，Γ 0.050456，Vega 0.113526/百分点，Θ −0.005959/日，Rho 0.151215/百分点。**

无股息，S＝K＝30，T＝1，r＝5%，σ＝25%，故 d₁＝0.325，d₂＝0.075。用 C＝SΦ(d₁)−Ke^(−rT)Φ(d₂)，Δ＝Φ(d₁)，Γ＝φ(d₁)/(Sσ√T)。现货改为 30.1，C＝3.763792，Δ＝0.632436。价差与 Delta 差分别除以 0.1 得 0.62993 和 0.05026。

每次仅改一个量。σ＝25.1% 时 C＝3.712153，差额除以 0.1 得 Vega≈0.11353。少一天 C＝3.694837，差额 −0.005962。r＝5.1% 时 C＝3.715936，差额除以 0.1 得 Rho≈0.15137。

> 单边差分估计区间平均斜率。减小扰动或用中心差分，结果更接近解析值。

**English**

With no dividends, S = K = 30, T = 1, r = 5% and σ = 25%, d₁ = 0.325 and d₂ = 0.075. Independent BSM gives C = 3.700800, Δ = 0.627409, Γ = 0.050456, vega 0.113526 per point, daily theta −0.005959 and rho 0.151215 per point. At S = 30.1, C = 3.763792 and Δ = 0.632436. Dividing changes by 0.1 yields 0.62993 and 0.05026. Separately bump volatility to 25.1%, remove one day, or raise r to 5.1%. Prices 3.712153, 3.694837 and 3.715936 imply 0.11353, −0.005962 and 0.15137. Smaller central differences improve agreement.

### 15.17　用一只交易期权和英镑对冲 / Hedging sterling options with one traded option

题 / Q p. 346　独立解答 / Further

**(a) 买 4,000 份期权并卖空 1,950 英镑。(b) 买 5,000 份期权并卖空 2,550 英镑。**

按带符号头寸加总得 Δ＝−500−400＋800−350＝−450，Γ＝−2,200−300−2,600−900＝−6,000，Vega＝−1,800−100−1,400−700＝−4,000。

(a) 令 −6,000＋1.5x＝0，再抵消 −450＋0.6x。(b) 改令 −4,000＋0.8x＝0，再抵消同一 Delta 表达式。

> 英镑现货只调 Delta。(a) 剩余 Vega 为 −800，(b) 剩余 Gamma 为 +1,500。

**English**

Signed position-weighted sums give delta −450, gamma −6,000 and vega −4,000. (a) Buy 6,000/1.5 = 4,000 options and short −450 + 0.6(4,000) = £1,950. Residual vega is −800. (b) Buy 4,000/0.8 = 5,000 options and short £2,550. Residual gamma is +1,500. Spot adjusts only delta.

### 15.18　同时中和 Delta、Gamma、Vega / Neutralizing three Greeks

题 / Q p. 346　独立解答 / Further

**买入第一只期权 3,200 份、第二只 2,400 份，再卖空 1,710 英镑。**

沿用上题初始敞口，先解 1.5x＋0.5y＝6,000 与 0.8x＋0.6y＝4,000。由 y＝12,000−3x 得 x＝3,200、y＝2,400。

新 Delta＝−450＋0.6×3,200＋0.1×2,400＝1,710，故卖出同量现货。

> 两种期权的 Gamma 与 Vega 比例不同，方程才有唯一解。三项中性也只在当前市场附近成立。

**English**

Solve 1.5x + 0.5y = 6,000 and 0.8x + 0.6y = 4,000. Buy 3,200 of the first option and 2,400 of the second. Residual delta is −450 + 0.6(3,200) + 0.1(2,400) = 1,710, requiring a £1,710 short. Different gamma-to-vega ratios allow independent hedges. Neutrality is local.

### 15.19　复核每周 Delta 对冲与式 (15.2) / Weekly delta hedge and equation (15.2)

题 / Q p. 346　独立解答 / Further

**前三周未计融资的对冲损益约为 +5,391、+5,689、−19,735 美元。二阶近似为 +5,742、+6,093、−21,084 美元，方向和量级相符。**

用表 15.2，S 依次 49、48.12、47.37、50.25，剩余 20、19、18、17 周，K＝50、r＝5%、σ＝20%。BSM 单份价格依次 2.400527、1.887608、1.487211、2.836639，Δ 为 0.521605、0.458010、0.400027、0.596282。按表中三位小数，前三行交易为 +52,200、−6,400、−5,800 股，交易额依次为 +2,557.8、−308.0、−274.7 千美元。按表逐行取整，每周利息约为 2.5、2.2、1.9 千美元，累计融资为 2,557.8、2,252.3、1,979.8 千美元。例如第三行是 2,252.3＋2.2−274.7。保持表中股数，仅在最后对融资金额取整会得到 1,979.7 千美元。

十万份空头在三周初的 Γ 为 −6,554.4、−6,819.7、−6,931.3，每日 Θ 为 +1,179.54、+1,141.33、+1,091.43。精确 Delta 下比较 100,000(Δ初×股价变动−单份期权价变) 和 365Θ日/52＋Γ(ΔS)²/2。

> 若严格用表中取整股数，实际变为 +5,356、+5,690、−19,743。融资另计。第三周跳涨 2.88，忽略的高阶项更明显。

**English**

Use BSM with S = 49, 48.12, 47.37, 50.25, remaining weeks 20 to 17, strike 50, rate 5% and volatility 20%. Prices are 2.400527, 1.887608, 1.487211, 2.836639 and deltas 0.521605, 0.458010, 0.400027, 0.596282. Rounded hedge trades of +52,200, −6,400 and −5,800 shares cost +$2,557.8k, −$308.0k and −$274.7k. Weekly interest is $2.5k, $2.2k and $1.9k. The borrowing totals are $2,557.8k, $2,252.3k, $1,979.8k using line-by-line rounding. The third line is 2,252.3＋2.2−274.7 in thousands. Rounding only final borrowing with the same share counts gives $1,979.7k.

For 100,000 short calls, starting gammas are −6,554.4, −6,819.7, −6,931.3 and daily thetas +1,179.54, +1,141.33, +1,091.43. Before funding, 100,000(Δstart × spot move − call price move) gives +$5,391, +$5,689, −$19,735 using exact deltas. Daily theta × 365/52 plus ½Γ(ΔS)² gives +$5,742, +$6,093, −$21,084. The third jump magnifies higher-order errors. Rounded shares give +$5,356, +$5,690, −$19,743.

### 15.20　负 Gamma 组合的矩与 Cornish–Fisher VaR / Moments and Cornish–Fisher VaR

题 / Q p. 346　独立解答 / Further

**比例变化敏感度为 −600 和 −2,000。损益前三阶原点矩为 −0.1、36.03、−32.415。一日 99% VaR (a) 14.062，(b) 14.503。**

价格升一单位，组合一阶减少 30，Delta 再降约 5。设日收益 x＝0.01Z，Z 为标准正态，ΔS＝20x。故比例 Delta＝−30×20，比例 Gamma＝−5×20²。损益 Y≈−600x−1,000x²＝−6Z−0.1Z²。

标准正态 Z 的奇数阶矩为零。Isserlis 给出 Z 的二、四、六阶矩为 1、3、15，于是 E[Y²]＝36＋0.01×3，E[Y³]＝−3×36×0.1×3−0.001×15。方差为 36.02，三阶中心矩为 −21.608，偏度 ξ＝−0.099954。

取左尾 z＝−2.32635。(a) VaR＝0.1−√36.02×z。(b) 用 w＝z＋(z²−1)ξ/6 替代 z。

> VaR 取损益左分位数的相反数。负偏度使尾部损失增加，不能直接把原点三阶矩当偏度。

**English**

A unit spot rise cuts value by about 30 and delta by 5. For a proportional move x, delta is −30 × 20 = −600 and gamma is −5 × 20² = −2,000. With x = 0.01Z for standard normal Z, Y ≈ −6Z − 0.1Z². Isserlis gives even moments 1, 3, 15 and vanishing odd moments. Raw moments of Y are −0.1, 36.03, −32.415. Variance is 36.02, third central moment −21.608 and skewness −0.099954.

At z = −2.32635, (a) VaR = 0.1 − √36.02 z = 14.062. (b) Substitute z + (z²−1)skewness/6 to obtain 14.503. Negative skew increases the magnitude of the left-tail loss.

### 15.21　把隐含波动率加入单日损益模型 / Adding implied-volatility risk

题 / Q p. 346　独立解答 / Further

**若 x 是标的日简单收益、v 是年化隐含波动率的百分点变动，ΔV≈−600x−1,000x²−2v。**

把 ΔS＝20x 代入 Delta 与 Gamma 项，再加每个百分点 −2 的 Vega。如果波动率变化写成小数 Δσ，则末项为 −200Δσ。

可设 x＝0.01Z₁，v＝sᵥ[ρZ₁＋√(1−ρ²)Z₂]，Z₁、Z₂ 独立标准正态，sᵥ 为每日波动率变化的标准差。

> 还需要估计 sᵥ 与相关性 ρ 才能给数值 VaR。年化波动率的每日变化不同于标的资产自身的日波动率。

**English**

Let x be the daily asset return and v the daily change in annualized implied volatility in percentage points. Substituting ΔS = 20x gives ΔV ≈ −600x − 1,000x² − 2v. In decimal volatility units the last term is −200Δσ. A possible model sets x = 0.01Z₁ and v = sᵥ[ρZ₁ + √(1−ρ²)Z₂] with independent standard normals. Estimate sᵥ and ρ before computing VaR. Asset volatility alone cannot supply them.

## 16　情景分析与压力测试 / Scenario Analysis and Stress Testing

### 16.1　如何设计三类压力情景 / Three ways to produce stress scenarios

题 / Q p. 362　书末 / Key p. 726

**可以冲击单一因子、重演历史联合变化，也可以由管理层构造前瞻情景。**

① 单因子法让一项利率或股价剧变，便于定位敏感度。② 历史法把某个危机日或一段时期的联合行情施加到今天的头寸上。③ 专家法从新事件出发，推演汇率、信用利差、融资和客户行为的连锁反应。

> 单因子法忽略联动，历史法受样本限制，专家法易有偏见。可交叉使用并纳入被迫平仓反馈。

**English**

Shock one factor to isolate sensitivity, replay joint moves from a crisis over today’s portfolio, or ask management to construct a forward-looking event with linked funding, spread and customer responses. The approaches respectively risk ignoring interactions, missing unprecedented events and embedding judgment bias. Add forced-sale feedback where relevant.

### 16.2　反向压力测试从哪里开始 / Reverse stress testing

题 / Q p. 362　书末 / Key p. 726

**先定义不可接受的结果，再反求造成该结果的情景。**

例如设定次日无法履约，列出提款、抵押品折扣和融资到账时间等变量，搜索使可用现金低于支付额的组合。也可在可行边界内最大化损失。

> 优化出的极端组合须检查经济合理性。可据此筛选正式压力测试情景、设计预警并提出应急融资方案，不直接给出发生概率。

**English**

Define failure first, such as inability to meet tomorrow’s payments. Search over outflows, collateral haircuts and borrowing delays for combinations that breach the cash constraint. One may also maximize loss within plausible bounds. Review the candidates for plausibility, select scenarios for stress tests and use them to design warning triggers and contingency funding. Optimization alone gives no event probability.

### 16.3　监管为何可能诱发温和情景 / Incentives to understate severity

题 / Q p. 362　书末 / Key p. 726

**如果更重的压力损失引致更高资本要求，机构自选情景时可能存在弱化假设的激励。**

资本占用和分配限制会影响经营目标。若同一团队既决定冲击幅度又承担测试结果的代价，就可能低估提款率、利差跳升或连锁抛售。

> 可用统一监管情景校准强度，并由独立团队质疑行内情景、复核反向压力结果。

**English**

A bank expecting higher capital requirements or payout constraints after severe stress losses has an incentive to choose milder outflows, spreads or feedback assumptions. This conflict is stronger when the scenario owner bears the cost. Supervisory benchmarks, independent challenge and reverse tests help reveal omissions.

### 16.4　交通灯期权的局限 / Traffic-light options

题 / Q p. 362　书末 / Key p. 726

**这类合约专门在监管预设的红灯或黄灯压力情景下支付，能改善测试指标，但覆盖范围可能很窄。**

若赔付取决于特定利率和股价组合，实际市场仅偏离其中一个触发条件，保险机构仍可能亏损却收不到预期赔付。

> 应测试触发点附近、不同路径及更严重情景，检查真实风险和合约赔付之间的基差。

**English**

These contracts pay in specified regulatory red or yellow stress scenarios. They can boost measured resilience while offering little protection against nearby combinations of rates and equities that miss a trigger. Test neighboring shocks, alternative paths and more severe cases to identify mismatches between the actual loss and the payoff.

### 16.5　管理层为何必须参与 / Why senior management matters

题 / Q p. 362　书末 / Key p. 726

**管理层掌握跨业务信息，也有权决定限额、资本和应急行动。**

业务团队知道具体头寸，高管则能识别多个部门共同依赖同一融资渠道等风险。参与设计及复核后，管理层更有能力判断情景可信度并把结果纳入经营计划。

> 每个重大缺口都应落实到负责人、截止日期和复测标准，避免报告交付后无人行动。

**English**

Executives can connect exposures across desks, identify common funding dependencies and authorize changes to limits or capital. Involvement in design and challenge makes stress results more credible and actionable. Assign an owner, deadline and retest criterion to each material shortfall.

### 16.6　由监管者指定情景的利弊 / Supervisory scenarios

题 / Q p. 362　书末 / Key p. 727

**优点是可比、能观察系统性脆弱点，也可抑制过于乐观的自评。缺点是银行可能减少自行设计压力情景的投入，忽略机构特有风险。**

统一冲击便于比较同一经济衰退对不同银行的影响，识别拥挤交易。若银行只针对已公布的考试情景优化，就可能遗漏自身的集中存款、特殊期权或融资风险。

> 保留监管统一情景，同时增加内部定制情景和反向压力测试。

**English**

Common shocks make results comparable, expose crowded risks and counter mild internal assumptions. Banks may nevertheless spend less time developing their own scenarios, optimize to the prescribed tests and neglect idiosyncratic exposures. Combine the common tests with institution-specific and reverse scenarios.

### 16.7　主观概率和客观概率 / Subjective and objective probability

题 / Q p. 362　书末 / Key p. 727

**客观估计来自重复观测的频率，主观概率表示基于判断的可信程度。**

过去 500 日里有 5 次损失超标，经验频率为 1%。专家为从未出现过的政策冲击指定 0.2% 属于主观判断。两者都需说明事件定义与时间跨度。

> 历史样本可能相关或已过时，主观估计则易受锚定影响。报告中应区分来源并测试概率变动。

**English**

Five breaches in 500 days imply an empirical frequency of 1%. Assigning 0.2% to a novel policy shock from expert judgment is subjective. Specify the event and horizon for both. Data may be dependent or stale, while expert judgments may be anchored. Document the source and test sensitivity.

### 16.8　七个压力情景如何改变历史 VaR / Adding seven stress scenarios

题 / Q p. 362　书末 / Key p. 727　· 口径核对 / Check

**新的一日 99% VaR 为约 653,541 美元。书末把七项概率总和写成 1.50%，正确是 1.55%，本题分位点未变。**

压力总权重＝2×0.5%＋2×0.2%＋3×0.05%＝1.55%。500 个历史情景各占 98.45%/500＝0.1969%。

按损失从大到小，累计到 70 万美元时包括 140、130、110、100、70 万的压力损失，以及历史 922,484 和 858,423 美元。累计 0.55%＋2×0.1969%＝0.9438%。再加入历史第 424 号情景后为 1.1407%，首次跨过 1%。

> 不能把压力概率直接加在原本总和为 100% 的历史分布上。保留书末 VaR 的同时应更正中间权重。

**English**

The assigned probabilities sum to 1.55%, correcting the key’s 1.50%. Each historical scenario receives 98.45%/500 = 0.1969%. At $700,000 the upper tail contains stress mass of 0.55% plus two historical observations, totaling 0.9438%. Adding historical scenario 424 raises this to 1.1407%, first crossing 1%. The one-day 99% VaR remains about $653,541.

### 16.9　改变四份看涨期权持仓后的最差情景 / Worst case after changing the option weights

题 / Q p. 362　书末 / Key p. 727　· 口径核对 / Check

**在指定范围内，最差点为标的 60 美元、波动率 30%，按题中数量直接计份，损失约 341.39 美元，与书末一致。**

沿例 16.1 固定剩余期限，r＝3%、无股息，行权价 (50,60,40,55)，期限 (1,1.5,0.8,0.5)。用 BSM 算四只看涨价格，乘以 (200,−70,−120,−60) 后加总。初始 S＝50、σ＝20% 时各项为 941.34、−164.39、−1,349.94、−78.36，总值 −651.352。

最小化组合价值，约束 40≤S≤60、10%≤σ≤30%。在 Solver 中设总价值为最小化目标，以 S 和 σ 为变量。独立网格和数值优化核对最低值 −992.743，初值减最低值得 341.391。

> 原例持仓表头为千份，金额却标百万美元，单位不自洽。若每份对应一单位标的，按千份应为约 341,391 美元。若按金额栏则为 341.39 百万美元。另算一天时间衰减，期限各减 1/365 年，最差点相同，损失变为 341.101 个表中金额单位。

**English**

At 3% with no income, value calls at strikes (50,60,40,55) and maturities (1,1.5,0.8,0.5), keeping maturities fixed as in Example 16.1. Weights (200,−70,−120,−60) give −651.352 at spot 50 and 20% volatility. Set Solver to minimize total value over spot and volatility on [40,60] × [10%,30%]. Independent optimization and a grid check give −992.743 at (60,30%), a loss of $341.391 using the given counts literally, as in the answer key. The example labels positions in thousands and values in millions inconsistently. Thousands of single-unit options imply $341,391. The value column instead implies $341.39 million. Reducing each life by 1/365 year gives 341.101 table units lost at the same worst point.

### 16.10　美式和上敲出期权的反向压力测试 / American and up-and-out stress tests

题 / Q p. 363　独立解答 / Further　· 口径核对 / Check

**(a) 美式最差点约为 S＝43.6307、σ＝18%，损失 112.412。(b) 连续监测上敲出最差点约为 S＝51.0543、σ＝19.4476%，损失 1.394。沿用例 16.1 的数值单位。**

采用原持仓 (250,−125,−75,−50)，区间为 [40,60] 和 [18%,30%]，期限固定。无股息、正利率下普通美式看涨不宜提前行权，等同欧式。原值 −25.893，最小值 −138.305。例题的最低波动率为 10%，对应最差点为 (45.99,10%)，损失 289.38。此处下限改为 18%，因而结果不同。

(b) 假设无返还、尚未触及 H＝65。令 C(S,K) 为普通看涨价格，D(S,H) 为到期价达到 H 时付 1 的现金数字期权价格。仅保留到期价低于 H 的看涨收益，现值 F(S)＝C(S,K)−C(S,H)−(H−K)D(S,H)。上敲出价＝F(S)−(H/S)^(2r/σ²−1)F(H²/S)。每项均改用此价，初值 −195.076，约束内网格和优化搜索得最低 −196.470。

> 敲出合约要用自身初值比较。这里按冲击过程中没有先碰障碍处理，离散监测或返还条款会改变结果。若每个期限再减去 1/365 年，(a) 和 (b) 的损失变为 112.793 和 1.672。按表头千份、每份对应一单位标的，金额单位为千美元。

**English**

Keep the original weights (250,−125,−75,−50) and fixed maturities. Minimize over spots 40–60 and volatilities 18–30%. (a) With positive rates and no income an American call equals a European call. Value falls from −25.893 to −138.305 at (43.6307,18%), a loss of 112.412 table units. The move from (45.99,10%) and a loss of 289.38 in the example reflects the higher volatility floor.

(b) Assume continuous monitoring, no prior hit and zero rebate at H = 65. Write F(S) = C(S,K) − C(S,H) − (H−K)D(S,H), where C is a vanilla call and D pays one at maturity if spot finishes at or above H. This restricts the call payoff to terminal spot below H. The knock-out price is F(S) − (H/S)^(2r/σ²−1)F(H²/S). Grid and optimization give an initial −195.076 and a minimum −196.470 at (51.0543,19.4476%), a loss of 1.394 in the same numeric convention. Use the barrier portfolio’s own baseline. With lives shortened by 1/365 year, the losses would be 112.793 and 1.672. If counts are in thousands at one unit per call, amounts are in $000s.

### 16.11　指数衰减与压力概率同时使用 / Exponential weighting with stress scenarios

题 / Q p. 363　独立解答 / Further　· 口径核对 / Check

**取 §12.3.1 的 λ＝0.995，新 VaR 为 858,423 美元，比示例 16.2 的 653,542 美元高约 204,881 美元。**

五个压力情景仍占 1%。历史第 i 个情景权重为 0.99×(1−λ)λ^(500−i)/(1−λ⁵⁰⁰)。历史第 427、429 号分别占 0.373805%、0.377571%。

从最差开始累加，至 90 万美元时权重＝0.05%＋0.05%＋0.373805%＋0.2%＝0.673805%。再加入 858,423 美元的情景，累计 1.051376%，首次超过 1%。

> 本题重分配历史概率权重。若按原始数据，示例基准为 653,541.44，新值为 858,423.49，差额 204,882.05 美元。与例题取整基准有约 1 美元的差异。

**English**

Retain 1% total stress mass. With λ = 0.995, historical weight i is 0.99(1−λ)λ^(500−i)/(1−λ⁵⁰⁰). Scenarios 427 and 429 receive 0.373805% and 0.377571%. Cumulative mass at $900,000 is 0.673805%. Adding $858,423 takes it to 1.051376%, crossing 1%. VaR rises from $653,542 to $858,423, up $204,881. Using the underlying data, the exact comparison is $858,423.49 less $653,541.44, an increase of $204,882.05. The example’s printed baseline accounts for the roughly $1 difference.

## 17　估计违约概率 / Estimating Default Probabilities

### 17.1　标普投资级评级的分界线 / S&P investment-grade boundary

题 / Q p. 390　书末 / Key p. 727

**本书给出的投资级从 AAA 到 BBB−，下一级 BB＋进入投机级。**

完整顺序为 AAA、AA＋、AA、AA−、A＋、A、A−、BBB＋、BBB、BBB−。其中 AAA 不再用正负号区分。

> 投资级是信用分组。某机构若只允许持有投资级资产，BBB− 降至 BB＋ 可能触发强制处置，尽管尚未违约。

**English**

The investment-grade ladder is AAA, AA+, AA, AA−, A+, A, A−, BBB+, BBB and BBB−. BB+ is the first speculative grade. A mandate tied to this boundary may force a sale on downgrade even when no payment has been missed.

### 17.2　违约强度的条件是什么 / What a hazard rate conditions on

题 / Q p. 390　书末 / Key p. 727

**违约强度 λ(t) 是在 t 时点仍未违约的条件下，单位时间内瞬时违约的速率。**

记违约时间为 τ，则在 τ＞t 的前提下，τ 落在 (t,t＋dt] 内的概率约为 λ(t)dt。存活概率 S(t)＝exp(−∫₀ᵗλ(u)du)。若 λ 恒定，一年违约概率为 1−e^(−λ)。

> 强度有每年的单位，有限期间概率是无量纲数。两者只在累计强度很小时近似相等。

**English**

Given survival to t, default in the following short interval dt has probability approximately λ(t)dt. Survival is S(t) = exp(−∫₀ᵗλ(u)du). For constant intensity the one-year default probability is 1−e^(−λ). An annualized intensity is a rate, only approximately equal to a small one-year probability.

### 17.3　B 级公司首年平均违约强度 / First-year B-rated intensity

题 / Q p. 390　书末 / Key p. 727

**约为每年 3.397%，按书末精度为 3.40%。**

表 17.1 首年累计违约率为 3.34%，则存活概率为 0.9666。解 e^(−λ×1)＝0.9666，得 λ＝−ln(0.9666)＝0.0339705。

> 3.34% 是这一年内违约的概率，负对数变换才把它转成连续时间强度。

**English**

Table 17.1 gives a first-year default probability of 3.34%, hence survival of 0.9666. Solve exp(−λ) = 0.9666 to obtain λ = −ln(0.9666) = 3.397% per year, or 3.40% rounded. The cumulative probability is slightly below the continuous intensity.

### 17.4　BB 级公司第三年条件违约强度 / Third-year BB-rated intensity

题 / Q p. 390　书末 / Key p. 727

**第三年条件违约概率约 1.5601%，对应年平均强度约 1.5724%。**

表中第二、三年累计违约率分别为 1.93%、3.46%。从起点算第三年违约概率为 1.53%，再除以存活至年初的 98.07%。

第三年条件存活率为 0.9654/0.9807，强度为 −ln(0.9654/0.9807)＝0.015724。

> 直接相减只得到无条件概率。用三年累计值除以三则把前两年的风险混入。

**English**

Subtract cumulative defaults at years three and two, 3.46% − 1.93% = 1.53%. Divide by year-two survival 98.07% for a conditional default probability of about 1.5601%. The annual intensity for year three is −ln(0.9654/0.9807) = 1.5724%. Subtraction alone gives an unconditional probability.

### 17.5　半年付息 CDS 卖方的现金流 / Semiannual CDS seller cash flows

题 / Q p. 390　书末 / Key p. 727

**卖方先收 8 次各 90 万美元，违约时另收约 30 万美元应计保费，支付 1.8 亿美元赔款。**

名义本金 3 亿美元，年保费率 60 bp＝0.006。在第 0.5、1、1.5、2、2.5、3、3.5、4 年各收 3 亿×0.006/2。第 4 年又 2 个月时，补收 3 亿×0.006×2/12。

回收报价为面值的 40%，现金赔付 3 亿×(1−0.4)。按教材把结算并入违约日，净流出 1.797 亿美元。

> 正常保费、应计保费与保护赔款分开列。违约结算后保费停止。

**English**

At 0.5, 1.0, …, 4.0 years the seller receives $300m × 0.006/2 = $0.9m each time. At four years and two months accrued premium is about $300m × 0.006 × 2/12 = $0.3m. Cash compensation is $300m(1−0.40) = $180m. Net settlement outflow is $179.7m if both settle together. Premiums then stop.

### 17.6　CDS 实物与现金结算 / Physical and cash CDS settlement

题 / Q p. 390　书末 / Key p. 727

**实物结算下保护买方交付合格债券并取得面值。现金结算下只支付面值与指定回收价值之差。**

例如名义本金 100，违约债券报价 35。实物交割时卖方付 100 并收到价值 35 的债券。现金结算时由拍卖或计算代理人确定最便宜可交割债券的回收报价，若为 35，卖方直接付 65。

> 两者在相同回收价下经济净额相近，实物结算仍存在采购可交付债券和交割风险。

**English**

With physical delivery the protection buyer tenders eligible defaulted debt and receives par. If face value is 100 and the debt trades at 35, the seller pays 100 and receives an asset worth 35. For cash settlement, an auction or calculation agent determines the cheapest deliverable bond’s recovery price. A price of 35 means the seller pays 65 directly. Physical delivery introduces sourcing and settlement risks.

### 17.7　历史违约概率与信用利差隐含概率 / Historical versus spread-implied probabilities

题 / Q p. 390　书末 / Key p. 728

**历史样本通常用于估计现实概率 P，市场利差反推的是定价用风险中性概率 Q。**

历史频率来自同评级群体的违约记录。市场价格还包含对经济衰退时共同违约的风险补偿，且可能有流动性影响。将全部利差都归因于违约会抬高推算的概率。

> 风险中性概率常高于历史概率，但两者差异随市场和样本而变。情景分析与信用 VaR 使用现实概率，估值则使用风险中性概率。

**English**

Historical cohorts estimate physical default frequency P. Market spreads imply pricing probabilities Q under an assumed recovery and discount curve. Systematic risk compensation and liquidity premia often make spread-implied rates larger. The gap is not fixed and need not hold in every sample. Use physical probabilities for scenario analysis and credit VaR, and risk-neutral probabilities for pricing.

### 17.8　CDS 保护腿的赔付公式 / CDS protection payment

题 / Q p. 390　书末 / Key p. 728

**违约触发时，保护买方收取 N(1−R)，卖方支付同额。**

N 为名义本金，R 为按面值计的结算回收比例。违约后债权只剩 NR，补足面值所需净额为 N−NR。例如 N＝1,000 万元、R＝35%，赔付 650 万元。

> 这是违约时的条件赔付。估值还要乘相应时期的违约概率并折现，保费腿另算。

**English**

On a credit event the buyer receives N(1−R). A claim with face value N retains value NR, so the shortfall is N−NR. For N = 10m and 35% recovery the payment is 6.5m. Its present value also requires default probabilities and discounting. Premiums belong to a separate leg.

### 17.9　由三年利差推算平均强度 / Implied intensity from a three-year spread

题 / Q p. 390　书末 / Key p. 728

**年均风险中性违约强度约为 0.7143%。**

应用式 (17.3)，利差约等于强度乘违约损失率。50 bp＝0.005，回收率 30%，故 λ≈0.005/0.70＝0.0071429。若假设强度固定，三年累计违约概率约为 1−exp(−3λ)＝2.12%。

> 50 bp 本身是年化利差，不要先除以剩余三年。近似还假定利差主要反映信用损失。

**English**

A 50 bp annual spread is 0.005. Dividing by loss given default 1−0.30 gives approximately 0.7143% per year. Under constant intensity cumulative three-year default probability is 1−exp(−3λ) ≈ 2.12%. The spread is already annualized and the approximation abstracts from noncredit premia.

### 17.10　由三年、五年利差引出远期强度 / Bootstrapping years four and five

题 / Q p. 390　书末 / Key p. 728

**五年平均 1.3333%，前三年平均 1.1667%，第 4–5 年平均约 1.5833%。**

损失率 60%。五年和三年平均强度分别为 0.008/0.6、0.007/0.6。把各均值乘相应年数得到累计强度。

后两年平均强度＝[5×(0.008/0.6)−3×(0.007/0.6)]/2。

> 要对累计强度做差。直接对两个年均利差做差不能得到远期风险。

**English**

With 60% loss given default, five- and three-year average intensities are 0.008/0.6 = 1.3333% and 0.007/0.6 = 1.1667%. Difference the integrated intensities and divide by two. [5(1.3333%)−3(1.1667%)]/2 ≈ 1.5833% for years four and five. Subtracting average spreads alone loses maturity weights.

### 17.11　信用 VaR 和衍生品定价各用哪种概率 / Credit VaR versus derivative valuation

题 / Q p. 390　书末 / Key p. 728

**(a) 信用 VaR 的实际风险情景使用现实概率 P。(b) 调整衍生品价格时采用市场校准的风险中性概率 Q。**

前者要估计未来损失发生的频率及分位数，需历史记录和前瞻修正。后者是求可交易价格中隐含的违约成本，需按风险中性贴现期望处理。

> 若信用 VaR 包含未来时点的盯市，外层 P 生成情景，内层仍可按该情景的 Q 价格重估。

**English**

(a) Use physical probabilities for real-world credit VaR scenarios because the target is a loss distribution. (b) Use market-calibrated risk-neutral probabilities for a derivative’s default adjustment because the target is a price. In mark-to-market VaR an outer physical scenario can still contain an inner risk-neutral revaluation.

### 17.12　债券回收率怎样定义 / Bond recovery convention

题 / Q p. 390　书末 / Key p. 728

**本章常用违约后约一个月的市场交易价格除以本金面值。**

若面值 100、违约后报价 32，回收率为 32%，面值口径违约损失率为 68%。抵押优先权和债务清偿顺序会影响报价。

> 违约后的市场报价反映等待和估值折扣，可能不同于多年后清算完毕实际收到的总现金。

**English**

The chapter commonly measures recovery by the market price roughly a month after default divided by face value. A price of 32 per 100 gives recovery 32% and face-based LGD 68%. Priority and collateral matter. The distressed price may differ from ultimate liquidation proceeds received years later.

### 17.13　将七年历史累计违约率逐行转成强度 / Checking all seven hazard rates

题 / Q p. 390　书末 / Key p. 728

**AAA、AA、A、BBB、BB、B、CCC/C 对应年强度依次为 0.073%、0.070%、0.109%、0.328%、1.330%、3.366%、10.118%。**

用表 17.4 七年累计违约率 0.51%、0.49%、0.76%、2.27%、8.89%、20.99%、50.75%，分别代入 λ＝−ln(1−Q₇)/7。以 BB 为例，−ln(0.9111)/7＝0.0133004。

> 与表 17.5 第二列吻合。表 17.4 开头重复列出 AA，可对照表 17.1 确认首行实际是 AAA。

**English**

Apply −ln(1−Q₇)/7 to 0.51%, 0.49%, 0.76%, 2.27%, 8.89%, 20.99% and 50.75%. The annual percentages are 0.073, 0.070, 0.109, 0.328, 1.330, 3.366 and 10.118. For BB the calculation is −ln(0.9111)/7 = 1.3300%. Table 17.1 identifies the duplicated first AA label in Table 17.4 as AAA.

### 17.14　四年期半年息债券的违约反推 / Calibrating a four-year coupon bond

题 / Q p. 390　书末 / Key p. 728　· 口径核对 / Check

**每年无条件风险中性违约概率约 2.7366%，按两位小数取 2.74%。**

面值 100，半年息 2。用 Σⱼ₌₁⁸ 2e^(−yj/2)＋100e^(−4y)，代 3% 与 5% 分别得 103.6565、96.1941。差额为 7.4624。

在 t＝1、2、3、4 的付息前违约，损失现值 Lₜ＝所有 t 及之后承诺现金流按 3% 折到今天的合计−30e^(−0.03t)。依次为 72.5729、69.5805、66.6765、63.8583。共 272.6881，故 Q＝7.4624/272.6881。

> 书末市场价写 96.16，按题设重算为 96.1941。违约发生在付息前，不能漏掉当期未付息票。

**English**

Discount eight coupons of 2 and final principal of 100 at continuous rates of 3% and 5%. Values are 103.6565 and 96.1941, versus the key’s printed market price 96.16. At each year-end just before payment, subtract discounted recovery of 30 from the PV of all still-promised payments, including the current coupon. Loss coefficients are 72.5729, 69.5805, 66.6765 and 63.8583. Equal unconditional masses give Q = 7.4624/272.6881 = 2.7366% per year.

### 17.15　三年和五年债券的两段违约概率 / Two buckets of default probabilities

题 / Q p. 390　书末 / Key p. 728　· 口径核对 / Check

**用未舍入价格逐段反推，前三年每年 Q₁＝1.6149%，后两年每年 Q₂＝2.5946%。书末第一段 1.57% 与其列式不符。**

面值 100，年息 4。用 3.5% 与各自到期收益率连续折现，三年券价差 101.22575−98.34617＝2.87958，五年券价差 101.97426−96.24260＝5.73166。

对年中违约 t，损失系数为该时点后各次合同现金流的无风险现值之和减 40e^(−0.035t)。三年券前三项之和 178.31381，五年券前后两段分别为 180.55934 和 108.52518。

先解 178.31381Q₁＝2.87958，再解 180.55934Q₁＋108.52518Q₂＝5.73166。

> 直接用书末舍入数据也有 (101.23−98.35)/178.31≈1.615%。两段都是从今天看各年度首次违约的无条件概率。

**English**

Per 100 face, discount annual coupons of 4 and principal at 3.5% and each market yield. Three- and five-year price gaps are 2.87958 and 5.73166. For each midyear default subtract 40e^(−0.035t) from today’s risk-free PV of all remaining payments. Summing by bucket gives 178.31381Q₁ = 2.87958 and 180.55934Q₁ + 108.52518Q₂ = 5.73166. Thus annual unconditional masses are 1.6149% and 2.5946%. The key’s 1.57% is inconsistent even with its own rounded first equation.

### 17.16　证明资产互换利差的现值恒等式 / Asset-swap spread identity

题 / Q p. 391　书末 / Key p. 729

**每单位本金的利差现值 V＝B*−B。**

从付债券现金流、收浮息的一方看，期初补差为 1−B。为便于比较，两条腿都在到期加回同一笔本金，净价值不变。浮息腿按重置日平价为 1，含利差为 1＋V，固定腿按无风险曲线折现为 B*。

零初始价值要求 1＋V＝B*＋1−B，移项即得。

> V 是利差现金流的现值。折算年化报价仍需除以对应付息频率下的年金现值。

**English**

From the fixed payer’s perspective, the upfront payment is 1−B. Add offsetting principal exchanges to both legs. The reset floating leg is worth par, or 1 + V including the spread. The promised fixed leg discounted without default is B*. Initial value zero implies 1 + V = B* + 1 − B, hence V = B* − B. Convert this PV to an annual spread using the appropriate annuity.

### 17.17　从股权看涨期权推出 Merton 信用利差 / Deriving Merton’s credit spread

题 / Q p. 391　书末 / Key p. 729

**s＝−ln[Φ(d₂)＋Φ(−d₁)/L]/T，其中 L＝De^(−rT)/V₀。**

股权 E₀＝V₀Φ(d₁)−De^(−rT)Φ(d₂)，所以债务价值 V₀−E₀＝V₀Φ(−d₁)＋De^(−rT)Φ(d₂)。

令债价等于 De^[−(r＋s)T]，两边同除 De^(−rT) 得 e^(−sT)＝Φ(d₂)＋Φ(−d₁)/L，取对数即可。

> 右边是有风险债价与无违约债价之比。因违约时仍有资产可回收，不能只保留存活概率项。

**English**

Equity is V₀Φ(d₁) − De^(−rT)Φ(d₂). Subtracting it from assets gives risky debt V₀Φ(−d₁) + De^(−rT)Φ(d₂). Equate this to De^[−(r+s)T] and divide by default-free debt. With L = De^(−rT)/V₀, e^(−sT) = Φ(d₂) + Φ(−d₁)/L. Taking logs gives s = −ln[Φ(d₂) + Φ(−d₁)/L]/T. The second term captures recovery in default.

### 17.18　从股权市值和波动率推算一年违约率 / One-year Merton default probability

题 / Q p. 391　书末 / Key p. 729

**资产价值约 680.125 万美元，资产波动率 14.8181%，一年风险中性违约概率 1.1539%。**

金额用百万美元。设 d₁＝[ln(V/5)＋0.04＋σ²/2]/σ，d₂＝d₁−σ。联立 VΦ(d₁)−5e^(−0.04)Φ(d₂)＝2 和 VσΦ(d₁)＝2×0.50＝1。

可从 V＝2＋5e^(−0.04)、σ＝1/V 开始数值求根，得到 V＝6.801247、σ＝0.148181、d₂＝2.272153。计算 Φ(−d₂)。

> 50% 是杠杆放大后的股权波动率。直接当资产波动率会严重改变违约估计。

**English**

In $m set d₁ = [ln(V/5)+0.04+σ²/2]/σ and d₂ = d₁−σ. Solve VΦ(d₁)−5e^(−0.04)Φ(d₂) = 2 and VσΦ(d₁) = 1. Starting near V = 2+5e^(−0.04) and σ = 1/V gives V = 6.801247 and σ = 14.8181%. Thus d₂ = 2.272153 and risk-neutral PD = Φ(−d₂) = 1.1539%. Equity volatility of 50% includes leverage.

### 17.19　季度付费 CDS 的完整卖方时间线 / Quarterly CDS seller timeline

题 / Q p. 391　书末 / Key p. 729

**前四年每季度收 100 万美元共 16 次，违约时收应计保费约 66.67 万美元，另支付 7,000 万美元。**

以 2023 年 6 月 20 日为起点，首笔在 2023 年 9 月 20 日，此后每年 3、6、9、12 月的 20 日收取 1 亿×4%/4，至 2027 年 6 月 20 日。

2027 年 8 月 20 日违约，按月比例应计 1 亿×4%×2/12。拍卖回收率 30%，卖方支付 1 亿×70%。

> 按教材简化假设，结算净流出约 6,933.33 万美元。实际合约的日计数、工作日调整和拍卖结算日可能不同。

**English**

Receive $100m × 4%/4 = $1m on each quarterly 20th from 20 September 2023 through 20 June 2027, totaling 16 payments. Default on 20 August 2027 produces accrued premium of $100m × 4% × 2/12 ≈ $666,667. Pay $70m given 30% auction recovery. Simplified net outflow is $69.333m. Actual day counts and settlement lags may differ.

### 17.20　保护买方怎样复制债券多空组合 / CDS buyer as a bond spread position

题 / Q p. 391　书末 / Key p. 729

**买入 CDS 保护约等于做多匹配的无风险债券并做空公司债。**

公司债多头加 CDS 保护，在无违约时取得公司债票息扣保费，违约时由保护弥补回收缺口，整体近似无风险债券。等式两边减去公司债，即得买方的多空复制。

> 复制要求期限、本金和现金流尽量匹配。融资成本、应计利息、可交割条款和交易对手风险会形成基差。

**English**

A corporate bond plus purchased protection roughly replicates a matched risk-free bond. Coupon less premium supplies carry and protection replaces lost principal on default. Subtracting the corporate bond gives long risk-free debt and short corporate debt. Funding, accrued interest, delivery terms and counterparty exposure create basis risk.

### 17.21　CDS 为何容易出现信息不对称 / Information asymmetry in CDS

题 / Q p. 391　书末 / Key p. 730

**不同参与者掌握的借款人履约信息和对信用事件的影响力可能不同。**

贷款银行可能较早看到现金短缺、契约违约或重组谈判。若其在市场充分知情前买入保护，卖方可能按偏低违约率报价，承担逆向选择损失。

> 还要区分签约前的私人信息与签约后激励变化。后者可能影响是否支持展期或重组。

**English**

A lender may observe liquidity problems, covenant breaches or restructuring talks before outsiders. Buying protection at stale spreads exposes sellers to adverse selection. Distinguish private information before the trade from later changes in incentives, such as whether a protected lender favors refinancing or restructuring.

### 17.22　折价债券的资产互换如何定价 / Asset swap on a discounted bond

题 / Q p. 391　书末 / Key p. 730

**每 100 面值，无风险价值 95.35795，预期违约损失现值 5.35795，年化资产互换利差约 125.91 bp。**

半年付息 2.5，A＝Σⱼ₌₁¹⁰e^(−0.03j)＝8.51045，故 B*＝2.5A＋100e^(−0.30)。扣市价 90 得损失现值。

买债的一方在互换期初补付 10，以后每半年付 2.5、收 100 本金上的浮息加利差。每半年利差额＝5.35795/A＝0.62957，年率＝2×0.62957/100。

> 补差 10 把买债的初始总支出推到平价。书末先将半年利差额取至 0.6296，年化为 125.92 bp，与保留全精度相差约 0.01 bp。

**English**

Per 100 face, ten semiannual discount factors sum to A = 8.51045. The risk-free bond costs 2.5A + 100e^(−0.30) = 95.35795. Subtract 90 for expected default-loss PV of 5.35795. The bond buyer pays 10 upfront, then pays 2.5 semiannually and receives floating plus spread on 100. Each spread payment is 5.35795/A = 0.62957, annualizing to 125.91 bp. Rounding each spread payment to 0.6296 first gives the key’s 125.92 bp.

### 17.23　每半年等无条件概率与等条件概率 / Equal unconditional versus conditional semiannual probabilities

题 / Q p. 391　独立解答 / Further

**(a) 每个时点的无条件违约概率为 0.83113%。(b) 每半年条件违约概率为 0.84803%。**

面值 100，六期现金流为前五期 3.5、最后 103.5。分别用每半年 2%、2.5% 折现，无风险价 108.40215，市价 105.50813，差额 2.89402。

在第 j 次付息前违约，Lⱼ＝Σₖ≥ⱼ CFₖ/1.02ᵏ−45/1.02ʲ，六项为 64.2845、61.7182、59.2022、56.7355、54.3172、51.9463。

(a) Q＝2.89402/348.20390。(b) 第 j 期无条件违约概率是 q(1−q)^(j−1)，数值解 ΣLⱼq(1−q)^(j−1)＝2.89402。

> 累计三年违约概率分别为 6Q＝4.9868% 和 1−(1−q)⁶＝4.9815%。条件概率方案必须先乘存活概率。

**English**

Discount coupons of 3.5 and final principal of 100 at 2% and 2.5% per half-year. Prices 108.40215 and 105.50813 imply a 2.89402 gap. Before coupon j, Lⱼ = Σₖ≥ⱼ CFₖ/1.02ᵏ − 45/1.02ʲ. Coefficients are 64.2845, 61.7182, 59.2022, 56.7355, 54.3172 and 51.9463.

(a) Equal masses Q = 2.89402/348.20390 = 0.83113%. (b) Solve ΣLⱼq(1−q)^(j−1) = 2.89402 to obtain conditional q = 0.84803%. Cumulative three-year risks are 6Q = 4.9868% and 1−(1−q)⁶ = 4.9815%.

### 17.24　用两只短债逐年反推违约率 / Bootstrapping two annual default masses

题 / Q p. 391　独立解答 / Further

**第一年无条件概率 2.2269%，第二年无条件概率 3.9588%。给定已存活一年，第二年条件概率为 4.0490%。**

面值 100，按连续复利。第一只价差为 108(e^(−0.045)−e^(−0.06))＝1.53716。若半年处违约，损失现值为 108e^(−0.045)−35e^(−0.0225)＝69.02643，二者相除得 Q₁。

两年券无风险价 8e^(−0.045)＋108e^(−0.09)＝106.35255，按 6.6% 得市价 102.13387。若 t＝0.5 或 1.5 违约，剩余现金流现值减回收现值得 72.13125、65.98910。解 72.13125Q₁＋65.98910Q₂＝4.21867。

> 第二年条件概率是 Q₂/(1−Q₁)。第二只债的第一年损失系数与第一只不同，不能直接扣掉第一只的价差。

**English**

The one-year price gap is 108(e^(−0.045)−e^(−0.06)) = 1.53716. Midyear loss PV equals 108e^(−0.045)−35e^(−0.0225) = 69.02643, giving Q₁ = 2.2269%. For two years, discount 8 and 108 at 4.5% and 6.6% continuously. The unrounded price gap is 106.35254786−102.13387438 ≈ 4.21867. Subtract discounted recovery from remaining payment PV at each midyear and solve 72.13125Q₁ + 65.98910Q₂ = 4.21867. Thus Q₂ = 3.9588% unconditionally, or 4.0490% conditional on survival.

### 17.25　Merton 模型的预期损失、违约概率与回收率 / Two-year Merton loss, default and recovery

题 / Q p. 392　独立解答 / Further

**两年风险中性违约概率约 15.6128%，预期违约损失现值约 21.986 万美元，占无违约价值 1.6526%。条件回收率约 89.4150%。**

金额用百万美元。d₁＝[ln(V/15)＋(0.06＋σ²/2)×2]/(σ√2)，d₂＝d₁−σ√2。联立 VΦ(d₁)−15e^(−0.12)Φ(d₂)＝4 和 VσΦ(d₁)＝4×0.60，解得 V＝17.08395、σ＝15.7618%，d₂＝1.01050。

PD＝Φ(−d₂)。无违约债务现值 15e^(−0.12)＝13.30381，有风险债务为 V−4＝13.08395，差额 0.21986。归一化预期损失＝0.21986/13.30381，条件回收率＝1−0.016526/0.156128。

> 若按到期未折现金额表达，预期损失约 24.789 万美元。条件回收率要先把无条件损失率除以 PD。

**English**

In $m use d₁ = [ln(V/15)+(0.06+σ²/2)×2]/(σ√2), d₂ = d₁−σ√2. Solve VΦ(d₁)−15e^(−0.12)Φ(d₂) = 4 and VσΦ(d₁) = 2.4. This gives V = 17.08395, σ = 15.7618%, d₂ = 1.01050 and risk-neutral PD = 15.6128%.

Riskless debt PV is 13.30381 and risky debt V−4 = 13.08395. Expected loss PV is $0.21986m, or 1.6526% of riskless debt, equivalent to $0.24789m at maturity. Conditional recovery is 1−0.016526/0.156128 = 89.4150%.

## 18　估值调整 / xVAs

### 18.1　新增交易为何可能降低信用敞口 / Can adding a trade reduce exposure?

题 / Q p. 409　书末 / Key p. 730

**同一可执行净额结算协议下，要看新交易与原组合在未来各场景的价值是否互相抵消。**

忽略抵押品，某一未来时点原组合市值为 V，新交易为 X。敞口变化是 max(V＋X,0)−max(V,0)。若 V＝100，新增 X＝30 使敞口增加 30，而 X＝−60 会使敞口从 100 降到 40。对各路径求平均即可判断预期敞口如何改变。

> 今日成交价为零的远期也会改变未来敞口。如果不允许净额结算，通常要分开取正值，不能用它抵销旧敞口。

**English**

Within an enforceable netting set and ignoring collateral, the exposure change on a future path is max(V＋X,0)−max(V,0), where V is the old portfolio and X the new trade. For V = 100, adding 30 raises exposure by 30 while adding −60 reduces it to 40. Average these changes across scenarios to obtain the change in expected exposure. Even an initially zero-value forward can be a hedge. Separate netting sets generally require separate positive parts.

### 18.2　能否用交易对手自己的股票作抵押 / The counterparty’s own shares as collateral

题 / Q p. 409　书末 / Key p. 730

**不宜接受其自身股票作为主要信用保障，应要求与其违约风险关联较弱且容易变现的资产。**

抵押品必须在对手违约时仍有价值。对手经营恶化时，其股价可能先行下跌，正式违约时股东又排在债权人之后，股票价值可能接近零。这是典型的特定错向风险。

> 即使今日按市价足额，违约时的折后变现额仍可能极低。普通波动率折扣很难覆盖违约跳跌。

**English**

Seek liquid collateral with little dependence on the pledgor’s credit. The firm’s shares may fall as its condition worsens and be nearly worthless in default because equity ranks behind creditors. This is specific wrong-way risk. Collateral that covers the mark today can offer little protection at close-out, even after an ordinary volatility haircut.

### 18.3　两个交易对手的敞口怎样合并 / Aggregating two different counterparties

题 / Q p. 409　书末 / Key p. 730

**（a）对。（b）对。（c）一般不对。**

两对手没有跨对手净额结算。记各自非负敞口为 X、Y，贴现违约损失为 Lₓ、Lᵧ。期望的线性性给出 E(X＋Y)＝E(X)＋E(Y)，E(Lₓ＋Lᵧ)＝E(Lₓ)＋E(Lᵧ)，无须独立。

反例是 X、Y 独立，各以 4% 概率为 100，其余为 0。单项 95% 分位数都为 0，但合计为零的概率只有 0.96²＝92.16%，合计不超过 100 的概率为 99.84%，故合计 95% 分位数为 100。

> 期望敞口和预期损失可加。要得到组合潜在未来敞口的分位数，必须保留联合情景。

**English**

(a) True. (b) True. (c) Generally false. With separate counterparties, total exposure is X＋Y and total discounted loss is Lₓ＋Lᵧ. Expectations add in both cases even under dependence.

Suppose independent exposures each equal 100 with probability 4% and zero otherwise. Each 95th percentile is zero. The sum is zero with probability 0.96² = 92.16% and at most 100 with probability 99.84%, so its 95th percentile is 100. A portfolio exposure quantile requires joint scenarios.

### 18.4　多头远期的信用风险落在哪一条腿 / Which forward leg carries credit risk?

题 / Q p. 410　书末 / Key p. 730

**只考虑对手到期违约，多头远期等于买入有对手风险的看涨期权，再卖出无违约风险的看跌期权。**

相同到期日、执行价 K 下，Sₜ−K＝max(Sₜ−K,0)−max(K−Sₜ,0)。若 Sₜ＞K，银行有应收款，对手违约时可能只收回 R 倍。这只影响看涨腿。若 Sₜ＜K，银行自己要付款，设银行履约，则欠款仍须全付，对应卖出看跌腿。

> 这种拆分依赖无抵押、无其他交易和单边违约假设。到期前可能提前终止时，要逐期估计正敞口。

**English**

For a solvent holder facing only counterparty default at maturity, Sₜ−K = max(Sₜ−K,0)−max(K−Sₜ,0). Above K the holder is owed money and may recover just a fraction R, so the long call is exposed. Below K the holder must pay in full, just like a short default-free put. This decomposition assumes a single uncollateralized trade. Earlier close-out would require valuing positive exposure at each possible default time.

### 18.5　120 个基点使三年期权贵估多少 / Three years of a 120 bp spread

题 / Q p. 410　书末 / Key p. 731　· 口径核对 / Check

**信用调整后为无违约报价的 96.464%，需下调 3.536%。原报价相对调整后价格高 3.666%。**

设期权权利金已付，只有到期非负现金流。若违约与敞口独立，且与同期限无担保零息债同顺位、同回收率，则二者按相同比例折价。依式（18.9），C信用＝C₀×exp(−0.012×3)＝0.964640 C₀。

调减比例为 1−exp(−0.036)，若以调整后公允价值为分母则为 exp(0.036)−1。

> 书末约 3.6% 是粗略值。要说清分母，120 bp 是年化 1.2%，并非三年总折扣。

**English**

For a prepaid, unsecured option with a single nonnegative payoff, independent default and the same seniority and recovery as the issuer’s zero, equation (18.9) gives Ccredit = C₀ exp(−0.012×3) = 0.964640 C₀. The reduction is 3.536% of the default-free quote. Relative to fair credit-adjusted value, the quote is exp(0.036)−1 = 3.666% too high. The book’s roughly 3.6% is a first-order estimate.

### 18.6　评级触发条款会不会加速违约 / Can a trigger accelerate default?

题 / Q p. 410　书末 / Key p. 731

**会。集中触发的追保或提前结算可能造成流动性危机。**

一家公司评级跌破约定门槛后，多家交易商同时要求它为负市值头寸补交现金抵押。公司可能有长期资产却缺少当日现金，被迫折价卖出资产，损失又使融资更困难，最终无法按期支付。

> 单家交易商希望减少违约时的无担保余额。评估条款时还要汇总所有类似协议在同一次降级下的现金需求。

**English**

Yes. A downgrade may activate many clauses at once. Dealers facing the firm’s negative marks demand cash collateral or early settlement. An otherwise viable firm may have insufficient immediate liquidity, sell assets at distressed prices, lose funding access and miss a payment. A clause can protect one dealer while the combined demands raise the firm’s probability of default. Stress the simultaneous cash requirement.

### 18.7　错向与正向风险各举两例 / Two examples of each direction of dependence

题 / Q p. 410　书末 / Key p. 731

**从交易商视角，错向是正敞口变大时对手更可能违约，正向是正敞口变大时对手更安全。**

（a）交易商向同一行业的机构买 CDS 保护，行业承压时参考实体利差走阔，保护升值，卖方偿付能力也变差。又如高杠杆客户大量做多外币，汇率暴跌时交易商远期应收增加，客户却可能资不抵债。

（b）交易商向与参考实体信用相关的机构卖 CDS，利差收窄时交易商头寸升值，买方信用通常也改善。又如产油商卖出部分未来产量的远期，油价上涨时交易商多头升值，产油商未套保收入也增加。

> 先写下谁欠谁钱，再判断那个状态下欠款人的信用。生产商可能先要补保证金、后才收到货款，现金流时差会削弱正向效应。

**English**

(a) Wrong-way risk arises when dealer exposure and counterparty default likelihood rise together. A dealer buying CDS protection from a firm in the reference industry gains as the industry deteriorates, just when the seller weakens. A leveraged client long foreign currency may become insolvent as that currency falls and the dealer’s receivable rises.

(b) For a dealer selling CDS to a correlated buyer, narrowing spreads increase dealer value and usually improve buyer credit. A producer selling part of its oil forward owes more to the dealer as oil rises, yet earns more on unhedged output. Margin calls before sales receipts can weaken this right-way effect.

### 18.8　补救期如何进入敞口模型 / Cure period in the exposure model

题 / Q p. 410　书末 / Key p. 731

**本章的补救期指对手停止补交抵押品至交易提前终止、完成平仓的时间，也称保证金风险期。**

若模型在 τ 时点结算，补救期为 c，要按 τ−c 时点组合市值和 CSA 条款求出可用抵押品 C，再按 τ 市值 V 计算 max(V−C,0)。例如 10 天前抵押 45，今天应收 50，仍有 5 暴露。

> 风险来自这段时间内的市值变动。即使每天追保，也不能假定违约结算日一定有足额抵押。

**English**

Here the cure period, or margin period of risk, runs from the cessation of collateral updates to early termination and close-out. For a close-out at τ and interval c, use the CSA and value at τ−c to determine collateral C. Exposure is max(V(τ)−C,0). If 45 was posted ten days ago and the claim is now 50, the gap is 5. Daily margining still leaves risk during this interval.

### 18.9　为什么不能逐笔算完 CVA 再相加 / Why stand-alone CVAs do not add

题 / Q p. 410　书末 / Key p. 731

**同一净额结算组内，先合并市值、扣抵押，再取正值。顺序颠倒会丢失抵销作用。**

某场景两笔市值分别为 100 和 −80，无抵押。违约终止后净债权只有 max(100−80,0)＝20，逐笔取正却得到 100。CVA 要用组内净敞口逐期折现，再乘各期违约概率与损失率求和。

> 给新业务报价时，可算 CVA(新组合)−CVA(原组合) 作为增量成本。它可能为负，也会随已有头寸而变。

**English**

Close-out applies to the enforceable netting set. Net market values and deduct shared collateral before taking the positive part. With marks of 100 and −80 and no collateral the actual claim is 20, while separate positive parts total 100. Weight the discounted net exposures by default probabilities and loss severity. For pricing, incremental CVA equals portfolio CVA after the trade minus CVA before it and can be negative.

### 18.10　银行信用恶化为什么可能出现账面收益 / Why own-credit deterioration can show a gain

题 / Q p. 410　书末 / Key p. 731

**银行自身信用利差走阔可能使 DVA 增大，从而抬高衍生品的账面净值。**

按本章口径，净值＝无违约价值−CVA＋DVA。银行在负市值场景下欠对手钱，自身违约概率上升使对手预期收不回的金额增加。这笔损失的现值来自对手视角的 CVA，对银行则是正的 DVA。

> 这是自身负债公允价值下降产生的估值效应，没有带来同额经营现金流。信用改善时还可能转回。

**English**

The chapter values the book as default-free value minus CVA plus DVA. Where the bank owes money, a higher own default probability raises the expected shortfall to the counterparty. Its discounted cost is the counterparty’s CVA and the bank’s positive DVA. Other things equal, a lower fair value of liabilities can lift reported earnings. It supplies no matching operating cash and can reverse if credit improves.

### 18.11　本章把哪部分 CVA 波动归入市场风险 / Which CVA movement does the chapter classify as market risk?

题 / Q p. 410　书末 / Key p. 731

**按书末答案，重点是对手信用利差变化导致的 CVA 重估风险。**

在 CVA＝(1−R)Σqᵢvᵢ 中，利差曲线变化会改变隐含的各期违约概率 qᵢ。即使对手没有违约、贴现敞口 vᵢ 不动，利差走阔也可能使 CVA 上升、交易账面价值下降。

> 利率、汇率等变化还会通过 vᵢ 影响 CVA。本题按本章对两类渠道的区分作答。

**English**

The answer key singles out repricing due to counterparty credit-spread changes. In CVA = (1−R)Σqᵢvᵢ the spread curve changes implied default probabilities qᵢ. Even at unchanged discounted exposure vᵢ and without a default, wider spreads can increase CVA and reduce book value. The chapter separately identifies changes in vᵢ driven by rates, FX and other underlying prices.

### 18.12　零门槛双向追保何时仍会损失 / Loss despite a two-way zero-threshold CSA

题 / Q p. 410　书末 / Key p. 731

**若结算前 10 天内组合价值向交易商有利方向变动，对手违约又不能全额偿还，就会有损失。**

设 τ 为模拟区间中点，以收到抵押为正、交出为负。按双向零门槛协议，冻结的抵押 C＝V(τ−10天)。结算敞口＝max[V(τ)−V(τ−10天),0]。若 45→50，欠补 5。若 −50→−45，交易商先前多交 5，也有 5 应收退还。

> 两例违约损失都是 5×(1−R)。组合市值仍为负也能产生信用损失，判断的是冻结期内市值增量。

**English**

Take received collateral as positive and posted collateral as negative. At an interval midpoint τ after a ten-day freeze, C = V(τ−10 days) and exposure is max[V(τ)−V(τ−10 days),0]. A move from 45 to 50 leaves 5 uncollected. A move from −50 to −45 leaves 5 of the dealer’s excess collateral to recover. Either costs 5×(1−R) on default. The key condition is a favorable change to the dealer, even if its final mark remains negative.

### 18.13　黄金远期逐月中点估算 CVA / Monthly midpoint CVA for the gold forward

题 / Q p. 410　独立解答 / Further

**CVA 约为每盎司 5.7264 美元，100 万盎司合计约 572.64 万美元。**

例 18.3 中银行以 1,500 买入两年期黄金，当前远期价 1,600。第 i 月中点 tᵢ＝(i−0.5)/12，i＝1,…,24。令 d₁＝[ln(1600/1500)＋0.02tᵢ]/(0.2√tᵢ)，d₂＝d₁−0.2√tᵢ，Φ 为标准正态分布函数。

多头的贴现正敞口 vᵢ＝e^(−0.05×2)[1600Φ(d₁)−1500Φ(d₂)]。第 1、24 月为 91.8748、205.4329，前后 12 个月分别求和得 1558.8851、2232.7686。CVA＝0.70×(0.001667×1558.8851＋0.0025×2232.7686)＝5.7264。

> 月违约概率按题给无条件值直接加权。公式已把远期剩余期限及敞口时点两段折现合并，不能再贴现。相比例题年中法的 5.77，细分后略低。

**English**

CVA is $5.7264 per ounce, about $5.7264 million for a million ounces. For monthly midpoints tᵢ = (i−0.5)/12, i = 1,…,24, set d₁ = [ln(1600/1500)＋0.02tᵢ]/(0.2√tᵢ), d₂ = d₁−0.2√tᵢ. With Φ the standard normal CDF, the long’s discounted exposure is vᵢ = exp(−0.05×2)[1600Φ(d₁)−1500Φ(d₂)].

The first and last values are 91.8748 and 205.4329. The two yearly sums are 1558.8851 and 2232.7686. At 30% recovery, CVA = 0.70×(0.001667×1558.8851＋0.0025×2232.7686) = 5.7264, slightly below the annual midpoint estimate of 5.77. These are unconditional monthly default weights and the exposures already include all discounting.

### 18.14　黄金远期的银行 DVA / Bank DVA on the gold forward

题 / Q p. 410　独立解答 / Further

**DVA 约为每盎司 0.97203 美元，100 万盎司合计约 97.20 万美元。**

银行违约时矿商只在银行远期价值为负时受损，故算矿商的看跌型敞口。取 24 个月中点 t＝(i−0.5)/12，d₁＝[ln(1600/1500)＋0.02t]/(0.2√t)，d₂＝d₁−0.2√t。

每月贴现负敞口的绝对值 uᵢ＝e^(−0.1)[1500Φ(−d₂)−1600Φ(−d₁)]，也等于上题 vᵢ−100e^(−0.1)。首末月为 1.3910、114.9492，合计 1620.0439。DVA＝(1−0.40)×0.001×1620.0439＝0.97203。

> 要同时换成对手的敞口、银行的违约概率和对手的回收率。在银行定价中 DVA 是加项。

**English**

DVA is $0.97203 per ounce, or about $972,026 for the position. The miner is exposed when the bank’s long forward is negative. For t = (i−0.5)/12 and i = 1,…,24 set d₁ = [ln(1600/1500)＋0.02t]/(0.2√t), d₂ = d₁−0.2√t.

The miner’s discounted put-like exposure is uᵢ = exp(−0.1)[1500Φ(−d₂)−1600Φ(−d₁)]. By parity it is the bank’s discounted positive exposure less 100 exp(−0.1). First and last are 1.3910 and 114.9492, summing over all months to 1620.0439. Use the bank’s monthly default probability and the miner’s recovery. DVA = 0.60×0.001×1620.0439 = 0.97203, added to the bank’s value.

### 18.15　欧式看涨期权延期付费后的双边信用风险 / Deferring a call premium creates two-sided risk

题 / Q p. 410　独立解答 / Further

**每股美元计，（a）8.41331。（b）8.24504。（c）若将（a）的权利金延至到期，买方违约成本减少 0.07544。（d）卖方的违约损失现值为 0.04641，含延期付款的合约对买方净值 −0.04641，对卖方 ＋0.04641。**

（a）以 C(K) 表示执行价 K 的无违约看涨价值。d₁＝[ln(52/50)＋0.05＋0.30²/2]/0.30＝0.44740，d₂＝0.14740，C(50)＝52Φ(d₁)−50e^(−0.05)Φ(d₂)＝8.41331。（b）若现在付费，到期卖方违约且零回收时买方损失全部正收益，故 CVA＝2%×8.41331＝0.16827，调整价为 0.98×8.41331。

（c）固定延期支付额 A＝8.41331e^0.05＝8.84467，约定到期净额结算。买方净收入 X＝max(S₁−50,0)−A。X 的正部等于执行价 50＋A 的看涨收益，现值为 C(58.84467)＝4.64132。买方 CVA 变为 0.02×4.64132＝0.09283，减少 0.16827−0.09283＝0.07544。若题中权利金指（b）的 8.24504，同法得 A＝8.66777，节省 0.07427。

（d）沿用（a）价延期，X 的无违约净现值为零，正负两侧敞口现值相等。卖方在 X＜0 时面临买方违约，CVA 为 0.01×4.64132＝0.04641。买方净值＝0−0.09283＋0.04641，卖方相反。若沿用（b）价延期，卖方 CVA＝0.04532，买方净值为 0.11958。

若改求使初始净值为零的权利金现值 P，令 U＝C(50＋Pe^0.05)，卖方敞口现值为 U−C(50)＋P。仅卖方可能违约时，解 C(50)−P−0.02U＝0，得 P＝8.31983。双方都有违约风险时，解 C(50)−P−0.02U＋0.01[U−C(50)＋P]＝0，得 P≈8.36626，到期付 8.79521。

> 假定两方违约分别作用于应收方向，忽略共同违约。延期使权利金抵销部分买方应收，也使卖方在期权虚值时面临收不到钱的风险。固定合同的净值与重新议定的公平权利金是不同数值。

**English**

(a) Let C(K) be the default-free call. Here d₁ = [ln(52/50)＋0.05＋0.30²/2]/0.30 = 0.44740 and d₂ = 0.14740. C(50) = 52Φ(d₁)−50 exp(−0.05)Φ(d₂) = $8.41331. (b) With upfront payment, independent seller default and zero recovery, buyer CVA is 0.02×8.41331 = $0.16827. Value is $8.24504.

(c) Defer the clean premium with interest to A = 8.41331 exp(0.05) = $8.84467 and net at maturity. The buyer receives X = max(S₁−50,0)−A. Its positive part is a call payoff with strike 50＋A and PV $4.64132. Buyer CVA falls to $0.09283, saving $0.07544. Deferring the price from (b) instead gives A = $8.66777 and saves $0.07427.

(d) Under the clean-premium convention X has zero clean PV, so each side’s discounted positive exposure is $4.64132. The seller is at risk when X is negative. Its CVA is 1%×4.64132 = $0.04641. Ignoring joint default, the fixed contract including payment is worth −$0.04641 to the buyer and ＋$0.04641 to the seller. Using the deferred (b) price instead gives seller CVA $0.04532 and buyer net value $0.11958.

For a fair premium PV P let U = C(50＋P exp(0.05)). The seller’s exposure PV is U−C(50)＋P. With only seller default, C(50)−P−0.02U = 0 gives P = $8.31983. With bilateral risk, solve C(50)−P−0.02U＋0.01[U−C(50)＋P] = 0 for $8.36626 today or $8.79521 at maturity. Netting reduces the buyer’s exposure while creating a premium receivable for the seller.

### 18.16　按银行三年期利差调整期权报价 / Pricing a bank option at a 210 bp spread

题 / Q p. 411　独立解答 / Further

**按本章单笔无抵押三年期权的假设，合理买价约为 3.85 美元。**

210 bp＝0.021。按式（18.9）将无违约价格乘以同期限银行零息债与无风险零息债的价格比，得 4.10×exp(−0.021×3)＝3.84967 美元，信用折价约 0.25033 美元。

> 题目只给出三年期利差，默认期权也是三年、仅到期支付、与银行债同顺位和回收率，且敞口独立于违约。期限不同要另找相应利差。

**English**

Assume a three-year standalone unsecured option with a single maturity payment, independent exposure and default, and the same seniority and recovery as the bank’s zero. The risky-to-riskless zero price ratio is exp(−0.021×3). Pay 4.10×exp(−0.063) = $3.84967 or about $3.85, a $0.25033 reduction. The question gives only a three-year spread. A different expiry would require a matched spread.

## 19　信用风险价值 / Credit Value at Risk

### 19.1　三种信用组合模型如何确认损失与相关性 / Loss timing and dependence across models

题 / Q p. 426　书末 / Key p. 731

**（a）Vasicek 和 CreditRisk+ 按违约确认损失，CreditMetrics 也对评级迁移引起的价值变化计损益。（b）前两者分别靠共同正态因子和随机违约率，第三种靠相关的评级迁移。**

Vasicek 用单因子高斯 Copula 连接违约时间。经济因子走弱，多家债务人同时越过违约阈值的可能性上升。CreditRisk+ 先抽共同或分行业的违约强度，再抽各组违约笔数。给定强度可条件独立，混合后仍会聚集违约。

CreditMetrics 把相关高斯变量按迁移矩阵阈值映射到评级或违约，再以各等级利差或违约回收额重估。升级也可能产生收益。

> 若借款人今年 A 降至 BBB、明年违约，前两种模型把损失放在明年，CreditMetrics 今年就可体现部分跌价。

**English**

(a) Vasicek and CreditRisk+ recognize default losses. CreditMetrics revalues migrations, so downgrades can produce losses before default and upgrades can produce gains. (b) Vasicek links default times with a one-factor Gaussian copula. CreditRisk+ mixes conditionally independent counts over a shared or sector-specific random intensity, clustering defaults. CreditMetrics maps correlated Gaussian draws through rating thresholds and reprices at the resulting spread or recovery. A downgrade this year followed by default next year can therefore spread losses over both years in CreditMetrics.

### 19.2　恒定风险水平假设 / Constant level of risk

题 / Q p. 426　书末 / Key p. 732

**假设定期再平衡，让组合每个新期间都从原来的风险等级出发。**

例如期初全持有 BBB 债券。月末对变级头寸先按当时价格结算损益，再卖出并换回 BBB 债券。下一月再次使用 BBB 的迁移行。若按表 19.3 每月违约率为 0.01%，每次独立替换时，一年恰好一次违约的概率为 12×0.0001×0.9999¹¹≈0.11987%，至少一次为 1−0.9999¹²≈0.11993%，均低于表 19.1 买入持有的 0.17%。

> 再平衡不会消除已经产生的损失，还需要足够的市场流动性。若银行实际上无法及时卖出降级资产，这一假设可能低估尾部风险。

**English**

Periodically rebalance back to the original risk profile. A BBB portfolio recognizes marks on migrated bonds, sells them at month-end and replaces them with BBB paper. Each month then begins from the BBB transition row. With independent monthly resets and rounded monthly default probability 0.01%, exactly one default has probability 12×0.0001×0.9999¹¹ ≈ 0.11987%. At least one has probability 1−0.9999¹² ≈ 0.11993%. Both fall below the buy-and-hold figure of 0.17%. Rebalancing leaves realized losses in place and can understate tail risk if downgraded assets cannot be sold promptly.

### 19.3　两年迁移矩阵与 AAA 的去向 / Two-year migration from AAA

题 / Q p. 426　书末 / Key p. 732　· 口径核对 / Check

**按行归一后，初始 AAA 两年后为 AAA 的概率约 80.79%，为 AA 的概率约 16.90%。完整矩阵见附表。**

以表 19.1 的百分数除以 100 得矩阵 P，D 为吸收态。假设转移规律不变且下一年只取决于当时评级。两年矩阵为 P²，第 i 行第 j 列等于 ΣₖPᵢₖPₖⱼ。

例如 AAA 回到 AAA 的路径包括连续留级 0.8985²、先降为 AA 再升回 0.0935×0.0050 等。用印刷数直接相乘，第一行前两格为 80.777151% 和 16.896309%，行和为 99.979164%。逐格除以这一行的总概率后为 80.793985% 和 16.899830%。附表逐行作同样处理。

> 表 19.1 的四舍五入使部分行和偏离 100%。归一后与书末结果吻合。期末仍为 AAA 包括中途降级后升回的路径。

**English**

After row normalization, AAA ends at AAA with probability 80.79% and at AA with probability 16.90%. The exhibit gives all rows. Divide Table 19.1 by 100 to obtain P, keep D absorbing and assume a time-homogeneous Markov chain. Each entry of P² is ΣₖPᵢₖPₖⱼ. Returning to AAA includes 0.8985² and the path through AA, 0.0935×0.0050, among others.

The printed inputs yield 80.777151% and 16.896309% in a row totaling 99.979164%. Rescaling each row to sum to one gives 80.793985% and 16.899830%, consistent with the key. End ratings allow intervening downgrades and recoveries.

![19.3](figures/19.3.svg)

### 19.4　半年迁移矩阵与最高评级 / Six-month rating transitions

题 / Q p. 426　书末 / Key p. 732　· 口径核对 / Check

**半年后 Aaa 仍为 Aaa 约 94.78%，迁至 Aa 约 4.92%。这里按表中 AAA 和 AA 对应理解，完整矩阵见附表。**

设表 19.1 的年度概率矩阵为 P。时齐模型要求半年矩阵 H 满足 H×H＝P。按附录 J，若 P＝XΛX⁻¹，就把各特征值开平方，得 H＝XΛ^(1/2)X⁻¹。用六版表数据独立计算，首两格为 94.78240%、4.91959%。

原始平方根有极小负数，如 AAA 到 D 为 −0.003369%。附表将负值截为零后逐行归一，首两格为 94.78383%、4.91967%。处理后的矩阵可作概率近似，其平方不再精确等于原表。

> 作者网站的 TransitionMatrixCalculations4e.xls 预填九状态矩阵，分组和数据不同。本解沿用其矩阵幂方法并代入六版八状态表。不能对每个概率单独开平方。结果指期末等级，无法保证期间从未变级。

**English**

Read Aaa and Aa as AAA and AA. At six months the probabilities are 94.78% and 4.92%. For the annual matrix P, seek H with H×H = P. With P = XΛX⁻¹, Appendix J gives H = XΛ^(1/2)X⁻¹, taking roots of eigenvalues. Independently applying this method to the sixth-edition eight-state table gives 94.78240% and 4.91959%. The companion file TransitionMatrixCalculations4e.xls uses nine states and different data.

The raw root has tiny negative entries, including −0.003369% from AAA to D. The exhibit floors negatives at zero and normalizes each row, yielding 94.78383% and 4.91967%. This usable approximation no longer squares exactly to P. An ending grade does not certify an unchanged path.

![19.4](figures/19.4.svg)

### 19.5　交易账簿债券的一日历史信用 VaR / One-day trading-book credit VaR

题 / Q p. 426　书末 / Key p. 732

**把每个历史日全体发行人的信用利差变动同步施加于当前组合，重估后取损失分布的 99% 分位数。**

例如收集 500 组同日利差变动。对每组情景，将各发行人相应期限的利差冲击加到今天的曲线上，固定无风险曲线以隔离信用风险，重新贴现债券现金流。情景损失＝当前组合价值−冲击后价值。按书中等权尾部惯例看最差 1% 的边界，约为第 5 大损失。

> 仍存续的发行人在样本中往往未违约，直接重放会漏掉突然违约。部分债券报价不连续，500 日也只有约五个尾部观测。可另建违约跳跃和评级迁移模型。

**English**

Replay 500 historical daily vectors of issuer spread changes jointly on today’s positions. Shift each issuer’s term spread, keep risk-free rates fixed to isolate credit risk and discount the bond cash flows again. Rank current value minus scenario value. The book’s equal-weight 99% tail boundary is around the fifth-worst loss. Surviving issuers’ histories typically omit default jumps, spreads can be stale and only about five scenarios support the tail. Supplement with default and rating-migration scenarios.

### 19.6　独立贷款至少六笔违约 / At least six independent defaults

题 / Q p. 426　书末 / Key p. 732

**概率为 0.00053453，即约 0.05345%。**

100 笔贷款各自独立，一年违约概率均为 0.01。令 N 服从二项分布 Bin(100,0.01)。P(N≥6)＝1−Σₖ₌₀⁵ C(100,k)×0.01ᵏ×0.99^(100−k)。Excel 可用 1−BINOM.DIST(5,100,0.01,TRUE)。

> 均值为一笔。至少六笔应扣除零到五笔的全部概率。书末的 0.0005 是概率小数，不能再直接加百分号。

**English**

N follows Bin(100,0.01) with mean one default. Compute P(N≥6) = 1−Σₖ₌₀⁵ C(100,k)×0.01ᵏ×0.99^(100−k), or 1−BINOM.DIST(5,100,0.01,TRUE) in Excel. This gives 0.00053453 as a probability, about 0.05345%. Subtract through five because six belongs in the requested tail.

### 19.7　共同违约率不确定时的尾部 / Mixing a common default probability

题 / Q p. 427　书末 / Key p. 732

**至少六笔违约的概率升至 0.00205156，即约 0.20516%，为独立基准的 3.84 倍。**

先为全部 100 笔贷款一次抽取共同概率 p，0.5% 与 1.5% 等可能。给定 p 后，各笔独立。按上题二项尾概率公式，两个条件概率为 0.0000124604 和 0.0040906568，各乘一半再相加。

> 虽然 E[p]＝1%，任意两笔违约指标的协方差为 Var(p)＝0.000025＞0。若每笔分别独立抽 p，便失去这种共同冲击，结果会退回上题。

**English**

Draw p once for the entire portfolio, 0.5% or 1.5% with equal weights. Conditional on p, defaults are independent. The Bin(100,p) probabilities of at least six are 0.0000124604 and 0.0040906568. Their average is 0.00205156 or 0.20516%, 3.84 times the independent benchmark. Although E[p] = 1%, two default indicators have covariance Var(p) = 0.000025. Independent draws of p for each borrower would remove the shared shock.

### 19.8　年度违约率的自相关与信用周期 / Default-rate autocorrelation

题 / Q p. 427　书末 / Key p. 732

**按相邻年份配对的 Pearson 相关系数为 0.49206，说明高违约率年份往往具有一定延续性。**

把表 9.6 三栏按年份接起来，得 1981–2020 年 40 个观测。令 x 为 1981–2019，y 为 1982–2020，共 39 对。若全部数据顺序放在 B2 至 B41，计算 CORREL(B2:B40,B3:B41)。用全样本同一均值和完整平方和定义的另一种 ACF 估计约为 0.46834。

> CreditRisk+ 模拟应考虑上年违约率及当前经济条件，据此更新下一年的共同违约率分布，再抽违约笔数。直接逐年独立抽历史值会抹去周期延续性。这里算的是时间序列相关。

**English**

Read the three blocks of Table 9.6 in chronological order. Pair 1981–2019 with 1982–2020 for 39 pairs. CORREL(B2:B40,B3:B41) on the 40 ordered observations gives lag-one Pearson correlation 0.49206. An ACF estimator using one full-sample mean and full sum of squares gives 0.46834 instead. In CreditRisk+, condition next year’s common rate distribution on recent defaults and economic conditions before drawing counts. Independent resampling across years would suppress observed persistence.

### 19.9　评级跌至 BBB 触发的数字支付 / Digital payment triggered by a downgrade

题 / Q p. 427　独立解答 / Further

**一年末观察近似下，收款方价值约 5.41 美元，负有支付义务的银行为 −5.41 美元。若每月检查是否曾触发，同一历史模型下收款方约值 5.50 美元。**

现实概率 P 用于预测实际发生频率。风险中性概率 Q 用于定价，使可交易资产贴现后的价格在相应假设下为鞅。信用损失常集中于坏年景，投资者要求风险补偿，故违约的 Q 概率通常高于 P 概率。

表 19.1 为历史频率。A 行从 BBB 到 D 共 5.23%＋0.27%＋0.12%＋0.02%＋0.05%＝5.69%。假定 Q≈P、年末等级代表是否触发、银行履约、利率连续复利，则收款价值为 100×0.0569×e^(−0.05)＝5.4125。若按年复利则为 5.4190。

若年内一旦触及即锁定支付，年末法漏算随后回升的路径。取月矩阵 P^(1/12)，先将极小负数置零、逐行归一，再截取 AAA、AA、A 的 3×3 子矩阵 M。将 M¹² 的 A 行求和得从未跌破 A 的概率，取补得 5.7821%，现值 5.5001。

> 只看年末会低估同分布下的触发概率。用历史迁移率代替定价概率通常也偏低，但降级事件的风险溢价需另行校准。表 19.1 无法唯一确定连续监测的市场公允价。

**English**

Real-world P estimates actual frequencies. Risk-neutral Q prices claims by discounting expected cash flows under a pricing measure. Default is concentrated in bad states, so compensation for systematic risk typically makes Q default probabilities higher.

The A row of Table 19.1 gives 5.23%＋0.27%＋0.12%＋0.02%＋0.05% = 5.69% ending at BBB or below, including D. Assume Q≈P, year-end monitoring, a solvent payer and continuous compounding. The recipient’s value is 100×0.0569 exp(−0.05) = $5.4125 and the paying bank’s value is −$5.4125. Annual compounding gives $5.4190 to the recipient.

An earlier breach followed by recovery also triggers the stated contract. For a monthly illustration, floor tiny negatives in P^(1/12), normalize rows, then retain the AAA, AA and A block M. One minus the A row sum of M¹² gives a hit probability of 5.7821% and PV $5.5001. Endpoint monitoring understates hits. Using physical migrations also tends to underprice adverse states, but the downgrade premium needs calibration. The historical table alone cannot price continuous monitoring uniquely.

### 19.10　Vasicek 组合一年信用 VaR / One-year Vasicek credit VaR

题 / Q p. 427　独立解答 / Further

**按本章总损失分位数定义，一年 99.5% 信用 VaR 约 567,527 美元。扣除预期损失后的非预期损失为 507,527 美元。**

大量小额同类敞口，PD＝1%，相关参数 ρ＝0.2。代入式（19.1），z＝[Φ⁻¹(0.01)＋√0.2×Φ⁻¹(0.995)]/√0.8＝[−2.32635＋√0.2×2.57583]/√0.8＝−1.31302。

压力违约率 Φ(z)＝9.45879%，LGD＝1−40%＝60%。VaR＝10,000,000×0.60×0.0945879。预期损失＝10,000,000×0.60×0.01＝60,000。

> ρ 是潜在高斯变量的相关性。模型要求组合充分分散，并把给定回收率作为固定近似。若衰退中回收率下降，尾部损失可能更大。

**English**

For many small homogeneous exposures, z = [Φ⁻¹(0.01)＋√0.2×Φ⁻¹(0.995)]/√0.8 = [−2.32635＋√0.2×2.57583]/√0.8 = −1.31302. The 99.5% default-rate quantile is Φ(z) = 9.45879%. LGD is 60%. The chapter’s gross loss VaR is $10m×0.60×0.0945879 = $567,527. Expected loss is $60,000, leaving $507,527 above the mean. The 0.2 correlation belongs to latent Gaussian variables. The approximation assumes diversification and fixed recovery. Downturn recovery deterioration would amplify losses.

### 19.11　十五个月的完整评级迁移矩阵 / Full fifteen-month transition matrix

题 / Q p. 427　独立解答 / Further　· 口径核对 / Check

**附表给出 1.25 年的八状态矩阵。按行归一后，AAA 到 AAA 为 87.50%，AAA 到 AA 为 11.40%，BBB 到违约约 0.22%。**

用六版表 19.1 的年度概率矩阵 P 和附录 J 的特征分解 P＝XΛX⁻¹。把每个特征值取 5/4 次方，求 P^(5/4)＝XΛ^(5/4)X⁻¹。也可先求季度矩阵 B＝P^(1/4)，再用 P×B 核对。

原始第一行前两格为 87.485664%、11.394057%，行和 99.987359%。附表消除印刷舍入造成的行和误差，逐行归一，得到 87.496724%、11.395497%。D 仍为吸收态。

> 作者工作簿预置九状态矩阵，与表 19.1 数据不同。本解以六版八个评级状态独立计算。直接把一年迁移概率乘 1.25 会漏掉期间发生的多次迁移。

**English**

The exhibit reports all eight states. Use the sixth-edition annual probabilities P from Table 19.1 because the workbook’s preset nine-state example differs. Under time homogeneity, Appendix J gives P = XΛX⁻¹ and P^(5/4) = XΛ^(5/4)X⁻¹. Equivalently multiply P by its matrix fourth root to include another quarter.

The raw first two entries are 87.485664% and 11.394057% in a row totaling 99.987359%. Normalizing each row for rounding yields AAA to AAA at 87.496724% and AAA to AA at 11.395497%. BBB to D is about 0.22% and D stays absorbing. Simple scaling by 1.25 would omit intermediate migrations.

![19.11](figures/19.11.svg)

## 20　操作风险 / Operational Risk

### 20.1　操作风险的监管边界 / Boundary of operational risk

题 / Q p. 447　书末 / Key p. 732

**包括人员、流程、系统或外部事件导致的损失，含法律风险，通常排除战略和声誉风险。**

按直接原因分类。转账系统故障、员工欺诈、自然灾害导致停业、合同无效造成损失都在范围内。产品方向选错是战略风险，客户随后失去信任是声誉影响。

> 把同一事件的直接赔付和未来客户流失分开记录，避免重复计算。

**English**

Trace a loss to failed or inadequate processes, people, systems or an external event. Fraud, outages, disaster disruption and legal losses such as an unenforceable contract qualify. Strategic mistakes and reputational effects are excluded. Separate direct compensation from later customer attrition to avoid double counting.

### 20.2　跨银行损失怎样按规模换算 / Scaling an external loss

题 / Q p. 447　书末 / Key p. 732

**同类事件在本行的参考损失约为 1.2875 亿美元。**

按第 437 页的 Shih 经验关系，损失以收入比的 0.23 次幂缩放。用百万美元计，100 × (3000/1000)^0.23 = 128.747。收入扩大三倍对应损失增加约 28.75%。

> 这是条件严重度的参考值。单笔外部记录不足以估计本行事件发生率。

**English**

Shih’s empirical size elasticity is 0.23. With amounts in USD millions, the analogous loss is 100 × (3000/1000)^0.23 = 128.75. Tripling revenue raises this severity estimate by about 28.75%. The observation provides no estimate of the annual event frequency.

### 20.3　用一个尾部概率外推三档损失 / Power-law exceedances

题 / Q p. 447　书末 / Key p. 732

**(a) 5.74%，(b) 3.30%，(c) 1.58%。**

令 S(x)=P(L>x)=Kx^(−0.8)。已知 S(20)=1−0.90=0.10，作比可消去 K，得 S(x)=0.10(x/20)^(−0.8)。三档的倍数依次为 2、4、10。

> 每翻倍一次，超越概率乘 2^(−0.8)≈0.574。题目要右尾，勿再取补数。

**English**

In millions, S(20)=1−0.90=0.10. Dividing the survival function Kx^(−0.8) by its value at 20 gives S(x)=0.10(x/20)^(−0.8). Substituting 2, 4 and 10 as the ratios gives (a) 5.74%, (b) 3.30% and (c) 1.58%. These are already upper-tail probabilities.

### 20.4　车险怎样处理两类信息不对称 / Selection and incentives in motor insurance

题 / Q p. 447　书末 / Key p. 732

**投保前筛查和差异化定价缓解逆向选择，投保后自付和续保激励缓解道德风险。**

高风险司机更愿意买足额保险。保险人可核实驾龄、里程和既往事故并分组定价。投保后若事故成本全部转给保险人，谨慎驾驶的激励可能减弱，免赔额和无赔款优惠让司机保留部分后果。

> 区分投保人的既有类型与投保后行为。历史索赔也能同时用于定价和激励。

**English**

Before sale, higher-risk drivers may disproportionately seek generous cover. Underwrite mileage, driving history and past claims, then price by group. After sale, full cover may weaken care incentives. Deductibles and claim-sensitive renewal prices make the driver bear part of the cost. Claims history serves both screening and incentives.

### 20.5　SOX 如何影响上市公司 CEO / CEO responsibilities under SOX

题 / Q p. 447　书末 / Key p. 732　· 口径核对 / Check

**两项典型影响是高管签署报告认证，以及特定重述情形下返还报酬。**

按 §20.9，CEO 和 CFO 要签署认证，确认据其所知财务报表在重大方面公允反映公司的财务状况和经营成果，并对相关控制程序承担责任。美国 SOX 第 304 条所涉追偿有条件，例如因不当行为造成重大财报不合规并需重述时，CEO、CFO 可能需返还相关奖金等。

> 书末把追偿简写为重述后返还。不能推成任何会计修订都会自动追回全部薪酬。

**English**

The CEO and CFO certify periodic reports, including that, to their knowledge, the financial statements fairly present financial condition and results in all material respects. They also take responsibility for relevant controls. Section 304 can also require the CEO and CFO to reimburse specified incentive pay or trading gains when misconduct causes material reporting noncompliance requiring a restatement. A correction alone does not establish every condition for recovery.

[15 USC §7241](https://www.law.cornell.edu/uscode/text/15/7241)

[15 USC §7243](https://www.law.cornell.edu/uscode/text/15/7243)

### 20.6　交易损失如何归类 / Trading loss classification

题 / Q p. 447　书末 / Key p. 733

**授权内持仓因价格波动亏损，归市场风险。未经授权的交易或控制失灵致损，按本章归操作风险。**

例如按批准额度买入债券后利率上升，原因是正常市场敞口。若交易员隐瞒头寸、绕过限额并引起额外损失，控制失灵是关键原因。

> 价格变化也可能让合规头寸被动超限。需查事件顺序与授权记录，不能只看最终超限。

**English**

A rate rise on an authorized bond position creates a market loss. Incremental losses from concealed positions or unauthorized limit violations point to failed controls and operational risk. Check the timeline. A market move can itself push an initially compliant position above a limit.

### 20.7　寿险中的道德风险和逆向选择 / Life insurance incentives

题 / Q p. 447　书末 / Key p. 733

**(a) 自身健康方面的道德风险通常较弱，但受益人可能存在利益冲突。(b) 逆向选择较明显。**

死亡给付通常归受益人，被保险人主动减少健康投入的激励较小。但受益人可能为了提前获赔而故意危害被保险人，这正是书末给出的极端反例。相反，投保人若私下知道健康状况很差，同价下更愿意大量购买死亡保障。

> 用健康申报、核保与合理保额限制缓解投保人群偏差。这里讨论死亡险，年金的选择方向可能相反。

**English**

For (a), the insured usually has little incentive to neglect health because someone else receives the death benefit, although in an extreme case the beneficiary could deliberately harm the insured to collect. For (b), people who privately expect shorter lives value death cover more at a common price. Underwriting reduces selection. Annuity buyers may exhibit the opposite pattern.

### 20.8　外部损失数据怎样用 / Using external loss data

题 / Q p. 447　书末 / Key p. 733

**同行共享库与商业供应商补充本行罕见事故样本。**

先统一事件分类、币种、通胀和报告门槛，再按业务规模和控制环境调整。公开大案有选择偏差，可比较不同业务线严重度均值或标准差的比值，再以本行样本标定绝对水平。

> 没有覆盖机构数和观察年数，新闻里的案件数无法直接变成年发生率。

**English**

Consortia pool peer reports. Vendors also collect public events, which skew toward large losses. Align classifications, thresholds, currencies and size before comparing severity means or standard deviations across businesses. Anchor relative ratios to internal observations. Without institution-years of coverage, public counts cannot establish frequency.

### 20.9　频数、严重度和总损失 / Frequency versus severity

题 / Q p. 447　书末 / Key p. 733

**常用泊松分布模拟次数，用对数正态分布模拟每笔正损失。**

以一年为单位抽 N，再独立抽 N 个 X 并求 S=ΣX。泊松分布允许零次且均值等于方差，对数正态取正值并允许右偏。若次数方差远大于均值，可考虑负二项分布。

> 对数正态的输入常是 ln X 的均值和标准差，不能直接当成损失金额的矩。

**English**

Draw an annual Poisson count N, then sum N independent positive, right-skewed lognormal severities. The count allows zero events and has equal mean and variance. A negative binomial can accommodate overdispersion. Lognormal parameters describe ln X, so convert them before interpreting dollar moments.

### 20.10　两个可执行的关键风险指标 / Two actionable KRIs

题 / Q p. 447　书末 / Key p. 733

**可监测失败交易率和关键岗位人员流失率。**

失败交易率用失败笔数除以处理总笔数，异常时按系统、产品拆分。流失率用期间离岗人数除以平均在岗人数，若陡升则复核替岗、权限和双人复核覆盖。

> 给指标配上负责人和触发动作。业务量翻倍时，单看失败笔数会误判。

**English**

Track failed trades divided by processed trades and departures divided by average staffing in critical roles. A spike in the first prompts diagnosis by system or product. A spike in the second prompts coverage and access reviews. Assign owners and escalation thresholds so volume growth alone does not trigger false alarms.

### 20.11　增加损失频率怎样改变年损失 / Increasing Poisson frequency

题 / Q p. 448　书末 / Key p. 733　· 口径核对 / Check

**以百万美元计，λ=3 时理论均值 3.250、标准差 2.033。λ=4 时为 4.333、2.347。**

原始 OPRISKSIMULATION.xls 的 Sheet1!D1:D3 为 3、0、0.4，与第 435 页一致。M7:M1006 缓存的 1,000 个年度总损失给出均值 3.30748、样本标准差 2.02055（M1009:M1010）。只改 D1 为 4 后重算，书末举例约为 4.4、2.4。随机重算会变。

独立验算。N 服从泊松分布，单笔 ln X 服从均值 0、标准差 0.4 的正态。E[X]=exp(0.08)，E[X²]=exp(0.32)。由全期望和全方差，E[S]=λE[X]，Var(S)=λVar(X)+λE[X]²=λE[X²]。

另用固定种子模拟十万年，两档的均值和标准差依次为 (3.235,2.026)、(4.339,2.350)。

> 原表 B:K 每年最多计 10 笔。令 N′=min(N,10)，把 N≥10 的概率合并到 10。用 E[N′]E[X] 及 E[N′]Var(X)+Var(N′)E[X]² 重算，均值与标准差为 (3.24945,2.03083)、(4.32867,2.33246)。上方正文模型不封顶。

**English**

In OPRISKSIMULATION.xls, Sheet1!D1:D3 contains 3, 0 and 0.4 as on p.435. M7:M1006 holds 1,000 cached annual losses with mean 3.30748 and sample SD 2.02055 in USD millions (M1009:M1010). Change D1 alone to 4 and recalculate. The key reports about 4.4 and 2.4. Random runs vary.

Independently, with Poisson count and log severity normal with mean 0 and SD 0.4, E[X]=exp(0.08) and E[X²]=exp(0.32). Conditioning on the count gives E[S]=λE[X] and Var(S)=λVar(X)+λE[X]²=λE[X²]. Mean and SD are (3.250, 2.033) at λ=3 and (4.333, 2.347) at λ=4.

Our 100,000-year simulation gives (3.235, 2.026) and (4.339, 2.350). These calculations leave counts uncapped. Columns B:K cap counts at ten. For N′=min(N,10) pool the upper mass at ten. Mean E[N′]E[X] and variance E[N′]Var(X)+Var(N′)E[X]² imply mean and SD pairs (3.24945,2.03083) and (4.32867,2.33246).

### 20.12　标准化计量法需要哪些输入 / SMA inputs

题 / Q p. 448　书末 / Key p. 733　· 口径核对 / Check

**先用业务指标 BI 得到业务指标部分 BIC，再视适用规则引入历史损失得到内部损失乘数 ILM。**

按 §20.4，BI 汇总利息租赁股息、服务、金融三部分的三年数据。分段边际系数为 12%、15%、18%，分界为 10 亿和 300 亿欧元。损失部分 LC=15×十年平均年度操作损失，ILM=ln[e−1+(LC/BIC)^0.8]。

> 教材一般情形 K=BIC×ILM。按正文第 439–440 页，BI 低于 10 亿欧元时通常直接取 K=BIC，其余银行通常使用 ILM。书末把门槛写成美元，正文和表 20.1 用欧元。监管者有裁量权。

**English**

Build BI from three years of interest, leasing and dividend, services and financial components. Apply marginal rates of 12%, 15% and 18% across the €1bn and €30bn thresholds. Where applicable, LC equals 15 times average annual losses over ten years. Multiply BIC by ln[e−1+(LC/BIC)^0.8]. Pages 439–440 use euros, though the key labels the threshold in dollars. Below €1bn of BI the default treatment is K=BIC. Otherwise use the loss multiplier, subject to supervisory discretion.

### 20.13　频繁小损和单次巨损的资本 / Different event patterns, same SMA capital

题 / Q p. 448　书末 / Key p. 733

**两家均约 226.37 百万欧元。**

A 十年合计 10×20=200，B 为 1×200=200。年均都是 20，所以 LC=300。BIC 均为 200，故 ILM=ln[e−1+1.5^0.8]=1.13187，乘以 200 得资本。

> 这一规则压缩了频数与严重度信息。相同资本并不保证未来尾部形态相同。

**English**

In EUR millions each bank lost 200 over ten years, hence the annual mean is 20 and LC=300. Both have BIC=200, so ILM=ln[e−1+1.5^0.8]=1.13187. Each requires about €226.37m. Equal aggregate histories can conceal very different frequency and tail profiles.

### 20.14　幂律下的 99.97% 分位数 / Extrapolating a 99.97% power-law quantile

题 / Q p. 448　独立解答 / Further

**以百万美元计，(a) 12,345,679，(b) 11,111.11，(c) 492.14，(d) 333.33。**

令 0.0003=P(L>x)=0.01(x/10)^(−α)，反解 x=10(0.01/0.0003)^(1/α)。把 α 分别置为 0.25、0.5、0.9、1，四个指数为 4、2、1.111…、1。

> 极大的首项正说明外推风险。无上界纯幂律的 α≤1 时均值发散，但任何低于 100% 的分位数仍可有限。

**English**

The target tail is 0.0003. Solve 0.0003=0.01(x/10)^(−α) for x=10(0.01/0.0003)^(1/α). For α=0.25, 0.5, 0.9 and 1 this gives (a) 12,345,679, (b) 11,111.11, (c) 492.14 and (d) 333.33 in USD millions. The extraordinary first result illustrates parameter sensitivity. At α≤1 an unbounded power tail has infinite mean despite finite quantiles below 100%.

### 20.15　同额诉讼与飓风损失如何比较 / Comparing a lawsuit with a hurricane

题 / Q p. 448　独立解答 / Further

**若资本、净损失和事前预期相近，我会优先追查银行诉讼。仅凭相同持股金额不能断定谁更危险。**

诉讼可能暴露重复销售或控制缺陷，引出其他索赔、客户流失和整改成本。飓风赔付属于财险核心承保风险，可能已有保费准备及再保险安排。

> 比较税后自留损失占权益比例、资本余量、是否可重复和市场已预期的程度。若保险人高度集中且再保不足，排序可以反转。

**English**

With similar capital and net losses, I would investigate the lawsuit first. It may signal recurring misconduct, more claims and lost clients. Catastrophe claims are part of underwriting and may be partially reinsured. Compare retained loss relative to equity, solvency headroom and new information. Equal investments alone cannot rank exposure. A concentrated insurer could be worse off.

### 20.16　单笔损失改成缩放 Beta 分布 / Replacing severity with scaled Beta(1,1)

题 / Q p. 448　独立解答 / Further　· 口径核对 / Check

**年损失均值由 3.250 升到 7.5，标准差由 2.033 升到 5，单位为百万美元。零损失概率仍为 4.98%。**

Beta(1,1) 缩放至 [0,5] 即均匀分布。E[X]=2.5，E[X²]=25/3。重设第 20.11 题的 λ=3，保持 N∼Poisson(3)，则 E[S]=3×2.5，Var(S)=3×25/3=25，P(S=0)=exp(−3)。

十万次模拟的 95% 和 99% 分位约为 16.77、21.72，原来约为 6.96、9.02。

若改作者表，可在已触发的每一笔用 5×RAND() 作为损失。沿用原表每年最多十笔的限制，按 20.11 的截断次数法得均值 7.49904、标准差 4.99617，上限为 50 百万美元。

> 正文模型里 5 只限制单次赔付。次数无硬上限，年总损失仍可能远大于 5。

**English**

The severity is uniform on [0,5], giving E[X]=2.5 and E[X²]=25/3. Resetting Poisson frequency to 3 after Problem 20.11, aggregate mean rises from 3.250 to 7.5 and SD from 2.033 to 5 in USD millions. The zero mass stays exp(−3)=4.98%. Simulated 95th and 99th percentiles rise from 6.96 and 9.02 to 16.77 and 21.72. A per-event cap leaves the annual count unbounded.

In the author’s sheet, use 5×RAND() for each triggered event. Retaining its ten slots per year and applying the capped-count calculation in 20.11 gives a mean of 7.49904 and SD of 4.99617, with annual loss bounded above by $50m.

### 20.17　分档计算 SMA 操作风险资本 / SMA capital with eight loss events

题 / Q p. 448　独立解答 / Further

**按书中使用内部损失乘数的情形，资本约 927.61 百万欧元。**

全用百万欧元。BIC=1000×0.12+4500×0.15=795。八笔合计 875，十年年均 87.5，所以 LC=1312.5。ILM=ln[e−1+(1312.5/795)^0.8]=1.166805。K=795×1.166805。

> 分母应为 10 年而非 8 笔。若另假定主管部门将 ILM 固定为 1，资本才是 795。

**English**

Use EUR millions. BIC=1000×0.12+4500×0.15=795. The eight losses total 875 over ten years, giving 87.5 per year and LC=1312.5. Then ILM=ln[e−1+(1312.5/795)^0.8]=1.166805. Capital is €927.61m. Divide by years, not event count. Fixing ILM at one under a separate discretion would give €795m.

## 21　流动性风险 / Liquidity Risk

### 21.1　次贷证券化的不透明性 / Opacity in subprime securities

题 / Q p. 474　书末 / Key p. 733

**投资者难以判断池内房贷质量，也难把房贷损失准确映射到自己持有的那一层。**

第一层信息缺口是借款人的收入、首付和地域集中度。第二层是本金与利息的分配顺序、保护层厚度和再证券化结构。即使知道平均违约率，相关性变化也会改变分层损失。

> 买方因无法辨认优劣而普遍压价甚至退出，信用不确定性就会转成流动性问题。

**English**

Investors lacked detail on borrowers, down payments and geographic concentrations. Complex payment waterfalls and resecuritization then obscured how loan defaults reached each tranche. The same average default rate can imply very different joint losses. If buyers cannot distinguish quality, bids can vanish even for sound securities.

### 21.2　读懂双向报价 / Reading a two-way quote

题 / Q p. 474　书末 / Key p. 733

**做市商以 50 买、55 卖，中间价为 52.5，相对价差 9.52%。**

投资者卖出只能拿到买价 50，买入要付卖价 55。完整价差 55−50=5。按中间价归一化，5/[(55+50)/2]=0.095238。

> 从中间价估算单向平仓成本只算半个价差，约为市值的 4.76%。

**English**

The dealer buys at 50 and sells at 55. The midpoint is (50+55)/2=52.5, giving a proportional spread of 5/52.5=9.52%. A customer selling hits the bid. One-way execution from a midpoint mark costs half the spread, about 4.76%.

### 21.3　多空组合同时平仓 / Unwinding a long and a short

题 / Q p. 474　书末 / Key p. 733

**相对于中间价，一次性平仓成本共 55 美元。**

空头 A 要买回，付出高于中间价的部分为 5000×0.01/2=25。多头 B 卖出，低于中间价的部分为 3000×0.02/2=30。合计 25+30。

> 多空方向在价格风险上可能相抵，但两笔成交都要跨过半个价差，成本相加。

**English**

Buy A back at the ask, costing 5000×0.01/2=$25 above its mid mark. Sell B at the bid, losing 3000×0.02/2=$30 relative to mid. The total is $55. Both executions cost money, so use absolute position values even when the market exposures offset.

### 21.4　95% 压力平仓成本 / Stressed liquidation at 95%

题 / Q p. 474　书末 / Key p. 734　· 口径核对 / Check

**沿用式 (21.2) 的完全正相关价差假设，95% 成本分位为 170.14 美元。**

用单侧 z=1.64485。对 A、B 的金额价差分别加压后除二，C=[5000(0.01+z×0.01)+3000(0.02+z×0.03)]/2=55+70z。

> 若价差独立且联合正态，标准差变为 √(50²+90²)/2，结果约 139.67。题面单给边际分布不足以唯一确定组合分位数。

**English**

Equation (21.2) assumes perfectly comoving spreads. With one-sided z=1.64485 the cost is [5000(0.01+0.01z)+3000(0.02+0.03z)]/2=55+70z=$170.14. Under independent normal spreads the SD would be √(50²+90²)/2 and the quantile $139.67. Marginal distributions alone do not determine a portfolio quantile.

### 21.5　十天内最优卖出 6000 万单位 / Ten-day liquidation schedule

题 / Q p. 474　书末 / Key p. 734　· 口径核对 / Check

**每日卖出量按百万单位约为 15.92、12.93、10.05、7.41、5.17、3.42、2.17、1.36、0.89、0.68。95% 总成本约 23.31 百万美元。**

设 qᵢ≥0、Σqᵢ=60，每日开盘成交后剩余 xᵢ=60−Σⱼ≤ᵢqⱼ。价差成本 C=Σqᵢ[0.2+0.1exp(0.08qᵢ)]/2。日价格变化独立，存货损益方差为 V=0.1²Σxᵢ²。

从每天 6 开始，约束最小化 C+1.64485√V。最优 C=13.3603，V=36.5657，价格风险项 9.9464。该目标由凸交易成本与线性函数的范数组成，内点最优时各日边际目标相等。

> 开盘卖掉的部分不承受当天风险。书末金额沿用“百万”单位，不能理解成总共 23.3 美元。

**English**

In millions sell approximately 15.92, 12.93, 10.05, 7.41, 5.17, 3.42, 2.17, 1.36, 0.89 and 0.68. Let xᵢ be inventory after that morning’s sale. Minimize Σqᵢ[0.2+0.1exp(0.08qᵢ)]/2 + 1.64485×0.1√(Σxᵢ²), with nonnegative sales totaling 60. Start at 6 per day and equalize marginal costs under the constraint. Spread cost is 13.3603 and price variance 36.5657. Total cost is 13.3603+9.9464=$23.31 million.

### 21.6　流动性覆盖率和净稳定资金比例 / LCR versus NSFR

题 / Q p. 474　书末 / Key p. 734

**LCR 检查未来 30 天压力下的现金缓冲，NSFR 检查一年视角的结构性资金稳定度。**

LCR=合格优质流动性资产/压力期现金净流出。NSFR=可用稳定资金/所需稳定资金，分子按资金稳定性加权，分母按资产所需融资加权。

> 一笔能撑过 30 天的短借款，仍可能无法稳定融资一笔长期贷款，两个比率不能互相替代。

**English**

LCR divides high-quality liquid assets by net cash outflows during 30 days of stress. NSFR compares weighted available stable funding with required stable funding over a one-year horizon. Borrowing that lasts past day 30 may support near-term survival while leaving structural dependence on refinancing.

### 21.7　为什么批发存款可能迅速流失 / Wholesale funding risk

题 / Q p. 474　书末 / Key p. 734

**大额、集中且期限短的批发融资可能在银行最需要现金时拒绝续作。**

机构客户常紧盯利差、评级和交易对手额度。风险信号出现，多家客户可能同时提款或切断额度，替代融资还会更贵、要求更多抵押。

> 除平均到期日外，检查前十大资金来源、保险覆盖和同日到期峰值。

**English**

Large institutional balances can be concentrated, short term and sensitive to credit limits, ratings or yield. Several providers may withdraw or refuse renewal simultaneously as substitute borrowing becomes expensive or collateral-intensive. Monitor concentrations and clustered maturities alongside average tenor.

### 21.8　两次对冲引发的现金危机 / When hedges consume cash

题 / Q p. 474　书末 / Key p. 734

**Ashanti 和 Metallgesellschaft 都遇到对冲腿先支付现金、经营腿的利得晚兑现。**

Ashanti 卖出黄金远期，金价急涨时需补保证金，未开采黄金的升值难以立即变现。MG 持有短期原油相关多头对冲长期固定价供货，油价下跌使期货先亏，而较低采购成本的好处随未来供货兑现。

> 评估对冲时需同时画经济价值和保证金现金流两条时间线，还要考虑展期和基差。

**English**

Ashanti’s short gold forwards needed margin after gold rose, while more valuable future mine output could not fund the call. MG hedged long-dated fixed-price fuel commitments with shorter long positions. Falling prices generated immediate losses against later procurement savings. Match margin timing to available funding and assess roll and basis risk.

### 21.9　正反馈与负反馈交易 / Feedback trading

题 / Q p. 474　书末 / Key p. 734

**上涨追买、下跌追卖是正反馈，更易造成流动性枯竭。下跌时买入、上涨时卖出是负反馈。**

下跌后，止损和追加保证金可能迫使更多人一起卖，价格再跌并触发下一轮卖单。逆向资金愿意在跌价时承接，吸收一部分供给。

> “正”描述对原趋势的强化，和赚钱、亏钱无关。

**English**

Positive feedback buys into rises and sells into falls. A decline can activate stops and margin sales, pushing prices down again and draining bids. Negative feedback trades against the move and may absorb supply. The sign indicates reinforcement or damping of the trend, irrespective of profitability.

### 21.10　流动性调整 VaR / Liquidity-adjusted VaR

题 / Q p. 474　书末 / Key p. 734

**在按中间价估算的市场 VaR 上加平仓摩擦成本。**

若 sᵢ 为相对价差、Aᵢ 为绝对市值，常态附加为 ΣAᵢsᵢ/2。压力版将 sᵢ 换成 μᵢ+zσᵢ。第 21.3 题的组合在正常市况下应增加 55 美元。

> 两个分位数直接相加属于情景近似。若原损益已按可执行报价估值，要防止重复扣费。

**English**

Add estimated exit costs to midpoint market VaR. Normal cost is ΣAᵢsᵢ/2 for absolute market values and relative spreads. A stressed version replaces sᵢ with μᵢ+zσᵢ. Problem 21.3 adds $55 under normal conditions. This is a scenario approximation. Check that executable-price marks have not already included the charge.

### 21.11　流动性黑洞怎样形成 / Liquidity black holes

题 / Q p. 474　书末 / Key p. 734

**当许多人被迫同时卖出而对手盘撤走，价格下跌与融资紧张会相互放大。**

初始冲击推高波动和抵押折扣，触发相似的杠杆、保证金或 VaR 约束。同步减仓使市场深度下降，报价恶化，再触发更多限制。

> 一致规则有审慎目的，但在同一时点触发可能产生集体抛售。压力测试要把他人也在卖纳入假设。

**English**

A shock raises volatility and haircuts. Similar leverage, margin or VaR constraints then trigger simultaneous sales, causing dealers to cut depth and prices to fall further. Common supervisory constraints can synchronize otherwise prudent responses. Stress tests should allow for competing liquidations and vanishing bids.

### 21.12　交易策略多样化的流动性价值 / Diversity and market depth

题 / Q p. 474　书末 / Key p. 734

**不同期限和不同估值方法更容易让交易在同一价格附近找到对手方。**

短线趋势资金需卖出时，低杠杆长期价值资金可能认为价格偏低而买入。若所有人同时盯同一个信号，买卖需求会同向集中。

> 多样性还需独立的融资能力。不同策略若受制于同一资金提供者，压力下仍可能同步撤退。

**English**

A trend follower may sell precisely when an unlevered value buyer finds the asset attractive. Different signals and horizons create two-sided demand. Diversity works best with independent financing because a common funding shock can force even dissimilar strategies to sell together.

### 21.13　对冲基金改善还是损害流动性 / Hedge funds and liquidity

题 / Q p. 475　独立解答 / Further

**两种效果都可能出现，取决于资金稳定性、杠杆和头寸拥挤程度。**

正常时相对价值基金买入低估资产、卖出高估资产，为失衡市场提供对手盘。压力时若共同持仓、赎回和保证金要求同时触发，强制平仓会抽走流动性。

> 判断时看冲击后基金能否承接别人卖出的头寸。平时成交量大不保证压力下有买盘。

**English**

Relative-value trades can absorb imbalances and narrow spreads. Leverage, crowded positions, redemptions and margin calls can instead force many funds to liquidate together. The decisive question is whether a fund retains financing to buy into distress. High turnover in calm periods is insufficient evidence.

### 21.14　两只低流动性股票的退出代价 / Exit costs for two illiquid stocks

题 / Q p. 475　独立解答 / Further　· 口径核对 / Check

**相对价差 A 为 18.18%、B 为 33.33%。立即平仓损失 1500 美元，占中间价市值 13.04%。99% 压力成本约 22.15%。**

中间价 55 和 30，总市值 100×55+200×30=11500。各自价差为 10，故比例为 10/55、10/30。按买价卖出收回 10000。

沿用式 (21.2)，两价差共同受压，99% 价差=10+2.32635×3=16.979。成本=300×16.979/2≈2546.86，再除以 11500。

题目只给边际分布。若两价差独立，成本标准差为 3√(100²+200²)/2≈335.41 美元，99% 分位占比变为 (1500+2.32635×335.41)/11500≈19.83%。

> 以上从中间价出发。若从当初买入的卖价算来回交易，在报价不变时完整价差成本为 3000 美元。

**English**

Mids of $55 and $30 imply relative spreads 10/55=18.18% and 10/30=33.33%. Mid value is $11,500 and bids realize $10,000. Exiting therefore costs $1,500 or 13.04%. With perfectly correlated spreads as in (21.2), the stressed spread is 10+2.32635×3. Half of that times 300 shares gives $2,546.86 or 22.15%. A round trip from ask to bid would lose the full spread.

Marginal normals alone leave dependence open. Under independence the cost SD is 3√(100²+200²)/2=$335.41. The 99th percentile becomes (1500+2.32635×335.41)/11500=19.83%.

### 21.15　八天卖出 20 万单位和平均等待时间 / Eight-day unwind and time to sale

题 / Q p. 475　独立解答 / Further　· 口径核对 / Check

**99% 下每日卖出约 33.369、31.128、28.723、26.169、23.525、20.942、18.736、17.408 千单位。开盘起平均等 3.001 天。**

设 xᵢ=200−累计卖出千单位，qᵢ≥0，Σqᵢ=200。最小化 Σqᵢ[0.2+0.15exp(0.1qᵢ)]/2 + 2.32635×1.5√(Σxᵢ²)。从每日 25 千起做约束优化，价差成本 255.75 千美元，合计 1171.67 千美元。

第一笔立即成交，平均等待=Σ(i−1)qᵢ/200。50%、90%、95%、99%、99.9% 下依次约 3.500、3.202、3.128、3.001、2.874 天。

取整核对。连续解按单位分别四舍五入共 199,999 个，故把第 6 天从 20,941 调至 20,942 个。上列执行表恰好卖完 200,000 个，成本和等待时间在所示精度下不变。

> 若用第 1 天至第 8 天作日序号，平均成交日在第 4.001 天。置信度越高，库存风险权重越大，越早卖出。

**English**

In thousands, sell approximately 33.369, 31.128, 28.723, 26.169, 23.525, 20.942, 18.736 and 17.408. Let xᵢ be unsold inventory after each morning. Minimize Σqᵢ[0.2+0.15exp(0.1qᵢ)]/2 + 2.32635×1.5√(Σxᵢ²) for nonnegative sales totaling 200. Spread and total costs are $255.75k and $1,171.67k.

Mean delay Σ(i−1)qᵢ/200 is 3.001 days, equivalent to sale day 4.001. For 50%, 90%, 95%, 99% and 99.9% confidence, delays are 3.500, 3.202, 3.128, 3.001 and 2.874 days. Greater inventory-risk weight accelerates sales.

Rounding each continuous sale separately gives 199,999 units. The schedule above increases day 6 from 20,941 to 20,942 so all 200,000 units are sold. This leaves cost and delay unchanged at the precision shown.

![21.15](figures/21.15.svg)

## 22　模型风险管理 / Model Risk Management

### 22.1　按市价和按模型估值 / Marking to market and to model

题 / Q p. 495　书末 / Key p. 734

**前者依靠可观察的成交或报价，后者的关键数值依赖模型及假设。**

活跃股票可用可执行报价或统一的收盘价规则。缺少可比交易的定制衍生品，要设定现金流、波动和相关性，再折现估值。模型也可以拿市场报价校准。

> 判断的关键是没有相应模型还能否从市场直接得出接近的价格。

**English**

A market mark uses observed transactions or quotes for identical or comparable instruments. A bespoke payoff may require projected cash flows, dependence assumptions and discounting. That is a model-sensitive mark even if inputs are calibrated to markets. Ask how much of the value is directly observable.

### 22.2　SR 11-7 提出的两类模型风险 / Two sources of risk under SR 11-7

题 / Q p. 495　书末 / Key p. 734　· 口径核对 / Check

**按题指定的历史文件，一是模型本身有缺陷，二是使用方法不当。**

前者包括数据偏差、假设不符、实现错误，例如程序把年化波动率当日波动率。后者包括超出适用范围，例如用小幅变化的线性模型评估期权跳空风险。

> 缺陷要修模型并验证，误用要明确用途、限制和审批。这里回答旧版指引的问题。

**English**

The historical guidance separates fundamental errors from inappropriate use. Wrong units in code, poor data or flawed assumptions call for correction and validation. Applying a locally accurate linear model to a large option jump is misuse. Define permitted uses and escalation rules even for a sound model.

[2026 年更新 · Federal Reserve SR 26-2](https://www.federalreserve.gov/supervisionreg/srletters/SR2602.htm)

### 22.3　模型文档怎样降低风险 / Model documentation

题 / Q p. 495　书末 / Key p. 734

**让未参与开发的人可以复现、审查、接手和质疑模型。**

记录目标、适用组合、数据版本、预处理、关键公式、估计参数、测试样例和失效条件。若开发者离开，继任者可用固定输入重跑并定位差异，独立验证团队和监管者也能追溯每项选择并评估改动影响。

> 检验文档是否充分的办法是让独立人员从原始数据重建一个已知结果。

**English**

Document intended scope, data versions, transformations, equations, calibration, test cases and failure modes. Another analyst should reproduce a known result from raw inputs after the developer leaves. This also lets validators and supervisors challenge assumptions, trace changes and identify uses beyond the approved scope.

### 22.4　BSM 在交易台是不是插值工具 / BSM as an interpolation tool

题 / Q p. 495　书末 / Key p. 735

**对普通期权的报价，这种说法有道理。用于复制、敏感度和对冲时，它还有额外作用。**

先用市场价反解隐含波动率，把不同执行价与期限的报价转为一张曲面。缺少直接报价的点可插值后代回 BSM。对冲则需要估计标的变化时价格怎样动，还取决于曲面动态。

> 两个模型能拟合同一组今日市场价，却可能给出不同 Delta 和次日损益。

**English**

For vanilla quotes, invert liquid prices into implied volatilities, interpolate the surface, then reprice the missing strike or tenor. That supports the interpolation view. Replication and hedging also require a response to changing spot and volatility. Models fitting today’s quotes can give different deltas and hedge outcomes.

### 22.5　执行价 1.04、八个月的波动率 / Eight months at strike 1.04

题 / Q p. 495　书末 / Key p. 735

**双线性插值得年化 13.4467%，约 13.45%。**

表 22.1 中执行价权重为 (1.04−1.00)/0.05=0.8。半年行取 0.2×12.5+0.8×13.4=13.22，十二个月行取 0.2×13.5+0.8×14.0=13.90。

在两行间向后走 (8−6)/6=1/3，得到 13.22+(13.90−13.22)/3。

> 数值在周围报价范围内。按题设直接插值波动率，未改用总方差插值。

**English**

The strike weight on 1.05 is 0.8. Table 22.1 gives 0.2×12.5+0.8×13.4=13.22% at six months and 0.2×13.5+0.8×14=13.90% at twelve. The maturity weight is (8−6)/6=1/3, giving 13.4467% or 13.45% annualized. Interpolate volatility itself under the book’s convention.

### 22.6　物理模型与金融模型的关键差别 / Physics versus finance

题 / Q p. 495　书末 / Key p. 735

**金融系统的参与者会根据预测、规则和彼此行为改变决策，历史关系可能随之改变。**

例如多家机构使用同类 VaR 限额，波动率升高会促使它们同时卖出，交易行为又进一步改变波动率。许多物理规律不会因从业者相信某个公式而改变。

> 需要监测结构变化和拥挤交易，样本内拟合优异不足以保证跨环境稳定。

**English**

Financial agents adapt to forecasts and rules. A common VaR limit can force sales after volatility rises, changing volatility itself. A physical law is generally less dependent on belief in the model. Test for regime shifts, crowded strategies and unstable parameters before extrapolating a historical fit.

### 22.7　怎样发现自己的报价模型与同行不同 / Detecting a divergent pricing model

题 / Q p. 495　书末 / Key p. 735

**观察成交方向、平仓报价和独立估值偏差。**

若本行卖价过低，客户会集中来买，造成异常高且单边的成交率。向同行询价平仓时可能发现成本显著偏高，也可与独立报价共识比较。

> 先统一抵押条款、资金成本、买卖方向和时间戳。不同报价可能来自交易条款，未必足以证明模型错误。

**English**

A bank quoting too cheaply may win excessive one-sided business. Independent dealer marks or unexpectedly expensive unwind quotes can reveal the gap. Compare like-for-like collateral, funding, bid or ask and observation times before attributing the difference to model design.

### 22.8　模型内对冲和模型外对冲 / Within-model and outside-model hedging

题 / Q p. 495　书末 / Key p. 735

**模型内对冲针对显式随机状态变量，模型外对冲针对模型设为常数但现实会变化的参数。**

在常波动率 BSM 中，利用标的对冲 Delta 属于模型内。用另一份期权降低 Vega，防范隐含波动率变化，属于模型外。

> 分类相对于所选模型。若波动率本身是随机状态变量，同一风险可移到模型内。

**English**

In constant-volatility BSM the underlying is stochastic, so hedging delta with stock is within the model. Hedging vega with a second option protects against changes in a parameter treated as fixed. The distinction depends on model choice. Stochastic volatility can bring that risk inside the model.

### 22.9　损益分解怎样发现异常 / P&L decomposition

题 / Q p. 495　书末 / Key p. 735

**按 §22.4.3，日损益分成未对冲风险、对冲模型不完善和当日新增交易三项。**

先固定昨日收盘的持仓及对冲，按今日行情重估。① 用实际保留的风险敞口解释损益，例如未对冲的 Vega。② 对本来计划对冲掉的部分，比较实际结果与模型预测，查找模型假设偏差。③ 单列今天新成交的交易从成交价到收盘价的损益。

> 例如总盈利 10 万元，新增交易贡献 3 万，未对冲风险贡献 8 万，剩余为 −1 万。先排除数据、入账时差、交易成本与调仓间隔等原因，才可把差异归因于模型。

**English**

Section 22.4.3 attributes daily P&L to (1) unhedged risks, (2) imperfect hedge models and (3) new trades. Revalue the opening portfolio and its hedges at closing prices. Separate retained exposures such as unhedged vega from unexpected outcomes on risks intended to be hedged. Mark new trades from execution to close.

If total P&L is +100k, new business +30k and unhedged risk +80k, the residual is −10k. Rule out timing, data quality, execution costs and discrete rebalancing before attributing it to model imperfections.

### 22.10　公允价值三级输入 / Fair-value hierarchy

题 / Q p. 495　书末 / Key p. 735

**一级为活跃市场相同标的未经调整报价，二级用其他可观察输入，如活跃市场相似标的报价或非活跃市场相同标的报价，三级包含重大不可观察输入。**

交易活跃的上市股票通常为一级。以公开利率曲线折现的普通互换可以是二级。若定制结构的价值对缺少市场证据的长期相关性高度敏感，则可能属三级。

> 看对整体估值有重大影响的最低层级输入，使用模型本身不自动意味着三级。

**English**

Level 1 uses unadjusted active-market quotes for an identical item. Level 2 uses other observable inputs, including active quotes for similar items, inactive quotes for the same item or a quoted swap yield curve. Level 3 involves significant unobservable assumptions such as long-run dependence in an illiquid structure. The lowest significant input level matters. Model use alone does not imply Level 3.

### 22.11　过拟合与参数过多 / Overfitting versus overparameterization

题 / Q p. 495　书末 / Key p. 735

**过拟合是把样本噪声当规律，参数过多是结构复杂到数据不足以稳定识别。**

让曲线逐点穿过所有含噪报价，样本误差会很低，但新报价误差可能上升。多个参数若能相互补偿，即使价格拟合稳定，参数和 Greeks 也会剧烈漂移。

> 分别做样本外测试和参数扰动。删减冗余参数、正则化和滚动验证可缓解风险。

**English**

Overfitting captures noise and hurts unseen predictions. Excess parameters can be weakly identified, with many parameter sets matching prices but producing unstable sensitivities. Test predictions out of sample and perturb inputs to assess stability. Parsimony, regularization and rolling validation address different aspects of the problem.

### 22.12　交换二维插值顺序 / Reversing interpolation order

题 / Q p. 495　书末 / Key p. 735

**先沿时间再沿执行价，仍得 14.59%。**

1.5 年在 1 年和 2 年正中。K=0.90 时 (14.7+15.0)/2=14.85，K=0.95 时 (14.0+14.4)/2=14.20。对 K=0.92，右端权重 0.02/0.05=0.4，因此 0.6×14.85+0.4×14.20=14.59。

> 两次线性加权最终是四个角点的乘积权重，交换求和顺序不变。

**English**

At 1.5 years, average the one- and two-year quotes. For strikes 0.90 and 0.95 this gives 14.85% and 14.20%. Strike 0.92 is 40% across, so 0.6×14.85+0.4×14.20=14.59%. Bilinear weights are products of separate strike and time weights, so the order commutes.

### 22.13　结构化产品为何更依赖模型 / Why structured products are model-sensitive

题 / Q p. 496　书末 / Key p. 735

**定制产品很少有可直接匹配的活跃报价，估值更依赖未被普通市场报价约束的假设。**

例如路径依赖期权取决于整个路径是否碰到障碍。即使两个模型精确拟合普通期权的终值分布，触碰概率仍可能不同，进而给出不同的价格。

> 可观察的曲线和期权面仍应按市价更新。模型敏感的部分需独立估值、情景比较和储备评估。

**English**

Bespoke payoffs seldom have direct liquid quotes. Two models can match vanilla terminal distributions yet assign different barrier-hit probabilities and hence different values. Update observable inputs from markets, then challenge assumptions for the unobservable portion using alternative models, independent marks and valuation adjustments.

### 22.14　全市场更换期权模型的后果 / A market-wide model switch

题 / Q p. 496　独立解答 / Further

**(a) 活跃普通期权价格短期内可能变化很小。(b) 对冲头寸、调仓路径和损益可能明显不同。**

同一成交价格可在新模型下重新校准为另一组参数，流动点被报价锚定。对冲却取决于价格对风险因子的导数、波动动态和跳跃假设，新旧模型未必一致。

> 缺乏报价的期限或执行价更易出现插值差异。若大家同时改仓，对冲需求也可能反馈到市场价。

**English**

For (a), liquid vanilla prices are anchored by trades. Calibrating a new model may chiefly change implied parameters, with larger effects between quotes. For (b), derivatives of price and assumptions about jumps or volatility dynamics can change, altering hedge ratios, turnover and P&L. Simultaneous rehedging could feed back into prices.

### 22.15　执行价 0.98、十一个月的波动率 / Eleven months at strike 0.98

题 / Q p. 496　独立解答 / Further

**插值得 13.5533%，约 13.55%。**

在 0.95 与 1.00 间权重分别为 0.4、0.6。六个月为 0.4×13.3+0.6×12.5=12.82，十二个月为 0.4×14.0+0.6×13.5=13.70。时间权重是 5/6，所以结果为 (12.82+5×13.70)/6。

> 十一个月离一年仅一个月，结果应靠近 13.70%。时间权重要用相邻两档的间距。

**English**

Weights on 0.95 and 1.00 are 0.4 and 0.6. The six-month quote is 0.4×13.3+0.6×12.5=12.82%, and the twelve-month quote is 0.4×14+0.6×13.5=13.70%. Use a time weight of 5/6, giving (12.82+5×13.70)/6=13.5533%. The result is appropriately closer to the one-year quote.

### 22.16　结构化产品模型误差怎样暴露 / Detecting errors in a bespoke product

题 / Q p. 496　独立解答 / Further

**可能从成交偏斜、平仓成本、独立估值或连续的对冲残差发现，也可能多年没有明显信号。**

价格偏低会使客户集中买入。把原头寸交给第三方平仓可能暴露价差。每天比较实际对冲损益和模型预测，按波动率、路径、相关性分组，若残差集中在障碍附近，就应检验路径假设。

> 产品稀少、期限长或同行共用同一假设时，价格一致也可能一起错。应做替代模型与极端情景检验。

**English**

Underpricing can attract one-sided flow. Independent unwinds can expose a price gap. Compare actual hedged P&L with predicted changes across paths, volatility and dependence regimes. Residuals near a barrier may indicate wrong crossing dynamics. Thin markets, long maturities or common assumptions can hide errors for years, so use challenger models and stress tests.

## 23　气候风险、ESG 与可持续性 / Climate Risk, ESG, and Sustainability

### 23.1　化石燃料如何导致升温 / Fossil combustion and warming

题 / Q p. 511　书末 / Key p. 736

**燃烧使原本封存在地下的碳以 CO₂ 进入大气，增强温室效应。**

地表吸收太阳能后以长波红外形式向外辐射。新增温室气体吸收并再辐射部分长波能量，在原温度下向太空净放热减少。能量积累，地表与低层大气随之变暖。

> 区分年度排放流量和大气中累积浓度。排放增速放缓也可能伴随浓度继续上升。

**English**

Combustion moves stored carbon into the atmosphere as CO₂. Greenhouse gases absorb and re-emit outgoing infrared radiation. At the initial temperature, less energy escapes to space and the system warms toward a new energy balance. Slower emissions growth can still add to the atmospheric stock.

### 23.2　《巴黎协定》的温度目标 / Paris temperature objective

题 / Q p. 511　书末 / Key p. 736　· 口径核对 / Check

**相对工业化前，把全球平均升温控制在远低于 2°C，并努力限制在 1.5°C。**

协定第 2 条第 1 款 (a) 同时包含两层目标。书末只突出 1.5°C，完整作答应同时说明基期、全球平均口径和两层温度表述。

> 这是政策目标，不保证所有地区或所有年份都低于同一温度阈值。

**English**

Article 2(1)(a) sets the benchmark relative to pre-industrial global mean temperature. Keep warming well under 2°C and pursue a 1.5°C limit. The short answer highlights only the latter. These are policy objectives, not a forecast or a cap on every local annual reading.

[巴黎协定 · Paris Agreement, Art. 2](https://unfccc.int/files/essential_background/convention/application/pdf/english_paris_agreement.pdf#page=5)

### 23.3　SSP 是什么，怎样用 / Shared Socioeconomic Pathways

题 / Q p. 511　书末 / Key p. 736　· 口径核对 / Check

**SSP 是共享社会经济路径（Shared Socioeconomic Pathways），用于描述人口、增长、技术与制度等不同未来。**

把社会经济路径与排放、辐射强迫设定相结合，气候模型才产生相应温升范围。例如 SSP2-4.5 中前半标识社会经济路径，后半指约 2100 年的辐射强迫水平，单位 W/m²。

> 表 23.1 是教学简表。路径编号不是发生概率，也不能直接把 4.5 当升温摄氏度。

**English**

Shared Socioeconomic Pathways (SSPs) describe alternative demographic, economic, technological and institutional futures. Combined with emissions and forcing assumptions they support climate projections. In SSP2-4.5 the first part identifies the pathway and the second indicates approximately 4.5 W/m² of forcing by 2100. It is neither a temperature increase nor a probability.

[IPCC AR6 WGI, Ch. 1](https://www.ipcc.ch/report/ar6/wg1/chapter/chapter-1/)

### 23.4　碳税与总量交易有何区别 / Carbon tax versus cap and trade

题 / Q p. 511　书末 / Key p. 736

**碳税直接设定单位排放的价格，总量交易先限定配额数量再让市场定价。**

若每吨税额为 50，减排一吨只需 30 的企业愿意减排。总量交易下，若配额价格为 50，该企业同样可能减排并出售或节省配额。

> 简单制度下前者的排放量不确定，后者的配额价格不确定。做现金流压力测试时冲击变量因此不同。

**English**

A tax fixes a price per tonne. A cap sets total allowances and allows trading to determine their price. At a tax or permit price of 50, reducing emissions at cost 30 is attractive. In simple designs a tax leaves aggregate emissions uncertain, while a cap leaves compliance prices uncertain.

### 23.5　物理风险与转型风险 / Physical and transition risks

题 / Q p. 511　书末 / Key p. 736

**物理风险来自气候现象本身，转型风险来自低碳转型中的政策、技术和需求变化。**

洪水破坏厂房可同时削弱还款能力和抵押物回收。碳价上升或新技术取代旧设备则可能压低利润并使资产提前报废。

> 两条路径都可进入信用、市场和操作风险。避免对同一笔现金流冲击重复计损。

**English**

Physical events such as floods can interrupt production and damage collateral, increasing default odds and loss severity. Carbon prices or cleaner technology can reduce margins and strand older assets during transition. Both routes feed conventional financial risks. Avoid double counting the same cash-flow effect.

### 23.6　气候变化如何影响保险公司 / Climate risk to insurers

题 / Q p. 511　书末 / Key p. 736

**赔付频率、严重度、跨保单相关性、死亡率以及投资资产价值都可能变化。**

灾害集中发生会使多个地区或险种同时索赔，推高再保成本。极端高温可能增加健康与死亡赔付。受损行业的债券还可能在赔款高峰期跌价。

> 历史平均损失可能低估趋势。按地区和险种做前瞻情景，检查再保限额、免赔和现金到账时间。

**English**

Changing catastrophe frequency, severity and spatial dependence can raise claims and reinsurance costs. Heat may raise health and mortality claims. Investment assets can also lose value as cash is needed. Replace simple historical averages with forward scenarios by region and line, including reinsurance limits and settlement timing.

### 23.7　ESG 三个维度 / The three ESG dimensions

题 / Q p. 511　书末 / Key p. 736

**ESG 代表环境（Environmental）、社会（Social）和治理（Governance）。**

环境包括水资源和污染，社会包括员工安全与消费者权益，治理包括董事会监督、审计与薪酬激励。每一项都应能对应到经营行为和可核实指标。

> 相同总分可能掩盖不同分项风险，授信时要看具体行业和损失路径。

**English**

ESG stands for Environmental, Social and Governance. Environmental issues include water and pollution. Social issues include worker safety and customer treatment. Governance covers oversight, audit and incentives. Link each to measurable operating practices. Similar aggregate scores can conceal very different exposures to loss.

### 23.8　识别漂绿 / Greenwashing

题 / Q p. 511　书末 / Key p. 736

**漂绿是通过误导性声明让产品或公司显得比实情更环保。**

例如企业只披露某工厂用电下降，却把高排放工序转包，并宣称全产业链大幅减排。核查声明覆盖范围、基期、绝对量、强度和第三方证据。

> 异常不等于已证明误导。先确认披露口径是否与宣传结论一致。

**English**

A misleading environmental claim overstates actual performance. A company may outsource emissions-intensive work, show lower power use at one plant and claim a full supply-chain improvement. Compare boundaries, baselines, absolute and intensity measures and independent evidence before reaching a conclusion.

### 23.9　养老金与基金怎样影响真实排放 / How institutional investors can act

题 / Q p. 511　独立解答 / Further

**可通过资本配置、股东治理和透明监督改变企业融资条件与决策。**

投资节能改造和低碳基础设施，给转型融资设置可量化里程碑。通过投票、董事会问责和联合参与推动信息披露，未达标时逐级升级，必要时退出。

> 二级市场卖出会降低组合账面碳足迹，却可能只把股票转给别人。应同时追踪企业实际排放、受托目标和风险回报。

**English**

Finance efficiency upgrades and low-carbon infrastructure with measurable milestones. Use voting, engagement and director accountability to improve disclosure and transition execution, escalating when milestones fail. Selling existing shares may merely transfer ownership. Track real emissions alongside portfolio metrics, fiduciary objectives and risk-adjusted returns.

### 23.10　气候以外的 ESG 与可持续议题 / ESG beyond climate

题 / Q p. 511　独立解答 / Further

**可选水污染、生物多样性、劳动条件、隐私保护、反腐和董事会独立性等。**

化工厂排污影响饮用水并引起清理费用。供应商侵犯劳工权益可能中断订单。采购回扣和监督失灵会侵蚀利润并引发诉讼。以上均无需假设全球气温变化。

> 举例时写明利益相关方、损害方式和可观察的结果，避免把 ESG 缩成碳排放。

**English**

Local water contamination may trigger remediation costs. Supplier labor abuses can interrupt sales. Privacy failures harm customers, while bribery and weak board oversight erode margins and create legal exposure. These are sustainability concerns independent of warming. Identify the affected stakeholder and a measurable outcome.

## 24　全面风险管理 / Enterprise Risk Management

### 24.1　ERM 为什么需要双向管理 / Top-down and bottom-up ERM

题 / Q p. 528　书末 / Key p. 736

**自上而下由董事会或高管确定全行风险限额，自下而上由各业务单元制定具体限额并汇总核对。**

董事会先确定能承受的损失、资本和流动性底线。各部门识别客户、产品和操作上的具体风险，再将共同因子、集中度和抵消关系纳入合并测算。

> 各部门分别守限仍可能共同押注地产。聚合后必须核对全行风险并重新分配额度。

**English**

The board translates risk appetite into capital, liquidity and loss limits. In the bottom-up approach each unit sets its own limits. Test the resulting aggregate exposure against firm-wide limits by combining unit risks with dependence, offsets and concentrations. Separately compliant desks might all be exposed to property. Reconcile aggregate risk to the board’s capacity and revise limits as needed.

### 24.2　Bowman 悖论的含义 / Bowman’s paradox

题 / Q p. 528　书末 / Key p. 736

**部分企业战略和会计业绩样本中，波动更高反而伴随平均回报更低。**

优质管理可能同时提高平均利润并控制波动。表现不佳的企业也可能为扭转局面主动冒险，形成反向因果。

> 这里观察的是企业层面的已实现回报和总波动。资本市场理论通常讨论事前期望回报与系统性风险，二者可以并存。

**English**

Some corporate samples show a negative association between realized profitability and variability. Good management might both stabilize and improve profits. Alternatively, poorly performing firms may gamble to recover. This empirical relationship concerns total variability and realized results, whereas asset pricing links expected return to priced systematic risk.

### 24.3　如何权衡眼前利润和长期后果 / Long-run consequences in risk culture

题 / Q p. 528　书末 / Key p. 736

**应把未来赔付、客户关系、监管和声誉成本纳入今天的决策。**

高佣金复杂互换能立即确认收入，但客户若不理解累积条款，几年后可能发生严重亏损、投诉和诉讼。先模拟客户现金流，评估适当性，再比较生命周期净收入。

> 把第 521 页的铁路互换代入。前两年省下的利息没有给此后支付设上限。

**English**

An upfront swap fee can conceal future complaints, remediation and lost clients if the buyer misunderstands cumulative terms. Simulate customer cash flows and assess suitability before measuring lifetime profitability. The rail swap on p.521 illustrates how two cheap years leave later payments uncapped.

### 24.4　怎样改变短期激励 / Incentives beyond the current year

题 / Q p. 528　书末 / Key p. 736

**把报酬、审批和复盘周期延伸到交易风险实际暴露的时期。**

递延部分奖金，约定未归属报酬调减及适用时的追索。绩效同时考察资本成本、投诉、损失与限额遵守情况，高风险产品独立审批并跟踪多年。

> 只有递延日期却没有业绩调整条款，仍可能保留提前确认收入的激励。

**English**

Defer pay through the risk horizon and make it subject to reductions or recovery under defined conditions. Include capital charges, complaints, limit adherence and realized losses in appraisal. Independently approve high-risk products and follow them after sale. Delayed but unconditional payments alone may preserve short-term incentives.

### 24.5　企业全面风险管理的独特之处 / What makes ERM different

题 / Q p. 528　书末 / Key p. 736

**ERM 把各类风险放在同一战略、资本和流动性框架下判断。**

市场风险团队可能认为对冲成功，资金部门却面临保证金缺口。统一场景下同时观察市值、现金、信用和声誉，就能判断一家机构整体能否承受。

> 专业团队仍负责各自模型。ERM 的增量在于共同假设、跨部门依赖和统一决策权限。

**English**

ERM connects specialized risk measures to common strategy, capital and liquidity constraints. A hedge may reduce market loss but trigger a margin shortage. Combining cash, value, credit and reputation in one scenario reveals enterprise consequences. Specialist measurement remains useful within shared assumptions and decision rights.

### 24.6　年亏损不超过 20% 的 90% 目标 / A 90% annual loss constraint

题 / Q p. 528　书末 / Key p. 736

**按式 (24.1) 的正态单因子假设，临界 β≈1.88794。对非负 β，这是满足约束的上限。**

组合年收益的第 10 百分位为 0.03+β[(0.1245−0.03)−1.28155×0.1688]。令其等于 −0.20，得 β=(−0.20−0.03)/(0.0945−1.28155×0.1688)。

> 若用指数与无风险资产实现，约持有 188.8% 指数并借入 88.8%。融资成本、跟踪误差和肥尾均会影响实际结果。

**English**

Under the normal market-plus-cash model the tenth percentile is 0.03+β[(0.1245−0.03)−1.28155×0.1688]. Set this equal to −0.20 to get β=1.88794. The coefficient of β is negative, so this is the largest admissible nonnegative beta. Replication requires 188.8% market exposure financed by 88.8% borrowing at the assumed rate. Fat tails or funding frictions change the result.

### 24.7　利率持续 8% 时的累积支付 / Persistent 8% Euribor

题 / Q p. 528　书末 / Key p. 737

**按书末的季度计数，第六年末年化支付率为 65.76%。**

前两年利差为零。此后 R=8% 高于上限 6%，每季新增 2×(8%−6%)=4 个百分点，区间内减扣不触发。四年共 16 次递推，期末利差 64%，另加基础利率 1.76%。

> 这是第 16 次调整后的年化票息。它不等于前六年平均资金成本，也不是按季度复利增长。

**English**

After two spread-free years, an 8% fixing adds 2×(8%−6%)=4 percentage points per quarter. No in-band deduction applies. Six years from inception there have been 16 such updates, so the annualized rate is 1.76%+16×4%=65.76%. This is the ending coupon, distinct from the average paid or a compounded return.

### 24.8　三种常见判断偏差 / Three cognitive biases

题 / Q p. 528　书末 / Key p. 737

**锚定、可得性偏差和代表性偏差。**

锚定指被初始数值牵制，例如去年额度 100 就只肯改到 95。可得性偏差指把近日新闻中的事故视为高频。代表性偏差指用少量外观相似的成功客户替代行业基准违约率。

> 分别用独立初估、长样本频率和基准率比较纠偏。单次故事只能提示情景，不能直接估计概率。

**English**

Anchoring means adjusting too little from last year’s limit. Availability means treating a vivid recent accident as common. Representativeness means inferring safety from resemblance to a few successful borrowers while ignoring base rates. Counter these with independent estimates, longer event histories and explicit comparison with a reference class.

### 24.9　铁路互换四年平均利率的 500 路模拟 / Four-year rail swap simulation

题 / Q p. 529　独立解答 / Further　· 口径核对 / Check

**取合约最初四年，季度波动 10、20、50 bp 时，模拟的四年平均年化利率均值依次为 1.7600%、1.7723%、2.6410%。**

以百分点为单位，R₀=4，Rₜ=Rₜ₋₁+(x/100)Zₜ。NumPy default_rng(2409) 抽 500×16 个独立标准正态，三档共用冲击。前 8 季利差锁零但 R 继续演化，后 8 季取季度末 R 更新 s=max(0,s旧+2max(2−R,0)+2max(R−6,0)−D)，区间内 D=0.5，否则为 0。每条路径对 16 个 1.76+s 求平均。各组计数除以 500 即概率，如 50 bp 下平均年息超过 5% 的概率为 (37+7)/500=8.8%。

按等于 1.76%、(1.76,2]、(2,3]、(3,5]、(5,10]、大于 10% 分组，10 bp 有 500/0/0/0/0/0，20 bp 有 492/4/3/0/1/0，50 bp 有 282/66/64/44/37/7。

> 三组中位数都是 1.76%，50 bp 的第 95 百分位约 7.40%。低波动样本没有越界不代表概率为零。若改从优惠期结束起计四年，另设此时 R=4%，模拟 16 次利差重置，均值改为 1.7600%、1.7727%、3.0015%。

**English**

Interpret the horizon as the first four contract years. In percentage points start R=4 and add (x/100)Z quarterly. Use 500×16 independent standard normals from NumPy default_rng(2409), common across cases. Rates evolve throughout. Set spread s=0 for eight quarters. For each remaining quarter-end update s=max(0,s+2max(2−R,0)+2max(R−6,0)−D), with D=0.5 inside [2,6] and zero outside. Average all 16 annualized coupons 1.76+s per path.

For 10, 20 and 50 bp the means are 1.7600%, 1.7723%, 2.6410%. In bins 1.76 exactly, (1.76,2], (2,3], (3,5], (5,10], above 10 percent, counts are 500/0/0/0/0/0, 492/4/3/0/1/0 and 282/66/64/44/37/7. Divide bin counts by 500. At 50 bp, (37+7)/500=8.8% of averages exceed 5%. All medians are 1.76%. The 50 bp 95th percentile is 7.40%. Starting a fresh four-year window after the teaser at R=4% with 16 resets gives means of 1.7600%, 1.7727% and 3.0015%.

![24.9](figures/24.9.svg)

### 24.10　97.5% 置信度下的基金 β 上限 / A 97.5% annual loss constraint

题 / Q p. 529　独立解答 / Further

**按表 24.1 和式 (24.1)，最大非负 β≈1.18872。**

取下尾 2.5% 的标准正态分位 −1.959964。令 0.025+β[0.1245−0.025−1.959964×0.1688]=−0.25。解得 β=−0.275/(0.0995−0.33084)≈1.189。

> 按指数加现金组合，指数占 118.87%，净借款 18.87%。若不准借款，β=1 也满足目标。别把 97.5% 上尾分位直接加到均值上。

**English**

Use the lower 2.5% normal quantile −1.959964. Setting 0.025+β[0.1245−0.025−1.959964×0.1688]=−0.25 gives a maximum nonnegative β of 1.18872. The market-plus-cash implementation borrows 18.87% to hold 118.87% in the index. An unlevered beta of one also satisfies the constraint.

## 25　巴塞尔 I、II 与偿付能力 II / Basel I, Basel II, and Solvency II

### 25.1　同业破产为什么可能伤及其他银行 / Contagion after a bank fails

题 / Q p. 559　书末 / Key p. 737

**竞争减少的收益可能被交易对手损失、挤兑和资产抛售外溢抵消。**

钢厂退出可能把订单让给竞争者。银行之间却常互有拆借、衍生品和结算敞口。一家倒闭会使债权行减记，存款人又可能怀疑相似银行，迫使其卖出共同资产并压低市价。

> 区分直接合同传染和经由信心、价格传染。即使没有双边敞口也可能受损。

**English**

A steel rival may gain customers when a producer exits. Banks also lend, settle and trade with each other, so a failure impairs other banks’ claims. Depositor doubts and forced sales of common assets can spread losses without a direct contract. These effects can overwhelm reduced competition.

### 25.2　存款保险为何强化资本监管的必要性 / Deposit insurance and bank capital

题 / Q p. 559　书末 / Key p. 737

**受保护存款人的监督动力变弱，股东有更强的加杠杆和冒险激励。**

若存款利率不能充分反映银行风险，银行提高资产风险后仍能获得相近融资成本。有限责任使股东保留上涨收益，而尾部部分损失由保险机制承担。

> 要求风险相称的自有资本，既扩大先行吸收损失的缓冲，也增加股东承担的下行风险。

**English**

Insured depositors have less incentive to monitor a bank or demand higher rates for more risk. Limited liability lets owners capture upside while some extreme losses reach the insurer. Risk-sensitive equity requirements put more owner funds at stake and provide a first-loss cushion.

### 25.3　初始价值为零的利率互换有多少信用风险 / Credit exposure on a par interest-rate swap

题 / Q p. 559　书末 / Key p. 737

**初始重置成本为零，五年内仍有潜在未来敞口。1 亿美元名义本金只是计息基数。**

若利率变化令本行收到的现金流现值超过应付现值，Vₜ>0，此时对手方违约会损失替换合约的价值。忽略净额与抵押，近似损失为 (1−回收率)×max(Vₜ,0)。

> 利率互换不交换名义本金。估值为零既不能推出未来总是零，也不能把本金等同于最大信用损失。

**English**

The $100m notional scales interest payments and is not exchanged. At inception the replacement cost is zero. Later rate changes may make the remaining cash flows valuable to the bank. Unsecured default loss is approximately (1−recovery)×max(Vₜ,0). Credit exposure therefore depends on future rates and the timing of default.

### 25.4　货币互换的潜在敞口为何通常更大 / Currency versus interest-rate swaps

题 / Q p. 560　书末 / Key p. 737

**货币互换还有跨币种本金交换，大额本金的本币价值直接受汇率冲击。**

同币种利率互换主要比较两条利息腿。货币互换到期还要按合同交割本金，汇率变动会让两笔本金的等值差显著扩大，正重置成本随之上升。

> 这是其他条件相近时的比较。期限、波动、抵押和结算同步性都会改变实际敞口。

**English**

A same-currency interest swap mainly exchanges interest differences. A currency swap also exchanges principal in different currencies. FX moves can create large differences in domestic value between these principal legs, raising potential replacement cost. Compare similar maturities and collateral terms. Settlement timing adds a separate consideration.

### 25.5　负市值互换的资本计算 / Negative swap value and the add-on

题 / Q p. 560　书末 / Key p. 737　· 口径核对 / Check

**当前信用敞口为零，未来可能转正。表 25.2 的 0.5% 是附加系数，仍须乘风险权重和资本率。**

四年期利率互换，信用等值额 CE=max(V,0)+0.005N=0.005N。按书中 Basel I，RWA=w×CE，K=8%×RWA。若是公司对手方 w=50%，K=0.020%N。若是 OECD 银行 w=20%，K=0.008%N。

> 书末将附加额称作资本，漏掉后两步。题面未给对手方类型，完整答案需保留 w 或分情形。

**English**

Current exposure is zero, but a four-year swap can turn positive. Table 25.2 gives credit equivalent exposure CE=0.005N. Then RWA=w×CE and capital=0.08w×0.005N. This is 0.020% of notional for a corporate at 50% weight or 0.008% for an OECD bank at 20%. The key’s 0.5% is the add-on before risk weighting and capital conversion. The counterparty is unspecified.

[BCBS · Potential exposure (1995)](https://www.bis.org/publications/199504-standards-basel-capital-accord-treatment-potential-exposure-off-balance-sheet-items)

### 25.6　三笔公司衍生品未净额时的资本 / Unnetted corporate derivatives

题 / Q p. 560　书末 / Key p. 737

**三笔资本为 0.150、0.160、0.240 百万美元，合计 0.550 百万美元。**

按表 25.2 把正市值与附加额相加，单位百万美元。(a) 0+250×1.5%=3.75。(b) 3.5+100×0.5%=4。(c) 1+50×10%=6。

总 CE=13.75，乘公司衍生品权重 50% 得 RWA=6.875，乘 8% 得 0.55。

> 第一笔的负市值不抵第二笔。商品按其他商品档，黄金另按外汇档。

**English**

In USD millions, current positive value plus add-on is (a) 0+250×1.5%=3.75, (b) 3.5+100×0.5%=4 and (c) 1+50×10%=6. No negative value offsets another trade. Multiply each by the 50% corporate derivative weight and 8% capital ratio. Individual capital amounts are 0.150, 0.160, 0.240. Total CE=13.75, RWA=6.875 and capital=$0.55m.

### 25.7　1995 年修订后如何应用净额 / Applying the 1995 amendment

题 / Q p. 560　书末 / Key p. 737

**资本约 0.37133 百万美元，较未净额减少约 0.17867 百万美元。**

毛正市值 G=3.5+1=4.5，净正市值 N=−2+3.5+1=2.5。NRR=N/G=0.55556，毛附加额 A=3.75+0.5+5=9.25。

CE=N+(0.4+0.6NRR)A=9.28333。RWA=4.64167，K=4.64167×8%=0.37133。

> 先确认法律上可执行且在同一净额集。附加额按规定折算，并非全额相抵。

**English**

Gross positive value is 4.5 and net positive value is 2.5 in USD millions. NRR=2.5/4.5 and gross add-ons total 9.25. In an enforceable netting set, CE=2.5+(0.4+0.6×NRR)×9.25=9.28333. Multiply by 50% and 8% for RWA 4.64167 and capital 0.37133, saving 0.17867. Add-ons do not disappear.

### 25.8　全部正市值时净额条款还有价值吗 / Netting when every trade is positive

题 / Q p. 560　书末 / Key p. 737　· 口径核对 / Check

**当前存在正敞口，但净额条款不能进一步降低敞口或资本要求，未来可能产生抵销收益。**

所有 Vᵢ>0 时，Σmax(Vᵢ,0)=max(ΣVᵢ,0)，所以 NRR=1，附加额系数 0.4+0.6=1。若日后部分交易变负，净额才可能减少违约损失。

> 书末的“没有价值”针对当前计算。合同整个存续期内仍可能有保护价值。

**English**

At present, summing positive values equals taking the positive part of the sum. NRR=1 and the adjusted add-on factor is 0.4+0.6=1. There is no current capital relief. Future changes of sign can create offsets, so today’s zero benefit need not persist throughout the agreement.

### 25.9　为什么把资本乘 12.5 / Why multiply by 12.5?

题 / Q p. 560　书末 / Key p. 737

**把以货币表示的资本要求反算成风险加权资产，便于统一加总。**

在书中的 8% 总资本基准下，K=0.08RWA，故 RWA=K/0.08=12.5K。若内部模型给出资本 8，折算为 RWA 100，再乘 8% 正好还原。

> 只对“资本金额”作这一步。已经是风险加权资产的结果再乘一次会严重高估。

**English**

Under the 8% total capital convention, K=0.08RWA. Inversion gives RWA=12.5K. A charge of 8 becomes 100 of comparable RWA, which can be combined with other risk categories. Apply the conversion only to a capital amount. Applying it again to RWA double counts.

### 25.10　贷款改成持有债券会改变什么 / Replacing a loan with debt securities

题 / Q p. 560　书末 / Key p. 737

**同一客户的一千万美元融资，可能从银行账簿贷款信用风险计量变成交易账簿证券的市场与信用相关资本计量。**

贷款通常拟持有收息。若购入债券是为了交易、逐日估值且符合划分条件，风险表现为价格、利差和违约跳跃。早期规则下交易账簿资本可能较低，Basel II.5 的增量风险资本部分弥补了差异。

> 证券形式不能单独决定账簿归属。持有收息的债券仍可能在银行账簿。

**English**

A $10m held loan usually attracts banking-book credit capital. A security genuinely acquired for trading may instead be marked daily and attract market, spread and default-related charges. Older trading-book treatment could lower capital. Basel II.5 added incremental risk charges. A change of legal form alone cannot determine book assignment.

### 25.11　为什么优质企业贷款曾经缺乏吸引力 / High-grade corporate lending

题 / Q p. 560　书末 / Key p. 738

**Basel I 对一般公司贷款粗分权重，优质客户利差低，资本回报偏低。Basel II 提高了风险敏感性。**

两笔同额公司贷款即使评级不同，按旧表都可能乘 100%。银行承销后分销债券可赚手续费并减少长期占资。按表 25.4，AA 公司标准权重可降至 20%，内部评级法也考虑 PD。

> 承销过程中若保留库存或承诺，仍有风险。比较应看扣除预期损失和资本成本后的收益。

**English**

Basel I often applied the same 100% loan weight to strong and weak companies, while the stronger borrower paid a narrower spread. Underwriting and distributing bonds earned fees with less retained exposure. Basel II links capital to credit quality, including a 20% AA corporate weight in Table 25.4 or PD-sensitive IRB treatment. Retained underwriting inventory still carries risk.

### 25.12　监管套利的含义 / Regulatory arbitrage

题 / Q p. 560　书末 / Key p. 738

**在经济风险基本不变或下降很少时，利用规则口径差异降低监管资本。**

例如相同债务人和损失顺序的风险，若因法律包装或账簿分类不同而计得更少资本，形式变化就带来了资本节约。

> 判断时对比交易前后压力损失、追索义务和尾部敞口。真正将损失风险转给独立第三方与单纯改变标签有区别。

**English**

A firm may reduce required capital by changing the legal wrapper or classification of an exposure while retaining essentially the same underlying risk. Compare stress losses, recourse and tail exposure before and after. A genuine transfer of losses to an independent party can create economically justified relief.

### 25.13　IRB 资本公式四个乘数 / Four IRB factors

题 / Q p. 560　书末 / Key p. 738

**式 (25.9) 为 K=EAD×LGD×(WCDR−PD)×MA。**

EAD 是违约时金额，LGD 是违约后损失比例，二者相乘给出违约时的金额损失。WCDR 是一年系统损失处于 99.9% 分位时的条件违约率，对应约千分之一的极差情景，PD 是通常的一年违约概率，两者之差隔离意外损失。MA 调整较长期限内信用质量恶化的影响。

> PD、LGD 用小数，只有 EAD 带货币单位。预期损失已经扣去，不应再减一次。

**English**

K=EAD×LGD×(WCDR−PD)×MA. Exposure at default times loss given default converts a default into a monetary loss. The stressed conditional default rate at the 99.9% systematic-loss threshold less average PD isolates unexpected default loss. The maturity adjustment captures longer exposure to deterioration. Only EAD carries currency units. Do not deduct expected loss twice.

### 25.14　抵押品简单法与综合法 / Simple and comprehensive collateral methods

题 / Q p. 560　书末 / Key p. 738

**简单法调整被覆盖部分的权重，综合法先调整净敞口金额。**

简单法对抵押覆盖部分用合格抵押品权重并考虑下限，未覆盖部分用客户权重。综合法把暴露向上、抵押价值向下调整并考虑汇率错配，对剩余正敞口应用客户权重。

> 如 E=100、抵押 C=80，抵押折扣 10% 且其余调整为零，则综合法剩余 100−72=28。

**English**

The simple approach substitutes the eligible collateral weight, subject to floors, on the covered portion and keeps the counterparty weight elsewhere. The comprehensive approach inflates exposure and haircuts collateral, including currency mismatch, before applying the counterparty weight to the positive residual. With E=100 and C=80 at a 10% haircut only, the residual is 28.

### 25.15　标准法、基础 IRB 和高级 IRB / Standardized, foundation and advanced IRB

题 / Q p. 560　书末 / Key p. 738

**主要区别在于谁估计风险参数以及采用什么资本映射。**

按本章公司暴露，标准法使用监管规定的类别及外部评级权重。基础 IRB 由银行估 PD，其余主要参数按监管值。高级 IRB 可在批准条件下估计 PD、LGD、EAD 和有效期限 M。

> IRB 仍使用规定的相关性和资本函数。零售 IRB 另有安排，不能照搬公司分类。

**English**

For corporate exposures, standardized treatment maps categories and external grades to prescribed weights. Foundation IRB supplies bank PD estimates with other main inputs prescribed. Advanced IRB permits approved internal estimates of PD, LGD, EAD and effective maturity. The correlation framework and capital function remain prescribed. Retail IRB has separate treatment.

### 25.16　Basel II 操作风险三种方法 / Basel II operational methods

题 / Q p. 560　书末 / Key p. 738

**从全行收入代理、分业务线收入代理，到经批准的内部损失模型。**

基础指标法一般取过去三年正总收入的平均值乘 15%。标准法按不同业务线适用不同系数再聚合。高级计量法使用内部与外部损失、情景和控制因素来估计一年 99.9% 尾部损失，并按规则处理预期损失。

> 本题的 standardized approach 属于旧框架。第 20 章的 SMA 另有 BI、BIC 和损失乘数。

**English**

The basic indicator uses 15% of average positive annual gross income over three years. The standardized method applies business-line coefficients and aggregates charges. Advanced measurement uses approved loss models, internal and external data, scenarios and controls for the one-year 99.9% tail with specified expected-loss treatment. Distinguish this historical standardized method from Chapter 20’s SMA.

### 25.17　其他零售贷款的 IRB 资本 / Other retail IRB exposure

题 / Q p. 560　书末 / Key p. 738

**以百万美元计，RWA≈142.404，总资本≈11.392，一级至少 5.696。若恰取最低一级，其余 5.696 可用二级。**

按一般非按揭、非合格循环零售，ρ=0.03+0.13exp(−35×0.01)=0.121609。令 Φ 表示标准正态分布函数，WCDR=Φ[(Φ⁻¹(0.01)+√ρ Φ⁻¹(0.999))/√(1−ρ)]=0.091374。

零售不乘期限调整，K=200×0.70×(0.091374−0.01)，RWA=12.5K。

> 与书末及第 553–554 页算例一致，未另乘监管者可选的缩放因子。一级资本可以高于最低额，因此相同数额的二级不是必需。合格循环零售的相关参数不同。

**English**

Assume ordinary retail loans outside mortgages and qualifying revolving credit. Correlation is 0.03+0.13exp(−35×0.01)=0.121609. Using the standard normal CDF, WCDR=Φ[(Φ⁻¹(0.01)+√ρ Φ⁻¹(0.999))/√(1−ρ)]=0.091374. No maturity adjustment applies. K=200×0.70×(WCDR−0.01)=$11.392m and RWA=12.5K=$142.404m. Following the key, no additional discretionary scaling factor is applied. Tier 1 must supply at least $5.696m. Tier 2 can cover the balance if Tier 1 is at its minimum.

### 25.18　正确 VaR 模型出现五次以上超越的概率 / Five or more backtest exceptions

题 / Q p. 561　书末 / Key p. 738

**包括第五次在内，概率约 10.7812%。**

在每日 99% VaR 校准正确且超越事件独立时，X∼Binomial(250,0.01)。P(X≥5)=1−Σₖ₌₀⁴ C(250,k)0.01^k 0.99^(250−k)。表格可用 1−BINOM.DIST(4,250,0.01,TRUE)。

> 均值 2.5 不等于上限。触发监管加乘并不自动证明模型错误，聚集性也要另查。

**English**

With independent daily exceptions at 1%, X has a binomial distribution with n=250. Compute 1−P(X≤4)=1−BINOM.DIST(4,250,0.01,TRUE)=0.107812. The mean is 2.5, but at least five exceptions still occur about 10.78% of the time under this null. An increased multiplier is not by itself proof of misspecification.

### 25.19　附加额为什么应考虑市值 / Why let an add-on depend on value?

题 / Q p. 561　独立解答 / Further

**附加额捕捉未来正敞口，交易当前离零有多远会影响转为正值的机会。**

旧法对同期限同本金合约给同一附加额。若未来价值约为 V+ΔV，潜在信用敞口取 max(V+ΔV,0)。同一 ΔV 分布下，深度负值合约转正概率较小，平价合约更容易出现敞口。

> 应比较未来正敞口与已有重置成本，避免把当前正值重复计入。还需考虑波动、剩余期限、净额和抵押。

**English**

The add-on captures possible future exposure beyond current replacement cost. For identical shocks ΔV, the distribution of max(V+ΔV,0) depends on current V. A deeply negative swap is less likely to create positive exposure than one at par, yet a notional-only factor treats them alike. A refined add-on should avoid double counting current exposure and consider volatility, maturity, netting and collateral.

### 25.20　银行对手方的三笔合约与净额效果 / Bank counterparty with and without netting

题 / Q p. 561　独立解答 / Further

**假定对手方是 OECD 银行，未净额资本 212,800 美元，净额后 74,400 美元。**

以百万美元计，外汇、股票、石油的附加额依次为 50×5%=2.5、20×6%=1.2、30×12%=3.6。无净额 CE 分别为 4.5、5.2、3.6，总和 13.3。

净正市值 max(2+4−5,0)=1，毛正市值 6，NRR=1/6。净 CE=1+(0.4+0.6/6)×7.3=4.65。两者乘 20%×8% 得资本，节省 138,400 美元。

> 题面只写另一家银行。如对手权重另为 w，两种资本应改用 13.3×w×0.08 和 4.65×w×0.08 百万美元。

**English**

Assume an OECD bank at 20%. In USD millions, FX, equity and oil add-ons are 50×5%=2.5, 20×6%=1.2 and 30×12%=3.6. Gross credit equivalents 4.5, 5.2 and 3.6 total 13.3. Net replacement cost is max(2+4−5,0)=1 and NRR=1/6. Net CE=1+(0.4+0.6/6)×7.3=4.65. Multiplying each total by 0.20×0.08 gives $212,800 and $74,400, saving $138,400. Substitute the applicable bank weight if different.

### 25.21　AA 企业对手方的 Basel I 和 II 对比 / AA corporate under Basel I and II

题 / Q p. 561　独立解答 / Further

**Basel I 未净额 50 万美元，净额后 27 万。Basel II 标准法相应为 20 万与 10.8 万美元。**

用百万美元。两年利率互换、九个月外汇、半年黄金的附加额为 0.5、1.5、0.5，合计 2.5。未净额 CE=3+0+7+2.5=12.5。净正值 3−5+7=5，NRR=5/10。净 CE=5+(0.4+0.6×0.5)×2.5=6.75。

保持 CEM 口径，Basel I 公司衍生品权重 50%，表 25.4 的 AA 企业权重 20%。各 CE 乘权重再乘 8%。

> 黄金对应表 25.2 的“外汇与黄金”列。题目最后一句未重申净额约定，故两种结果均列。

**English**

In USD millions the rate, FX and gold add-ons are 0.5, 1.5 and 0.5. Gold uses the FX and gold column. Gross CE=3+7+2.5=12.5. Net positive value is 5 with NRR=5/10, so net CE=5+(0.4+0.6×0.5)×2.5=6.75. Keeping the CEM exposures, multiply by 50% then 8% for Basel I, giving $500,000 and $270,000. The AA corporate weight of 20% gives $200,000 and $108,000 under Basel II standardized treatment.

### 25.22　BBB 公司贷款的 IRB 与标准法 / BBB corporate loans under IRB

题 / Q p. 561　独立解答 / Further

**IRB 的 RWA 约 397.11 百万美元，总资本 31.77，一级最低 15.88。两种标准对照均为 RWA 500、总资本 40。**

PD=0.003，ρ=0.12[1+exp(−50PD)]=0.223285。WCDR=Φ[(Φ⁻¹(PD)+√ρ Φ⁻¹(0.999))/√(1−ρ)]=0.072015。b=[0.11852−0.05478ln(PD)]²=0.190746，MA=[1+(3−2.5)b]/(1−1.5b)=1.53439。

K=500×0.60×(0.072015−0.003)×1.53439=31.7689。RWA=12.5K。若一级只占一半，二级补 15.8844。旧 Basel I 公司贷款与 Basel II 标准法 BBB 权重均为 100%，一级最低 20，另 20 可由二级补。

> 与本章例题一致，未另乘第 553 页提到的可选缩放因子。本题用公司贷款权重，不用衍生品的 50%。IRB 相对两种对照节约约 8.23 百万美元资本。

**English**

Following the chapter examples, omit any additional discretionary scaling factor. With PD=0.003, ρ=0.12[1+exp(−50PD)]=0.223285 and WCDR=Φ[(Φ⁻¹(PD)+√ρ Φ⁻¹(0.999))/√(1−ρ)]=0.072015. Compute b=[0.11852−0.05478ln(PD)]²=0.190746 and MA=[1+0.5b]/(1−1.5b)=1.53439. K=500×0.60×(0.072015−0.003)×MA=$31.769m, RWA=$397.11m. Tier 1 minimum is $15.884m, leaving the same possible Tier 2 balance. Both Basel I loans and Basel II standardized BBB loans carry 100% weight, hence $500m RWA and $40m capital with at least $20m Tier 1.

## 26　危机后的监管改革 / Basel II.5, Basel III, and Other Post-Crisis Changes

### 26.1　Basel II.5 的三项主要变化 / Three changes in Basel II.5

题 / Q p. 583　书末 / Key p. 739

**压力 VaR、增量风险资本 IRC 和综合风险计量 CRM。**

压力 VaR 防止平静期低波动掩盖损失。IRC 计入信用评级迁移和违约。CRM 针对依赖信用相关性的组合，捕捉多重违约、利差与相关性风险。

> CRM 在相应范围内取代部分原有费用。不能对所有工具无区别地叠加三项。

**English**

Stressed VaR counters reliance on calm recent observations. The incremental risk charge covers migration and default in credit-sensitive trading positions. The comprehensive risk measure addresses correlation-dependent portfolios, including joint defaults and spread risks. CRM replaces specified charges for those positions, so the three measures do not simply add to every trade.

### 26.2　Basel III 的六个组成部分 / Six Basel III elements

题 / Q p. 583　书末 / Key p. 739

**资本定义与最低要求、资本留存缓冲、逆周期缓冲、杠杆率、流动性指标、交易对手信用风险。**

前一项提高损失吸收能力。两类缓冲分别应对平时留存与信贷周期。杠杆率限制低风险权重下的过度扩表，LCR 和 NSFR 处理不同期限的融资压力，交易对手规则补充衍生品敞口及 CVA 风险。

> 按本章的六类归纳，流动性指标虽有两个，仍归在同一项。

**English**

The book groups reforms into capital quality and minima, the conservation buffer, the countercyclical buffer, leverage limits, liquidity standards and counterparty credit risk. They strengthen loss absorption, retain earnings, address cycles, backstop low risk weights, test short and structural funding, and cover derivatives and CVA risk. LCR and NSFR form one category.

### 26.3　普通 VaR 与压力 VaR 的差别 / Current versus stressed VaR

题 / Q p. 583　书末 / Key p. 739

**保持当前组合和损失定义一致，主要更换校准样本。**

本章传统口径常用最近一至四年日数据。压力法寻找对当前组合不利、约 250 个交易日的历史区间，用那段风险因子变化重估同一批头寸。

> 不要把压力 VaR 当成提高置信度，也不要换成当年实际持仓。它衡量特定环境重现的后果。

**English**

Keep today’s positions, horizon and confidence level fixed. Traditional VaR in the chapter uses recent daily observations, often one to four years. Stressed VaR recalibrates to an adverse historical year of roughly 250 days for this portfolio. It changes the environment, without merely increasing the confidence level or using historical holdings.

### 26.4　增量风险资本如何计算 / How the IRC works

题 / Q p. 583　书末 / Key p. 739

**IRC 估计交易账簿信用敏感工具的一年 99.9% 损失分位，纳入违约与评级迁移。**

按压力下卖出或有效对冲所需时间设流动性期限。模拟评级变化和违约及相应损失，在各期限后按风险水平相近的资产重平衡，将全年损失排序取分位。

> 十日市场 VaR 难覆盖罕见跳变，早期两本账的资本差异还鼓励转移持仓。IRC 针对这两个问题。

**English**

Simulate defaults and migrations on credit-sensitive trading positions over one year. Set each liquidity horizon to stressed time to sell or hedge, rebalance to comparable risk at those horizons and take the 99.9% loss quantile. The charge addresses rare events missed by ten-day VaR and reduces incentives to move banking exposures into trading.

### 26.5　同为 AAA 的 ABS 与 ABS CDO / AAA ABS versus ABS CDO

题 / Q p. 583　书末 / Key p. 739

**1 亿美元 ABS 资本为 160 万美元，ABS CDO 为 320 万，后者多 160 万。**

表 26.1 的 AAA 至 AA− 档对普通证券化和再证券化分别直接规定 1.6%、3.2% 的资本率。本金分别乘两个百分比。

> 这些是资本率，不是待乘 8% 的风险权重。再证券化使底层共同损失和相关性估计更重要。

**English**

Table 26.1 directly charges 1.6% for the securitization and 3.2% for the resecuritization. On $100m these are $1.6m and $3.2m, a $1.6m difference. Do not multiply by 8% again. Resecuritization can amplify sensitivity to common defaults even at the same rating.

### 26.6　普通股一级资本要求增加多少 / Increase in common equity

题 / Q p. 583　书末 / Key p. 739

**按本章比较，从 2% 变为 7%，提高 5 个百分点，相对增加 250%，为原来的 3.5 倍。**

Basel III 的普通股一级资本最低比率为 4.5%，完整留存缓冲为 2.5%，合计 7%。在相同 RWA 下，7/2=3.5。资本定义也更严格。

> 7% 包含缓冲。跌入缓冲区通常触发分配限制，和跌破 4.5% 的最低要求应分开讨论。

**English**

On the chapter’s basis, 4.5% minimum CET1 plus the full 2.5% conservation buffer gives 7%, versus 2% previously. That is 5 percentage points, a 250% increase or 3.5 times the prior level. Eligibility is tighter as well. Entering the buffer and breaching the bare minimum are different events.

### 26.7　6% 的 CET1 能分多少红 / Payout at 6% CET1

题 / Q p. 583　书末 / Key p. 739

**(a) 最多分利润的 40%。(b) 逆周期缓冲为 2.5% 时，最多分 20%。**

无逆周期缓冲，表 26.2 的 6% 落在 5.75%–6.375% 档，至少留存 60%。加 2.5% 缓冲后，表 26.3 在 5.75%–7.00% 档要求留存 80%。用 100% 各减对应留存率。

> 题目默认没有其他占用分配额度的项目。这里的百分比分母是当期利润。

**English**

Without a countercyclical buffer, Table 26.2 places 6% in the 5.75–6.375% band, requiring 60% retention and allowing (a) 40% payout. With the 2.5% buffer, Table 26.3 puts it in the 5.75–7% band with 80% retention, allowing (b) 20%. These are shares of earnings assuming no competing distributions.

### 26.8　杠杆率与风险加权比率 / Leverage ratio versus risk-based ratios

题 / Q p. 583　书末 / Key p. 739

**杠杆率以一级资本除以调整后暴露总额，常规资本比率用相应资本除以 RWA。**

对于等额低权重和高权重资产，后者对 RWA 的影响往往更大。杠杆率口径不使用这些信用风险权重，第 570 页列四类暴露，包括表内资产、衍生品（重置成本加附加额）、证券融资交易（如回购）和表外项目（如贷款承诺）。

> 不要把监管杠杆率写成会计资产/权益。资本除以暴露时，比率越高通常表明资本缓冲越厚。

**English**

Divide Tier 1 capital by the regulatory exposure measure for the leverage ratio. Risk-based ratios divide the relevant capital tier by RWA. Equal-sized claims can have different risk weights yet similar leverage exposure. Page 570 counts on-balance-sheet exposures, derivatives at replacement cost plus add-on, securities financing transactions such as repos and off-balance-sheet items such as loan commitments. This regulatory ratio runs in the opposite direction to assets divided by equity.

### 26.9　LCR 和 NSFR 如何构造 / Constructing LCR and NSFR

题 / Q p. 583　书末 / Key p. 739

**LCR=合格优质流动性资产/未来 30 天压力净流出。NSFR=可用稳定资金 ASF/所需稳定资金 RSF。**

前者估计存款撤离、额度提用和可计入流入后的流动性需求。后者按资金稳定性赋 ASF 因子，按资产占用资金的期限和流动性赋 RSF 因子，分别求和再相除。

> 一个看短期变现能力，一个看一年期融资结构。用 100% 作为覆盖基准时，还要注意两者时间口径不同。

**English**

LCR compares high-quality liquid assets with net stressed cash outflows over 30 days, including withdrawals, facility draws and recognized inflows. NSFR sums funding times ASF factors and divides by assets and relevant exposures times RSF factors over a one-year perspective. A 100% coverage benchmark addresses different risks in the two calculations.

### 26.10　把一半批发存款换为稳定零售存款 / Replacing wholesale deposits

题 / Q p. 583　书末 / Key p. 739

**NSFR 从约 96.97% 升至 109.90%，约为书末的 110%。**

例 26.1 中批发存款 48，换出 24。按表 26.4，ASF 增加 24×(0.9−0.5)=9.6，由 72 变成 81.6。资产不变，RSF 仍为 74.25。81.6/74.25=1.09899。

> 这是替换存款，资产规模不变。第 26.14 题是新增资金并购买资产，做法不同。

**English**

Replace 24 of the original 48. The textbook ASF factor rises from 0.5 to 0.9 for that amount, adding 24×0.4=9.6 to 72. Assets are unchanged, so NSFR rises from 72/74.25=96.97% to 81.6/74.25=109.90%. A funding substitution leaves the denominator unchanged.

### 26.11　CVA 与 CVA 风险资本 / CVA versus CVA risk

题 / Q p. 583　书末 / Key p. 739

**CVA 是对手方可能违约导致的衍生品估值扣减。按第 574 页所述的 Basel III 框架，信用利差变化引起的 CVA 风险计入市场风险资本。**

简化地，逐期用折现因子×预期正敞口×损失率×该期违约概率求和。对手信用利差扩大，即使尚未违约，隐含违约风险也会增加，CVA 上升使估值下降。

> 区分今天已经计入价格的调整、未来重估的波动以及最终违约损失。本章重点为信用利差引起的 CVA 变化。

**English**

CVA deducts discounted expected counterparty default loss from a derivative’s clean value. In a simple independent model sum discounted positive expected exposure times LGD and incremental default probability. Wider spreads can raise CVA and cause a mark loss before default. In the Basel III treatment on p.574, exposure of CVA to changing credit spreads is a component of market risk capital. This charge is distinct from the valuation deduction already reflected in earnings.

### 26.12　CoCo 债券如何吸收损失 / Contingent convertibles

题 / Q p. 583　书末 / Key p. 739

**触发约定条件后，或转为普通股，或按条款减记本金。**

(a) 对银行，按本章转股型债券，触发前不增加普通股权益，较直接增发可避免扩大 ROE 的分母，维持较高的股本回报率。但付息仍会影响净利润。(b) 对监管者，资本薄弱时由投资者承担损失，转股可增加普通股缓冲，降低对外部救助的依赖。

> 第 26.3 节强调转股型。检查触发门槛、减记是否永久以及条款，转换本身不自动给银行带来新现金。

**English**

A specified capital or viability trigger can convert the instrument into common equity or write down principal. (a) Under the book’s debt-to-equity example, the bank avoids increasing the equity denominator of ROE before conversion. This can support ROE compared with immediate equity issuance, although coupons reduce net income. (b) Supervisors gain a private loss-absorption mechanism in distress. Check the exact trigger and write-down terms. Conversion changes the capital structure without automatically bringing in fresh cash.

### 26.13　Dodd–Frank 与其他制度的差异 / Dodd–Frank and other regimes

题 / Q p. 583　独立解答 / Further

**(a) 外部评级在监管中的作用不同。(b) 美国对自营交易的限制与英国零售业务隔离方式不同。**

依第 579–581 页的历史比较，美国要求监管规则减少对信用评级的法定依赖，巴塞尔标准法某些风险权重却参照外部评级。美国 Volcker 规则对适用机构的自营交易设禁限及例外，英国 Vickers 路线要求隔离零售银行业务，未全面禁止集团在隔离范围之外开展自营交易。

> 差异在监管手段。跨境集团需要按实体和业务判断适用要求。这里比较教材时期的制度设计。

**English**

For (a), US reform directed regulators to remove reliance on external ratings from rules, whereas parts of the Basel standardized approach use rating buckets. For (b), the US Volcker framework restricts proprietary trading with exceptions. The UK Vickers approach ring-fences retail operations and leaves room for proprietary trading elsewhere in the group. These are historical design differences in pp.579–581. Application depends on the entity and activity.

### 26.14　新增稳定存款并购入国债 / Raising deposits to buy Treasuries

题 / Q p. 584　独立解答 / Further

**(a) 按教材系数 NSFR=96.73%。(b) 达到 100% 需新增 2.88235 个题设单位，若要求严格超过，可取 2.89。**

表 26.4 得 ASF=25×0.90+15×0.80+44×0.50+4+3+9=72.5。表 26.5 得 RSF=3×0+5×0.05+4×0.50+18×0.65+60×0.85+10=74.95。

新增 x 投入相同的长期国债，解 72.5+0.90x=74.95+0.05x，即 x=2.45/0.85。

> 同时扩大两侧，不能只给分子加存款。假设批发资金按 50% 档，新增国债按 5% 档。这里沿用第六版表格。

**English**

Using Tables 26.4–5, ASF=25×0.90+15×0.80+44×0.50+4+3+9=72.5. RSF=0+5×0.05+4×0.50+18×0.65+60×0.85+10=74.95. Thus (a) NSFR=96.73%. For (b), buying the same long-dated sovereign securities gives 72.5+0.90x=74.95+0.05x at parity. Solve x=2.45/0.85=2.88235 balance-sheet units. Use 2.89 for a strict excess. Both sides grow.

## 27　交易账簿根本性审查 / Fundamental Review of the Trading Book

### 27.1　市场风险资本从 VaR 到 ES 的演进 / From VaR to ES

题 / Q p. 596　书末 / Key p. 740

**(a) Basel I 市场风险修订以近期 VaR 为主。(b) Basel II.5 加入压力 VaR 等。(c) FRTB 内部模型按流动性期限计压力 ES。**

早期内部模型用 99% 十日 VaR，可由一日值按 √10 放大，再按规则取资本。II.5 分别对近期与压力窗口算 99% 十日 VaR，两者都可用对应的一日 VaR 乘 √10，再合并两项资本，对相关产品另有 IRC 或 CRM。FRTB 对合格交易台使用 97.5% 压力 ES，风险因子按 10 至 120 天期限分组。

> 这是内部模型的主线。FRTB 还存在标准法和独立的违约风险资本，不能把 ES 当作全部资本。

**English**

Under (a) the Basel I market amendment, internal models used recent 99% ten-day VaR, allowing √10 scaling. (b) Basel II.5 adds a stressed 99% ten-day VaR charge to the current one. Both can use √10 times the respective one-day VaR. IRC or CRM may also apply. Under (c) FRTB qualifying desks use 97.5% stressed ES adjusted for 10–120 day liquidity horizons. Standardized treatment and default charges also matter. ES alone is not the full requirement.

### 27.2　推导正态分布的 97.5% ES / Normal 97.5% expected shortfall

题 / Q p. 596　书末 / Key p. 740

**ES=μ+2.33780σ≈μ+2.338σ。**

设损失 L=μ+σZ，Z 为标准正态，a=Φ⁻¹(0.975)=1.959964。上尾概率 0.025，条件均值为 μ+σ∫ₐ^∞ zφ(z)dz/0.025。由 φ′(z)=−zφ(z)，积分等于 φ(a)=0.058445。

> 1.96 是进入尾部的标准化门槛。2.338 是已经落入尾部后的平均距离。

**English**

For loss L=μ+σZ let a=Φ⁻¹(0.975)=1.959964. Conditional on Z>a, the mean is μ+σ times the integral of zφ(z) from a to infinity divided by 0.025. Because φ′(z)=−zφ(z), that integral is φ(a)=0.058445. Thus ES=μ+2.33780σ. The threshold coefficient 1.96 is smaller than the tail-mean coefficient.

### 27.3　重叠十日窗口为何不独立 / Overlapping ten-day windows

题 / Q p. 597　书末 / Key p. 740

**相邻窗口共享九天的行情，即便单日变化独立，十日变化也相关。**

设每日加性变化独立同分布、方差 v。两个相邻十日和的方差各为 10v，协方差来自共享的九项，等于 9v，相关系数为 0.9。

> 重叠增加名义样本量，无法产生同量独立信息。标准误和回测检验要考虑序列依赖。

**English**

Two adjacent sums share nine daily shocks. For independent additive changes with variance v, both sums have variance 10v and covariance 9v, giving correlation 0.9. Overlap provides more observed windows than independent information. Account for serial dependence when measuring estimation error.

### 27.4　ES 相比 VaR 的优势 / Advantages of ES

题 / Q p. 597　书末 / Key p. 740

**ES 反映穿越分位点后的平均损失，并满足次可加性。**

若两个组合 99% VaR 同为 100，极端 1% 内平均分别损失 120 和 600，VaR 无法显示差别，ES 可以。对可积损失，按分位积分定义的 ES 满足 ES(A+B)≤ES(A)+ES(B)。

> ES 更重视极端数据，也更易受样本稀少、异常值和尾部模型影响。

**English**

Portfolios with the same 99% VaR of 100 can average 120 and 600 in the worst 1%. ES reveals that difference. Quantile-integrated ES for integrable losses is subadditive, so ES(A+B)≤ES(A)+ES(B), unlike VaR in general. The extra tail information comes with sensitivity to sparse observations and model error.

### 27.5　FRTB 为什么严格划分账簿 / Why the book boundary matters

题 / Q p. 597　书末 / Key p. 740

**交易账簿通常包括为交易而持有、由交易台管理并逐日盯市的工具。银行账簿以收取本息、预期持有到期的贷款等为主。**

两个账簿的计量期限、违约处理和资本方法不同。若能随时改归属，机构会有动力把同一风险移到资本较低的一侧。FRTB 要求建立头寸时分类，后续改动受到严格限制。

> 交易意图、管理与可交易性和工具规则均需核实。仅凭形式或短期资本节约不足以支持迁移。

**English**

Positions held for trading are normally managed on desks and marked to market daily. The banking book typically includes loans intended to be held to maturity. Different horizons and default treatments can make the same economic risk attract different charges. FRTB assigns instruments at inception and tightly limits transfers so book selection cannot be driven by capital savings alone.

### 27.6　如何分别处理信用利差和违约跳跃 / Spread risk and jumps to default

题 / Q p. 597　书末 / Key p. 740

**利差风险纳入市场风险计量，突然违约另计违约风险资本。**

按 §27.3.3，内部模型把利差变化放入流动性调整的压力 ES，违约跳跃采用一年 99.9% VaR。标准法用利差敏感度、曲率等计价差风险，对违约风险另用敞口、规定 LGD 与违约权重。

> 信用恶化但尚未违约也可带来市值亏损。仅看最终违约率会漏掉这一渠道。

**English**

Under internal models, spread moves enter stressed liquidity-adjusted ES. Jump-to-default exposure has a separate one-year 99.9% VaR treatment in §27.3.3. Standardized treatment uses spread sensitivities and curvature plus a separate default charge using prescribed exposures, LGD and weights. A bond may lose market value well before an actual default.

### 27.7　四指数的流动性调整压力 ES / Stressed liquidity-adjusted ES for four indices

题 / Q p. 597　独立解答 / Further　· 口径核对 / Check

**以 250 个重叠窗口、精确 2.5% 尾部权重计算，级联 ES 约 2,419,910 美元。若只取最差六个完整情景，则约 2,449,897 美元。**

按表 12.1 美元持仓依次为 400、300、100、200 万。以 2020-04-30 为最后一个终点，向前取 250 个共同交易日终点，首个是 2019-03-28。每个终点用已折美元指数 rᵢₜ=Iᵢₜ/Iᵢ,ₜ₋₁₀−1，取负加权和为损失。

三次分别保留全部、CAC 与日经、仅 CAC 的冲击，每组先逐日求组合损失再降序排列。每组 ES=(前六大损失总和+0.25×第七大)/6.25，分别为 2,298,774、650,217、272,781 美元。

按式 (27.2)，期限差依次为 10、10、20 天，故 ES=√(ES₁²+ES₂²+2ES₃²)。

> 必须从压力期以前再取十个交易日作首批基期。三组尾部日期可以不同。第 258 页承认离散尾部处理有多种约定，应报告所选算法。

**English**

Use USD positions of $4m, $3m, $1m and $2m from Table 12.1. Take 250 window ends from 2019-03-28 through 2020-04-30 and include ten earlier common trading observations. Each loss is the negative dollar-weighted sum of Iₜ/Iₜ₋₁₀−1 on USD indices.

Form three separately sorted loss series for all indices, CAC plus Nikkei, and CAC alone. At 2.5% of 250, average the largest six plus one quarter of the seventh, dividing by 6.25. ES values are $2,298,774, $650,217 and $272,781. Horizon increments 10, 10 and 20 give √(ES₁²+ES₂²+2ES₃²)=$2,419,910. Using six whole tail observations instead gives $2,449,897. The tail dates need not coincide.

![27.7](figures/27.7.svg)

## 28　经济资本与 RAROC / Economic Capital and RAROC

### 28.1　经济资本与监管资本 / Economic and regulatory capital

题 / Q p. 614　书末 / Key p. 740

**经济资本是机构按自身风险容忍度估算的损失缓冲，监管资本要求是按监管规则必须满足的资本约束。**

按第 600–601 页常用口径，经济资本=给定期限和置信度的损失分位−预期损失。监管计算则规定合格资本、风险权重或模型参数、最低比率等。

> 一个可用于业务配置，一个用于检验合规。口径不同，大小没有固定顺序，实际资源安排需兼顾两者。

**English**

Economic capital is the firm’s internal loss buffer, often the selected loss quantile minus expected loss. Regulatory requirements follow supervisory rules for eligible resources, weights, models and minimum ratios. Internal allocation and compliance are distinct decisions. Neither measure must always exceed the other.

### 28.2　AA 机构如何选择置信度 / Confidence for an AA target

题 / Q p. 614　书末 / Key p. 740

**以目标评级对应的一年违约概率 p 为基准，置信度约取 1−p。**

若希望因意外损失耗尽资本的年概率与 AA 违约概率约 0.02% 匹配，可取一年 99.98% 分位。再从损失分位扣除已通过定价或准备覆盖的预期损失。

> 0.02% 是本章示例。实际选取取决于目标评级、样本、期限与风险偏好，并非 AA 的固定常数。

**English**

Match the one-year capital exhaustion probability to the target rating’s one-year default probability p. If p=0.02% as illustrated, use confidence 1−p=99.98% and deduct covered expected losses from that quantile. The illustrative PD depends on the rating history and horizon, rather than being a universal AA constant.

### 28.3　业务风险包括什么 / Business risk

题 / Q p. 614　书末 / Key p. 740

**本章重点是战略风险与声誉风险，以及由此产生的收入和成本不确定性。**

错误进入新市场会使投资不能收回，失去客户信任会造成业务流失和获客成本上升。它们可能在没有显著交易头寸或借款人违约时压低利润。

> 同一事件中，直接诉讼赔款可能记操作损失，未来客户流失另作业务情景。不要重复计量。

**English**

Strategy and reputation are central. Failed market entry can strand investment, while lost trust reduces revenue and raises acquisition costs. Either can depress profits without a trading loss or borrower default. Attribute direct litigation costs and future franchise effects separately to avoid counting one loss twice.

### 28.4　内部经济资本模型能改哪些假设 / Where internal models differ

题 / Q p. 614　书末 / Key p. 740

**市场风险可复用重估引擎，信用风险可重设依赖结构，操作风险可采用本行频数、严重度和情景。**

经济资本通常统一为一年和同一置信度。监管市场风险有特定期限与尾部规则。内部信用模型可显式反映行业集中和评级迁移，监管 IRB 规定相关函数。第 603 页说操作风险可沿用监管 SMA，以 BI 与损失记录计算，也可另建频数、严重度模型估计完整损失分布。

> 书末说模型大体相似，指风险来源和部分工具可共用。各类监管终值不能未经转换就当作经济资本。

**English**

Economic capital generally aligns risks to a common year and confidence level. Reuse market repricing tools but change horizons and tails. Internal credit models can select sector dependence and migration dynamics beyond prescribed IRB correlations. For operational risk, the bank may reuse the supervisory SMA with indicator and loss-history inputs or model frequency and severity to obtain the full distribution (p.603). Shared analytics do not make final capital numbers interchangeable.

### 28.5　对数正态信用损失的经济资本 / Lognormal credit capital

题 / Q p. 614　书末 / Key p. 740　· 口径核对 / Check

**按精确分位约 1,503,331 美元。书末报约 1,505,000 美元，中间列式的算术与舍入并不一致。**

ln L∼N(0.5,4²)，z=Φ⁻¹(0.9997)=3.431614。VaR=exp(0.5+4z)=1,508,245.50。E[L]=exp(0.5+4²/2)=4,914.77。二者之差 1,503,330.73。

> 对数均值 0.5 不能直接当损失均值。书末写 0.5+4×3.43=14.23，按所列数字应为 14.22。若保留完整 z，对数分位为 14.22646，保留两位才是 14.23。应先取指数，最后统一舍入。

**English**

For ln L normal with mean 0.5 and SD 4, z=Φ⁻¹(0.9997)=3.431614. The quantile is exp(0.5+4z)=$1,508,245.50. Mean loss is exp(0.5+4²/2)=$4,914.77. Economic capital is $1,503,330.73. The key reports about $1.505m. Its printed 0.5+4×3.43 actually equals 14.22. Using the full z gives 14.22646, which rounds to 14.23. Exponentiate the unrounded value before deducting the mean.

### 28.6　两个业务部门的资本聚合 / Aggregating two business units

题 / Q p. 614　书末 / Key p. 741

**部门 1 为 96.85，部门 2 为 63.87，合并为 124.66。**

按表 28.3 用 K²=Σkᵢ²+2Σᵢ<ⱼρᵢⱼkᵢkⱼ。部门 1 平方为 20²+40²+70²+2(0.5×20×40+0.2×20×70+0.2×40×70)=9380。部门 2 对 (40,30,10) 同算得 4080。

跨部门项 H=0.4×20×40+0.6×40×30=1040。K=√(9380+4080+2×1040)=√15540。

> 独立计算的资本之和约 160.73，合并节约约 36.07。相关项乘二，因为协方差矩阵关于主对角线对称。

**English**

Use squared capital equal to the sum of squares plus twice each correlation-weighted pair. Unit 1 gives 20²+40²+70²+2(0.5×20×40+0.2×20×70+0.2×40×70)=9380. Unit 2 with (40,30,10) gives 4080. Standalones are 96.85 and 63.87. Cross term H=0.4×20×40+0.6×40×30=1040. Total √(9380+4080+2H)=124.66, saving about 36.07 relative to adding standalones.

### 28.7　剔除增量分配与 Euler 分配 / Removal versus Euler allocation

题 / Q p. 615　书末 / Key p. 741

**剔除增量为 60.785 和 27.809，按比例分配为 85.53 与 39.13。Euler 精确分配则为 83.59 与 41.07。**

设 K(x,y)=√(9380x²+4080y²+2080xy)，基准 K=124.6595。移除部门 1、2 的差额分别为 K−√4080、K−√9380，占两差额之和约 68.61%、31.39%。

依次把 x 或 y 从 1 改成 1.005，资本增加 0.41818、0.20560。各除 0.005 后相加约 124.76。解析偏导分别是 (9380+1040)/K、(4080+1040)/K，和恰为 K。

> 整块删除衡量离散增量，导数衡量边际贡献。有限步长只有近似，Euler 恒等式用精确导数。

**English**

Set K(x,y)=√(9380x²+4080y²+2080xy). At (1,1), K=124.6595. Removing units gives K−√4080=60.785 and K−√9380=27.809. Normalizing these effects gives 68.61% and 31.39%, or 85.53 and 39.13.

A separate 0.5% bump to each unit adds 0.41818 and 0.20560. Dividing their sum by 0.005 gives about 124.76. Exact Euler terms are 10420/K=83.59 and 5120/K=41.07. They sum to K exactly. Finite differences are approximate and removal is a different allocation rule.

### 28.8　资管扩张的税前 RAROC / Pre-tax RAROC on an expansion

题 / Q p. 615　书末 / Key p. 741

**约 18.42%。**

单位百万美元。预期利润=手续费 12−管理成本 3−预期操作损失 2=7。经济资本=损失分位 40−预期损失 2=38。税前 RAROC=7/38。

> 预期损失在分子中是成本，在分母中用于分离意外损失。若集团认可额外分散效应，分配资本可能低于 38。

**English**

In USD millions expected profit is 12−3−2=7. Economic capital is 40−2=38. Pre-tax RAROC is 7/38=18.42%. Expected loss is an operating cost in the numerator and is removed from the tail loss to isolate unexpected loss in the denominator. Diversification may reduce allocated capital.

### 28.9　RAROC 的事前和事后用途 / Two uses of RAROC

题 / Q p. 615　书末 / Key p. 741

**事前支持定价和资本配置，事后衡量实际绩效。**

事前用估计利润除以拟占用的经济资本，与门槛收益率和其他业务机会比较。事后用实际风险调整收益与期间匹配的资本比较，分析偏差来自收入、损失还是资本上升。

> 两种用途都需一致的税前税后和资本分摊口径。单年没有尾部损失并不说明业务安全。

**English**

Ex ante, divide projected risk-adjusted profit by capital required to price business and compare projects with a hurdle rate. Ex post, compare realized profit with matched allocated capital and attribute deviations to income, loss or capital use. Use consistent tax and allocation conventions. One benign year says little about tail risk.

### 28.10　监管市场资本与正自相关经济资本 / Regulatory and autocorrelated economic capital

题 / Q p. 615　独立解答 / Further

**(a) 按传统十日 99% VaR 乘 4，约 147.13 百万美元。(b) 按 252 日且一阶自相关 0.05，约 257.81 百万美元。**

假定日均损益为零。(a) 基本监管口径 K=4×2.32635×5√10。(b) 沿用式 (11.5)，第 k 阶相关系数为 0.05^k。年方差倍数 A=252+2Σₖ₌₁²⁵¹(252−k)0.05^k=278.4155。K=3.090232×5√A。

> 这里只在 (b) 使用题给自相关，且没有压力数据用于另算 Basel II.5。仅给相邻相关并不能唯一决定全部滞后，需明示 AR(1) 假设。

**English**

Assume zero mean and USD millions. For (a) the traditional basic charge is 4×2.32635×5√10=147.13. For (b) follow (11.5) and assume correlation 0.05^k at lag k. The annual variance factor is 252+2Σₖ₌₁²⁵¹(252−k)0.05^k=278.4155. Thus capital is 3.090232×5√278.4155=257.81. Lag one alone does not identify all autocorrelations. The first calculation uses the stated conventional multiplier without a separate stress charge.

### 28.11　六项风险如何合并并分配资本 / Six risks and capital allocation

题 / Q p. 615　独立解答 / Further　· 口径核对 / Check

**总资本 97.673。按 Euler 贡献分为 45.151 和 52.522，若按剔除增量比例则为 44.786 和 52.887。**

部门平方 U=10²+30²+50²+2×0.3×10×30=3680，V=50²+30²+10²+2×0.3×50×30=4400。跨部 H=0.2×10×50+0.7×30×30=730。总 K=√(U+V+2H)=√9540。

Euler 分别取 (U+H)/K 和 (V+H)/K。按整部剔除则取 K−√V=31.340、K−√U=37.010，再按二者比例分摊 K。

> 题面未指定分摊法，本章两种方法都列出。两列各自之和必须等于总资本。

**English**

Unit squares are U=10²+30²+50²+2×0.3×10×30=3680 and V=50²+30²+10²+2×0.3×50×30=4400. Cross term H=0.2×10×50+0.7×30×30=730. Thus K=√(U+V+2H)=√9540=97.673. Euler gives (U+H)/K=45.151 and (V+H)/K=52.522. Alternatively normalize removal effects K−√V=31.340 and K−√U=37.010 to allocate 44.786 and 52.887. The problem leaves the rule open.

### 28.12　两个地区放贷的总 RAROC / Regional lending RAROC

题 / Q p. 615　独立解答 / Further　· 口径核对 / Check

**不计资本自身利息约 22.72%。若沿用例 28.5 的 2% 资本收益备选口径，约 24.72%。**

令 A、B 本金为 300、100。每 100 净赚 2.5−1−0.7=0.8，总利润 3.2。各自经济资本率 5%−1%=4%，即 12 与 4。相关性 0.4 下 K=√(12²+4²+2×0.4×12×4)=√198.4=14.085。

RAROC=3.2/14.085。计入资本利息时分子改为 3.2+0.02K。

> 两地分别都是 20%，合并回报率因风险分散而升高。直接按贷款余额加权平均会遗漏分母的变化。

**English**

Set regional loans to 300 and 100. Net profit per 100 is 2.5−1−0.7=0.8, so total profit is 3.2. Capital rates of 5%−1%=4% imply 12 and 4. Combining at correlation 0.4 gives √(12²+4²+2×0.4×12×4)=14.085. RAROC=3.2/14.085=22.72%. Adding Example 28.5’s optional 2% return on capital raises it to 24.72%. Diversification changes the denominator.

### 28.13　用日波动率比较两类资本 / Capital in daily SD units

题 / Q p. 616　独立解答 / Further　· 口径核对 / Check

**(a) 基本监管资本≈22.07σ。(b) 一年经济资本≈54.48σ，约为前者的 2.47 倍。**

独立正态、零均值下，T 日标准差是 σ√T。代入 3×2.32635√10 和 3.43161√252。若真实分布肥尾，十日分布通常比一年聚合分布保留更多非正态性，重估十日分位可能使差距缩小。

若只固定旧监管公式而重估真实年尾，或存在稀有共同跳跃，差距反可扩大。正自相关令年方差含正协方差项，若监管仍按 √10，经济资本相对提高。

> 仅说“肥尾”无法决定两个不同期限、不同概率分位数的相对变化。若两边都纳入正的衰减自相关，长窗口的相对放大通常更大。

**English**

For independent zero-mean normal P&L, (a) 3×2.32635√10 σ=22.07σ and (b) 3.43161√252 σ=54.48σ. Economic capital is about 2.47 times the basic charge. With independent finite-variance fat tails, short-horizon nonnormality often persists more strongly. Remeasuring ten-day VaR may then narrow the gap.

There is no universal ordering based on tail thickness alone. Rare jumps or holding the regulatory formula fixed while revising annual tails can widen it. Positive serial covariance increases annual variance and generally widens the gap if the regulatory √10 rule is unchanged.

## 29　金融创新 / Financial Innovation

### 29.1　去中介化与再中介化 / Disintermediation and reintermediation

题 / Q p. 640　书末 / Key p. 741

**去中介化是交易双方绕过原有中介直接成交。再中介化是新机构接手其中仍有价值的部分职能。**

传统模式中，存款人对银行有债权，银行对借款人有债权。若出资人直接对借款人放贷，贷款这一步去掉了银行。资金双方仍面临寻找对手方、核实身份、评估信用、收付款及催收等问题，线上平台靠提供这些服务收费，遂形成再中介化。

> 判断中介作用时，先画出谁欠谁钱，再看违约损失落到谁身上。平台可以负责撮合和催收，同时让出资人承担信用风险。

**English**

Disintermediation lets parties deal directly. A depositor who lends directly to a borrower replaces two claims through a bank with one loan. Reintermediation occurs when a new platform provides matching, identity checks, scoring, payments or collections for a fee. Trace the legal claims and the credit exposure separately. A platform can service a loan while its investor bears the default loss.

### 29.2　机器学习与分布式账本 / Machine learning and distributed ledgers

题 / Q p. 640　书末 / Key p. 741

**（a）机器学习是人工智能的分支，算法从数据中学习预测或决策规律，无需人工逐条编写决策规则。（b）分布式账本技术使多个节点根据共同规则维护和同步交易记录。**

（a）以贷款为例，先给算法一批借款人的申请资料及后来是否违约的标签。模型拟合二者关系，再为新申请估计违约概率。人仍要选数据、目标和评价方法。

（b）几个机构各自保存账本副本，按约定验证并确认新增记录，随后同步状态。区块链是其中一种实现。

> 前者用于推断未知结果，后者用于让各方对已有记录形成一致认识。账本一致并不保证录入的线下事实真实。

**English**

(a) Machine learning is a branch of AI in which algorithms fit patterns from data without explicit programming of every decision rule. For example a model learns how application features relate to subsequent defaults and estimates risk on new applicants. People still choose the data and the objective. (b) Distributed ledger technology lets multiple nodes validate updates under common rules and synchronize their copies of a record. Blockchain is one implementation. Agreement on recorded entries cannot by itself establish the truth of outside inputs.

### 29.3　生物特征怎样用于授权 / Biometric authorization

题 / Q p. 640　书末 / Key p. 741

**银行可用指纹、面部、虹膜或视网膜、声纹乃至心跳特征核验身份，再据此决定是否允许操作。**

注册时从采集样本提取特征并保存模板。登录或付款时采集新样本，计算与模板的匹配程度。若超过阈值且满足其他条件，系统接受该身份，再根据账户权限和交易限额决定是否放行。

> 阈值提高通常能减少冒名通过，却会增加本人被拒的机会。指纹匹配只能说明身份相符的可能性较高，还要确认本人授权的是哪笔交易。

**English**

Fingerprint, facial, iris or retinal, voice and heartbeat characteristics can support identity checks. At enrollment the system creates a template. A fresh sample is matched against it, then account permissions and transaction limits determine what is allowed. A stricter threshold typically reduces false acceptance while increasing false rejection. Identity matching alone cannot establish consent to a specific payment.

### 29.4　央行为什么考虑数字货币 / Why issue central bank digital money?

题 / Q p. 640　书末 / Key p. 741

**央行可能希望更直接地调节货币供给、改善通胀管理，同时提高支付效率并扩大金融服务覆盖。央行数字货币本身仍可属于法定货币。**

沿用本章设想，若公众在央行持有数字账户，央行在获得相应授权时可直接增加公众余额，减少货币投放的中间环节。数字结算还可能降低小额支付成本，让没有商业银行账户的人也能持有央行货币。

> 数字化改变了货币载体和传导渠道。物价反应仍取决于公众如何支出及银行如何放贷。若外币更易使用，货币替代还可能削弱本国央行的影响力。

**English**

A central bank might seek more direct control of money supply and inflation, cheaper payments and wider access. In the chapter’s hypothetical direct-account system, authorized credits to household balances could distribute central bank money quickly. Digital central bank money can still be fiat. Inflation depends on spending and credit responses, and easier access to foreign currency could weaken domestic policy transmission.

### 29.5　P2P 借贷与股权众筹 / P2P loans and equity crowdfunding

题 / Q p. 640　书末 / Key p. 741

**P2P 由投资者经平台借钱给借款人，形成债权。股权众筹让多人在线认购创业企业股份，共担股权风险。**

P2P 平台核验资料、分级定价并处理还款，出资人可把钱分散到多笔贷款。假设存款利率 2%、银行放贷利率 5%，双方若直接按 4% 成交，出资人毛收益率多 2 个百分点，借款人少付 1 个百分点，尚需扣除费用和坏账。

股权众筹中，企业披露项目和融资条件，投资者认购后靠分红、转让或退出获取回报，没有固定还本计划。

> 前者主要看违约和回收，后者还要看公司估值、稀释和退出机会。互联网降低了撮合成本，但无法保证流动性或回报。

**English**

In P2P lending a platform verifies borrowers, scores risk, matches lenders and processes repayments. Suppose a bank pays depositors 2% and charges borrowers 5%. A direct loan at 4% would improve the lender’s rate by two points and reduce the borrower’s rate by one before fees and defaults. Equity crowdfunding pools online subscriptions for shares in a start-up. Investors rely on dividends or an exit and face dilution and illiquidity. They have no scheduled principal repayment.

### 29.6　为什么监管可能保护在位银行 / How regulation can favor incumbents

题 / Q p. 640　书末 / Key p. 741

**监管带来的准入门槛会减慢新竞争者进入的速度，也可能让银行成为金融科技公司的合作方。**

假设某项业务需要许可、持续的客户核验、报告系统和风险控制。初创企业尚无大规模收入时就要承担这些固定成本。老银行已有合规团队和系统，可把成本分摊到众多客户。初创企业因此可能选择提供前端技术，由银行承接受监管的金融服务。

> 这项优势有条件。监管也会增加银行自身成本，开放银行等规则还可能降低竞争者获取客户信息的门槛。银行仍须管理合作方风险。

**English**

Licensing, customer checks, reporting systems and controls create fixed costs before a start-up has scale. Banks can spread existing compliance capacity across many customers. A technology firm may therefore provide the interface while a licensed institution supplies the regulated service. Banks gain a potential partner, though compliance still costs money, open banking can encourage competition and outsourced services need oversight.

### 29.7　人人都买指数基金会怎样 / Can indexing alone discover prices?

题 / Q p. 640　书末 / Key p. 742

**若所有交易者都只机械复制指数，基于基本面的价格发现会失去动力。同意这个极端假设下的判断。**

例如某公司盈利前景突然恶化。主动投资者下调估值并卖出，边际成交价才会反映新信息。市值加权基金按市场给出的相对价格持仓，股价下跌本身已使权重下降，无须基金经理独立估值并主动卖出。

> 有成交价不等于价格含有新信息。只要仍有人研究个股并交易，就可能形成价格发现。错价若扩大到足以覆盖研究成本，又会吸引主动资金进入。

**English**

Under the extreme assumption that all traders mechanically track an index, fundamental price discovery breaks down. If earnings prospects deteriorate, informed sellers normally drive the price lower. A capitalization-weighted tracker automatically holds a smaller weight once the price falls and need not value the news independently. Trades may still occur. In practice marginal informed traders can move prices, and larger mispricing can reward active research.

### 29.8　监管科技的用途 / RegTech applications

题 / Q p. 640　书末 / Key p. 742

**监管科技（RegTech）用技术帮助机构识别、落实和监测合规要求，典型用途包括自动报送、实时筛查和法规检索。**

报送系统把交易数据按统一口径汇总、校验并传给监管者。筛查系统把客户和付款信息与制裁名单及异常交易规则比对，把疑似命中转交复核。法规资料库按国家、产品及业务线筛选规则，并标记变更影响。

> 可追溯性很重要。若某笔付款被拦截，银行应能还原当时的数据、适用的名单版本、命中原因和人工处置结果。

**English**

RegTech uses technology to manage compliance. Reporting tools aggregate, validate and transmit data to supervisors. Screening systems flag customers and payments against sanctions lists or unusual-activity rules for review. Searchable rule libraries map changes by jurisdiction, product and activity. Retaining inputs, rule versions and review decisions lets the bank explain why a payment was flagged.

### 29.9　银行从 IBM 与柯达学什么 / Lessons from IBM and Kodak

题 / Q p. 640　书末 / Key p. 742

**银行应像书中 IBM 案例那样，随客户需求调整业务模式、人才和激励机制，即使新业务会蚕食旧收入。**

IBM 意识到单靠大型机销售难以持续，转向包括服务在内的新收入来源，并调整组织文化。柯达早已开发数码相机，却低估了电子存储和分享对冲印需求的冲击。

银行若只把柜台表单搬到手机上，仍按网点销量考核，便可能错过用户希望即时完成支付、借款和理财的变化。可通过自研、收购或合作重做流程并改变考核。

> 衡量转型时可同时跟踪客户完成业务的时间、留存率、单位成本和欺诈损失。新渠道上线只是第一步，还要验证服务和风险控制是否改善。

**English**

IBM recognized the limits of mainframe sales and changed its culture and revenue mix, including services. Kodak had digital technology but underestimated how electronic storage and sharing would displace printing. Banks can rebuild payment and credit processes in-house or through acquisitions and partnerships, even at the cost of branch revenue. Align staff incentives with customer outcomes and track completion time, retention, unit cost and fraud losses.

### 29.10　机器学习如何改变授信，依赖它有什么风险 / How machine learning changes lending

题 / Q p. 640　独立解答 / Further

**模型可自动筛选申请、预测违约并辅助定价和限额。主要风险包括复制旧偏见、样本选择偏差、过拟合、环境变化和决策难以解释。**

① 本章区分两种训练目标。用历史批准和拒绝记录训练，模型会模仿信贷员。用还款结果训练，则可根据申请时可得的收入、负债和还款记录估计未来一年违约概率 PD。银行将 PD 与违约损失率 LGD、违约敞口 EAD 结合，估算预期损失，再考虑资金成本、资本占用和政策约束。例如 PD 为 2%、LGD 为 40%、EAD 为 10 万元，预期损失为 800 元。

② 旧审批可能有偏见，特征选择和审批阈值也会引入偏差。被拒者通常没有本行还款标签，在已放款客户上拟合良好未必适用于全部申请人。模型还可能记住样本噪声或误用审批后信息，经济衰退时历史关系也会失效。

③ 用后续时期独立验证，按客群检查预测违约率与实际违约率以及误拒差异，做衰退压力测试并监控上线后的漂移。保留解释、申诉、人工复核和必要时停用模型的渠道。

> 对历史审批结果预测很准，只能证明模型学会了原政策。要检验风险识别能力，必须看真实还款表现，并说明哪些人群缺少结果数据。

**English**

There are two targets. Training on historical approvals imitates officers. Training on repayment outcomes uses application-time features to estimate default probability, potentially improving speed, consistency and risk ranking. For PD 2%, LGD 40% and exposure 100,000, expected loss is 800. Pricing and limits must also reflect funding, capital and policy.

Old decisions, proxy features and chosen cutoffs can encode bias. Rejected applicants usually lack observed loan outcomes. Overfitting, data leakage, recessions and opaque explanations create additional risks. Validate on later periods, compare predicted with realized defaults and examine errors by group. Stress downturns, monitor drift and provide explanations, human review and a fallback. Matching past approvals alone proves little about credit performance.

### 29.11　沿着客户需求重新定义银行 / What business are banks in?

题 / Q p. 640　独立解答 / Further

**一种可辩护的定义是，银行帮助客户安全保管和转移价值、跨期安排资金，并识别、承担或转移金融风险。**

家庭把工资存入账户，需要安全与随时可付。买房借款则把未来收入的一部分变为今天可用的购买力。企业付供应商、周转融资、锁定外汇成本，分别需要结算、流动性与风险管理。银行通过身份核验、信用筛选、持续监控以及自身的流动性和资本支持这些承诺。

> 检验定义的方法是设想网点、实体卡或单独的银行应用消失。上述需求仍然存在。客户入口可能归平台，银行仍可选择提供受信任的账户、结算、授信和风险管理服务，并评估各项业务消耗的资本。

**English**

A defensible definition is helping people and firms store and transfer value, move purchasing power across time and manage financial risk. A salary account provides safekeeping and payments. A mortgage brings future earnings forward. A company may need settlement, working capital and an FX hedge. Banks support these promises with verification, credit assessment, monitoring, liquidity and capital. If branches and cards vanished, the needs would remain. Even with a third-party interface, banks could provide accounts, settlement, underwriting and risk management.
