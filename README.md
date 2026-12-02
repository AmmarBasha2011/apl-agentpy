# مكتبة agentpy للغة APL

نمذجة قائمة على الوكلاء. كلمات عربية للغة APL تلف حزمة Python الحقيقية `agentpy`.

## التثبيت

```
عمار مكتبة تحميل agentpy
```

أو من داخل مشروعك:

```apl
استورد agentpy
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `agentpy`، فلازم تكون متسطبة:

```
pip install agentpy
```

## الكلمات اللي بتضيفها

**116 عنصراً عربياً** (الدوال: 116، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `أجنت_باي_اجينت_اجينت` | `agentpy.agent.Agent` | دالة |
| `أجنت_باي_تولس_اتر_قاموس` | `agentpy.tools.AttrDict` | دالة |
| `أجنت_باي_تولس_اجينتبي_خطأ` | `agentpy.tools.AgentpyError` | دالة |
| `أجنت_باي_تولس_بارام_توبليس_إلى_ساليب` | `agentpy.tools.param_tuples_to_salib` | دالة |
| `أجنت_باي_تولس_قائمة_قاموس` | `agentpy.tools.ListDict` | دالة |
| `أجنت_باي_تولس_قائمة_قاموس_ألحق` | `agentpy.tools.ListDict.append` | دالة |
| `أجنت_باي_تولس_قائمة_قاموس_احذف` | `agentpy.tools.ListDict.remove` | دالة |
| `أجنت_باي_تولس_قائمة_قاموس_اسحب` | `agentpy.tools.ListDict.pop` | دالة |
| `أجنت_باي_تولس_قائمة_قاموس_ريبلاك` | `agentpy.tools.ListDict.replace` | دالة |
| `أجنت_باي_تولس_قائمة_قاموس_مدّد` | `agentpy.tools.ListDict.extend` | دالة |
| `أجنت_باي_تولس_ماك_قائمة` | `agentpy.tools.make_list` | دالة |
| `أجنت_باي_تولس_ماك_لاشيء` | `agentpy.tools.make_none` | دالة |
| `أجنت_باي_تولس_ماك_ماتريكس` | `agentpy.tools.make_matrix` | دالة |
| `أجنت_باي_تولس_معلومات_نص` | `agentpy.tools.InfoStr` | دالة |
| `أجنت_باي_جريد_جريد` | `agentpy.grid.Grid` | دالة |
| `أجنت_باي_جريد_جريد_أضف_اجينتس` | `agentpy.grid.Grid.add_agents` | دالة |
| `أجنت_باي_جريد_جريد_أضف_فيلد` | `agentpy.grid.Grid.add_field` | دالة |
| `أجنت_باي_جريد_جريد_ابلي` | `agentpy.grid.Grid.apply` | دالة |
| `أجنت_باي_جريد_جريد_اتر_جريد` | `agentpy.grid.Grid.attr_grid` | دالة |
| `أجنت_باي_جريد_جريد_احذف_اجينتس` | `agentpy.grid.Grid.remove_agents` | دالة |
| `أجنت_باي_جريد_جريد_تكرار` | `agentpy.grid.GridIter` | دالة |
| `أجنت_باي_جريد_جريد_ديل_فيلد` | `agentpy.grid.Grid.del_field` | دالة |
| `أجنت_باي_جريد_جريد_موف_إلى` | `agentpy.grid.Grid.move_to` | دالة |
| `أجنت_باي_جريد_جريد_موف_حسب` | `agentpy.grid.Grid.move_by` | دالة |
| `أجنت_باي_جريد_جريد_نيغبورس` | `agentpy.grid.Grid.neighbors` | دالة |
| `أجنت_باي_داتاديكت_بيانات_قاموس` | `agentpy.datadict.DataDict` | دالة |
| `أجنت_باي_داتاديكت_بيانات_قاموس_ارانج` | `agentpy.datadict.DataDict.arrange` | دالة |
| `أجنت_باي_داتاديكت_بيانات_قاموس_ارانج_ريبورتيرس` | `agentpy.datadict.DataDict.arrange_reporters` | دالة |
| `أجنت_باي_داتاديكت_بيانات_قاموس_ارانج_فاريابليس` | `agentpy.datadict.DataDict.arrange_variables` | دالة |
| `أجنت_باي_داتاديكت_بيانات_قاموس_حمّل` | `agentpy.datadict.DataDict.load` | دالة |
| `أجنت_باي_داتاديكت_بيانات_قاموس_ساف` | `agentpy.datadict.DataDict.save` | دالة |
| `أجنت_باي_داتاديكت_بيانات_قاموس_كالك_سوبول` | `agentpy.datadict.DataDict.calc_sobol` | دالة |
| `أجنت_باي_داتاديكت_نب_ينكودير` | `agentpy.datadict.NpEncoder` | دالة |
| `أجنت_باي_داتاديكت_نب_ينكودير_افتراضي` | `agentpy.datadict.NpEncoder.default` | دالة |
| `أجنت_باي_سباك_سباك` | `agentpy.space.Space` | دالة |
| `أجنت_باي_سباك_سباك_أضف_اجينتس` | `agentpy.space.Space.add_agents` | دالة |
| `أجنت_باي_سباك_سباك_احذف_اجينتس` | `agentpy.space.Space.remove_agents` | دالة |
| `أجنت_باي_سباك_سباك_سيليكت` | `agentpy.space.Space.select` | دالة |
| `أجنت_باي_سباك_سباك_موف_إلى` | `agentpy.space.Space.move_to` | دالة |
| `أجنت_باي_سباك_سباك_موف_حسب` | `agentpy.space.Space.move_by` | دالة |
| `أجنت_باي_سباك_سباك_نيغبورس` | `agentpy.space.Space.neighbors` | دالة |
| `أجنت_باي_سيكوينسيس_اتر_تكرار` | `agentpy.sequences.AttrIter` | دالة |
| `أجنت_باي_سيكوينسيس_اجينت_D_قائمة` | `agentpy.sequences.AgentDList` | دالة |
| `أجنت_باي_سيكوينسيس_اجينت_D_قائمة_بوفير` | `agentpy.sequences.AgentDList.buffer` | دالة |
| `أجنت_باي_سيكوينسيس_اجينت_D_قائمة_تكرار` | `agentpy.sequences.AgentDListIter` | دالة |
| `أجنت_باي_سيكوينسيس_اجينت_D_قائمة_تكرار_بوفير` | `agentpy.sequences.AgentDListIter.buffer` | دالة |
| `أجنت_باي_سيكوينسيس_اجينت_D_قائمة_تكرار_شوفل` | `agentpy.sequences.AgentDListIter.shuffle` | دالة |
| `أجنت_باي_سيكوينسيس_اجينت_D_قائمة_رتّب` | `agentpy.sequences.AgentDList.sort` | دالة |
| `أجنت_باي_سيكوينسيس_اجينت_D_قائمة_سيليكت` | `agentpy.sequences.AgentDList.select` | دالة |
| `أجنت_باي_سيكوينسيس_اجينت_D_قائمة_شوفل` | `agentpy.sequences.AgentDList.shuffle` | دالة |
| `أجنت_باي_سيكوينسيس_اجينت_D_قائمة_عشوائي` | `agentpy.sequences.AgentDList.random` | دالة |
| `أجنت_باي_سيكوينسيس_اجينت_تسلسل` | `agentpy.sequences.AgentSequence` | دالة |
| `أجنت_باي_سيكوينسيس_اجينت_تكرار` | `agentpy.sequences.AgentIter` | دالة |
| `أجنت_باي_سيكوينسيس_اجينت_تكرار_إلى_دليست` | `agentpy.sequences.AgentIter.to_dlist` | دالة |
| `أجنت_باي_سيكوينسيس_اجينت_تكرار_إلى_قائمة` | `agentpy.sequences.AgentIter.to_list` | دالة |
| `أجنت_باي_سيكوينسيس_اجينت_ضبط` | `agentpy.sequences.AgentSet` | دالة |
| `أجنت_باي_سيكوينسيس_اجينت_قائمة` | `agentpy.sequences.AgentList` | دالة |
| `أجنت_باي_سيكوينسيس_اجينت_قائمة_رتّب` | `agentpy.sequences.AgentList.sort` | دالة |
| `أجنت_باي_سيكوينسيس_اجينت_قائمة_سيليكت` | `agentpy.sequences.AgentList.select` | دالة |
| `أجنت_باي_سيكوينسيس_اجينت_قائمة_شوفل` | `agentpy.sequences.AgentList.shuffle` | دالة |
| `أجنت_باي_سيكوينسيس_اجينت_قائمة_عشوائي` | `agentpy.sequences.AgentList.random` | دالة |
| `أجنت_باي_عينة_صحيح_مدى` | `agentpy.sample.IntRange` | دالة |
| `أجنت_باي_عينة_عينة` | `agentpy.sample.Sample` | دالة |
| `أجنت_باي_عينة_قيم` | `agentpy.sample.Values` | دالة |
| `أجنت_باي_عينة_مدى` | `agentpy.sample.Range` | دالة |
| `أجنت_باي_فيسواليزاتيون_انيمات` | `agentpy.visualization.animate` | دالة |
| `أجنت_باي_فيسواليزاتيون_جريدبلوت` | `agentpy.visualization.gridplot` | دالة |
| `أجنت_باي_موديل_موديل` | `agentpy.model.Model` | دالة |
| `أجنت_باي_موديل_موديل_إنشاء_اوتبوت` | `agentpy.model.Model.create_output` | دالة |
| `أجنت_باي_موديل_موديل_إيقاف` | `agentpy.model.Model.stop` | دالة |
| `أجنت_باي_موديل_موديل_اس_فونكتيون` | `agentpy.model.Model.as_function` | دالة |
| `أجنت_باي_موديل_موديل_حدّث` | `agentpy.model.Model.update` | دالة |
| `أجنت_باي_موديل_موديل_ريبورت` | `agentpy.model.Model.report` | دالة |
| `أجنت_باي_موديل_موديل_ستيب` | `agentpy.model.Model.step` | دالة |
| `أجنت_باي_موديل_موديل_سيتوب` | `agentpy.model.Model.setup` | دالة |
| `أجنت_باي_موديل_موديل_سيم_ريسيت` | `agentpy.model.Model.sim_reset` | دالة |
| `أجنت_باي_موديل_موديل_سيم_ستيب` | `agentpy.model.Model.sim_step` | دالة |
| `أجنت_باي_موديل_موديل_سيم_سيتوب` | `agentpy.model.Model.sim_setup` | دالة |
| `أجنت_باي_موديل_موديل_شغّل` | `agentpy.model.Model.run` | دالة |
| `أجنت_باي_موديل_موديل_ضبط_باراميتيرس` | `agentpy.model.Model.set_parameters` | دالة |
| `أجنت_باي_موديل_موديل_نهاية` | `agentpy.model.Model.end` | دالة |
| `أجنت_باي_نيتورك_اجينت_نود` | `agentpy.network.AgentNode` | دالة |
| `أجنت_باي_نيتورك_نيتورك` | `agentpy.network.Network` | دالة |
| `أجنت_باي_نيتورك_نيتورك_أضف_اجينتس` | `agentpy.network.Network.add_agents` | دالة |
| `أجنت_باي_نيتورك_نيتورك_أضف_نود` | `agentpy.network.Network.add_node` | دالة |
| `أجنت_باي_نيتورك_نيتورك_احذف_اجينتس` | `agentpy.network.Network.remove_agents` | دالة |
| `أجنت_باي_نيتورك_نيتورك_احذف_نود` | `agentpy.network.Network.remove_node` | دالة |
| `أجنت_باي_نيتورك_نيتورك_موف_إلى` | `agentpy.network.Network.move_to` | دالة |
| `أجنت_باي_نيتورك_نيتورك_نيغبورس` | `agentpy.network.Network.neighbors` | دالة |
| `أجنت_باي_وبجيكتس_سباتيال_ينفيرونمينت` | `agentpy.objects.SpatialEnvironment` | دالة |
| `أجنت_باي_وبجيكتس_سباتيال_ينفيرونمينت_ريكورد_بوسيتيونس` | `agentpy.objects.SpatialEnvironment.record_positions` | دالة |
| `أجنت_باي_وبجيكتس_وبجيكت` | `agentpy.objects.Object` | دالة |
| `أجنت_باي_وبجيكتس_وبجيكت_ريكورد` | `agentpy.objects.Object.record` | دالة |
| `أجنت_باي_وبجيكتس_وبجيكت_سيتوب` | `agentpy.objects.Object.setup` | دالة |
| `أجنت_باي_يكسامبليس_جيني` | `agentpy.examples.gini` | دالة |
| `أجنت_باي_يكسامبليس_سيجريجاتيون_اجينت` | `agentpy.examples.SegregationAgent` | دالة |
| `أجنت_باي_يكسامبليس_سيجريجاتيون_اجينت_جد_جديد_هوم` | `agentpy.examples.SegregationAgent.find_new_home` | دالة |
| `أجنت_باي_يكسامبليس_سيجريجاتيون_اجينت_حدّث_هابينيس` | `agentpy.examples.SegregationAgent.update_happiness` | دالة |
| `أجنت_باي_يكسامبليس_سيجريجاتيون_اجينت_سيتوب` | `agentpy.examples.SegregationAgent.setup` | دالة |
| `أجنت_باي_يكسامبليس_سيجريجاتيون_موديل` | `agentpy.examples.SegregationModel` | دالة |
| `أجنت_باي_يكسامبليس_سيجريجاتيون_موديل_جلب_سيجريجاتيون` | `agentpy.examples.SegregationModel.get_segregation` | دالة |
| `أجنت_باي_يكسامبليس_سيجريجاتيون_موديل_حدّث` | `agentpy.examples.SegregationModel.update` | دالة |
| `أجنت_باي_يكسامبليس_سيجريجاتيون_موديل_ستيب` | `agentpy.examples.SegregationModel.step` | دالة |
| `أجنت_باي_يكسامبليس_سيجريجاتيون_موديل_سيتوب` | `agentpy.examples.SegregationModel.setup` | دالة |
| `أجنت_باي_يكسامبليس_سيجريجاتيون_موديل_نهاية` | `agentpy.examples.SegregationModel.end` | دالة |
| `أجنت_باي_يكسامبليس_ويلث_اجينت` | `agentpy.examples.WealthAgent` | دالة |
| `أجنت_باي_يكسامبليس_ويلث_اجينت_سيتوب` | `agentpy.examples.WealthAgent.setup` | دالة |
| `أجنت_باي_يكسامبليس_ويلث_اجينت_ويلث_ترانسفير` | `agentpy.examples.WealthAgent.wealth_transfer` | دالة |
| `أجنت_باي_يكسامبليس_ويلث_موديل` | `agentpy.examples.WealthModel` | دالة |
| `أجنت_باي_يكسامبليس_ويلث_موديل_حدّث` | `agentpy.examples.WealthModel.update` | دالة |
| `أجنت_باي_يكسامبليس_ويلث_موديل_ستيب` | `agentpy.examples.WealthModel.step` | دالة |
| `أجنت_باي_يكسامبليس_ويلث_موديل_سيتوب` | `agentpy.examples.WealthModel.setup` | دالة |
| `أجنت_باي_يكسامبليس_ويلث_موديل_نهاية` | `agentpy.examples.WealthModel.end` | دالة |
| `أجنت_باي_يكسبيريمينت_يكسبيريمينت` | `agentpy.experiment.Experiment` | دالة |
| `أجنت_باي_يكسبيريمينت_يكسبيريمينت_شغّل` | `agentpy.experiment.Experiment.run` | دالة |
| `أجنت_باي_يكسبيريمينت_يكسبيريمينت_نهاية` | `agentpy.experiment.Experiment.end` | دالة |
