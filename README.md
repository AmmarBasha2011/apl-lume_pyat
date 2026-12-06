# مكتبة lume_pyat للغة APL

مكتبة lume_pyat للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `lume_pyat`.

## التثبيت

```
عمار مكتبة تحميل lume_pyat
```

أو من داخل مشروعك:

```apl
استورد lume_pyat
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `lume_pyat`، فلازم تكون متسطبة:

```
pip install lume-pyat
```

## الكلمات اللي بتضيفها

**30 عنصراً عربياً** (الدوال: 28، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `لوم_بيات_اكتيونس_بي_AT_اقرأ_فقط_سكالار_فاريابل` | `lume_pyat.actions.PyATReadOnlyScalarVariable` | دالة |
| `لوم_بيات_اكتيونس_بي_AT_لاتيك_سكالار_فاريابل` | `lume_pyat.actions.PyATLatticeScalarVariable` | دالة |
| `لوم_بيات_اكتيونس_بي_AT_لاتيك_سكالار_فاريابل_سنابشوت_تارجيتس` | `lume_pyat.actions.PyATLatticeScalarVariable.snapshot_targets` | دالة |
| `لوم_بيات_اكتيونس_بي_AT_وريتابل_سكالار_فاريابل` | `lume_pyat.actions.PyATWritableScalarVariable` | دالة |
| `لوم_بيات_اكتيونس_بي_AT_وريتابل_سكالار_فاريابل_سنابشوت_تارجيتس` | `lume_pyat.actions.PyATWritableScalarVariable.snapshot_targets` | دالة |
| `لوم_بيات_اكتيونس_يليمينت_بيندينج` | `lume_pyat.actions.ElementBinding` | دالة |
| `لوم_بيات_سولف_سولف_وربيت` | `lume_pyat.solve.solve_orbit` | دالة |
| `لوم_بيات_سولف_مونيتور_كسي` | `lume_pyat.solve.monitor_xy` | دالة |
| `لوم_بيات_سيمولاتور_بي_AT_سيمولاتور` | `lume_pyat.simulator.PyATSimulator` | دالة |
| `لوم_بيات_سيمولاتور_بي_AT_سيمولاتور_ريستور_سولوتيون` | `lume_pyat.simulator.PyATSimulator.restore_solution` | دالة |
| `لوم_بيات_سيمولاتور_بي_AT_سيمولاتور_سنابشوت_سولوتيون` | `lume_pyat.simulator.PyATSimulator.snapshot_solution` | دالة |
| `لوم_بيات_سيمولاتور_بي_AT_سيمولاتور_سولف` | `lume_pyat.simulator.PyATSimulator.solve` | دالة |
| `لوم_بيات_سيمولاتور_بي_AT_سيمولاتور_فريد_يليمينت_فهرس` | `lume_pyat.simulator.PyATSimulator.unique_element_index` | دالة |
| `لوم_بيات_سيمولاتور_بي_AT_سيمولاتور_يليمينت` | `lume_pyat.simulator.PyATSimulator.element` | دالة |
| `لوم_بيات_سيمولاتور_بي_AT_سيمولاتور_يليمينت_فهرس` | `lume_pyat.simulator.PyATSimulator.element_index` | دالة |
| `لوم_بيات_سيمولاتور_ريستور_يليمينت` | `lume_pyat.simulator.restore_element` | دالة |
| `لوم_بيات_سيمولاتور_سنابشوت_يليمينت` | `lume_pyat.simulator.snapshot_element` | دالة |
| `لوم_بيات_سيمولاتور_يليمينت_حالة` | `lume_pyat.simulator.ElementState` | دالة |
| `لوم_بيات_موديل_LUME_بي_AT_موديل` | `lume_pyat.model.LUMEPyATModel` | دالة |
| `لوم_بيات_موديل_LUME_بي_AT_موديل_ريجيستير_اكتيون_فاريابل` | `lume_pyat.model.LUMEPyATModel.register_action_variable` | دالة |
| `لوم_بيات_موديل_LUME_بي_AT_موديل_ريسيت` | `lume_pyat.model.LUMEPyATModel.reset` | دالة |
| `لوم_بيات_موديل_LUME_بي_AT_موديل_ونريجيستير_اكتيون_فاريابل` | `lume_pyat.model.LUMEPyATModel.unregister_action_variable` | دالة |
| `لوم_بيات_موديل_LUME_بي_AT_موديل_يليمينت_فهرس` | `lume_pyat.model.LUMEPyATModel.element_index` | دالة |
| `لوم_بيات_وتيلس_ابلي_ميساليجنمينت` | `lume_pyat.utils.apply_misalignment` | دالة |
| `لوم_بيات_يكسيبتيونس_امبيجواوس_يليمينت_خطأ` | `lume_pyat.exceptions.AmbiguousElementError` | دالة |
| `لوم_بيات_يكسيبتيونس_وربيت_سولف_خطأ` | `lume_pyat.exceptions.OrbitSolveError` | دالة |
| `لوم_بيات_يكسيبتيونس_ونكنون_يليمينت_خطأ` | `lume_pyat.exceptions.UnknownElementError` | دالة |
| `لوم_بيات_يكسيبتيونس_ونكنون_يليمينت_خطأ_فور_اسم` | `lume_pyat.exceptions.UnknownElementError.for_name` | دالة |
| `لوم_بيات_TYPE_تشيكينج` | `lume_pyat.TYPE_CHECKING` | ثابت |
| `لوم_بيات_موديل_TYPE_تشيكينج` | `lume_pyat.model.TYPE_CHECKING` | ثابت |
