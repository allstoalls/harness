# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_c6d1083583 = False
def fn____npm_cache_packages_e149b34141797f1bdf_c6d1083583(state, local_t2p_l707_808941561b_0, local_t2p_l708_5e30f2c0b4_1, local_t2p_l709_b1faa52625_2, local_t2p_l710_4392852b6a_3, local_t2p_l711_e6ca9a797e_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_c6d1083583"
    if not _by_value:
        local_t2p_l710_4392852b6a_3 = local_t2p_l710_4392852b6a_3._value if not local_t2p_l710_4392852b6a_3._state else local_t2p_l710_4392852b6a_3.get()
        local_t2p_l711_e6ca9a797e_4 = local_t2p_l711_e6ca9a797e_4._value if not local_t2p_l711_e6ca9a797e_4._state else local_t2p_l711_e6ca9a797e_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_c6d1083583, unit_232313f05355, unit_27fa1200fdb8, unit_51fda80c043a, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_cf0af30de88f, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_c6d1083583:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_npm_zod.units.v4.core import checks_200a5b4b9e as unit_cf0af30de88f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_c6d1083583 = True
    try:
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "ch", False, True)
        local_t2p_l712_bf83713cf2_6 = value_6
        value_8 = local_t2p_l712_bf83713cf2_6
        value_9 = state.global____npm_cache_packages_e149b34141797f1bdf_8c89678a12
        value_9 = value_9._value if not value_9._state else value_9.get()
        value_10 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_9, True)
        value_11 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_10, "$ZodCheckMaxLength", True)
        value_12 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l713_5ca124dbfe_12 = value_12
        value_14 = local_t2p_l713_5ca124dbfe_12
        value_15 = "max_length"
        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_15,))
        value_17 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_14, "check", value_16, True)
        value_18 = local_t2p_l713_5ca124dbfe_12
        value_19 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
        value_19 = value_19._value if not value_19._state else value_19.get()
        value_20 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_19, True)
        local_t2p_l714_8cfc59fefb_20 = value_20
        value_22 = local_t2p_l714_8cfc59fefb_20
        value_23 = "normalizeParams"
        value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_23,))
        value_25 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_22, value_24, True)
        local_t2p_l715_cfe8407563_25 = value_25
        value_27 = local_t2p_l714_8cfc59fefb_20
        value_28 = local_t2p_l715_cfe8407563_25
        value_29 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_27, value_28, True)
        local_t2p_l716_627dc18c6e_29 = value_29
        value_31 = local_t2p_l716_627dc18c6e_29
        value_32 = local_t2p_l714_8cfc59fefb_20
        value_33 = local_t2p_l715_cfe8407563_25
        value_34 = local_t2p_l711_e6ca9a797e_4
        value_35 = _Cell(value_34)
        value_36 = _Vector([value_35], 1)
        local_t2p_l717_52e2ccf3b4_36 = _Cell(value_36)
        value_38 = local_t2p_l717_52e2ccf3b4_36
        value_39 = value_38
        value_40 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_31, value_32, value_33, value_39, True)
        value_41 = value_40
        value_42 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367(state, value_18, value_41, True)
        value_43 = local_t2p_l713_5ca124dbfe_12
        value_44 = local_t2p_l710_4392852b6a_3
        value_45 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_43, "maximum", value_44, True)
        value_46 = local_t2p_l713_5ca124dbfe_12
        value_47 = value_46
        value_48 = _Cell(value_47)
        value_49 = _Vector([value_48], 1)
        local_t2p_l718_7619bdef54_49 = _Cell(value_49)
        value_51 = local_t2p_l718_7619bdef54_49
        value_52 = value_51
        value_53 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_11, value_52, True)
        value_54 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_8, value_53, True)
        value_55 = local_t2p_l712_bf83713cf2_6
        value_56 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_55, True)
        return value_56
        value_57 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_57
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_ffec7b131f = False
def fn____npm_cache_packages_e149b34141797f1bdf_ffec7b131f(state, local_t2p_l772_01e028b4d2_0, local_t2p_l773_25a2d54c13_1, local_t2p_l774_f1bfee5ad1_2, local_t2p_l775_706758f197_3, local_t2p_l776_8a3d472d54_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ffec7b131f"
    if not _by_value:
        local_t2p_l775_706758f197_3 = local_t2p_l775_706758f197_3._value if not local_t2p_l775_706758f197_3._state else local_t2p_l775_706758f197_3.get()
        local_t2p_l776_8a3d472d54_4 = local_t2p_l776_8a3d472d54_4._value if not local_t2p_l776_8a3d472d54_4._state else local_t2p_l776_8a3d472d54_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ffec7b131f, unit_232313f05355, unit_27fa1200fdb8, unit_51fda80c043a, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_cf0af30de88f, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ffec7b131f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_npm_zod.units.v4.core import checks_200a5b4b9e as unit_cf0af30de88f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ffec7b131f = True
    try:
        value_6 = state.global____npm_cache_packages_e149b34141797f1bdf_8c89678a12
        value_6 = value_6._value if not value_6._state else value_6.get()
        value_7 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_6, True)
        value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_7, "$ZodCheckIncludes", True)
        value_9 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l777_73013fae5a_9 = value_9
        value_11 = local_t2p_l777_73013fae5a_9
        value_12 = "string_format"
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
        value_14 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_11, "check", value_13, True)
        value_15 = local_t2p_l777_73013fae5a_9
        value_16 = "includes"
        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_16,))
        value_18 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_15, "format", value_17, True)
        value_19 = local_t2p_l777_73013fae5a_9
        value_20 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
        value_20 = value_20._value if not value_20._state else value_20.get()
        value_21 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_20, True)
        local_t2p_l778_53aa33fb10_21 = value_21
        value_23 = local_t2p_l778_53aa33fb10_21
        value_24 = "normalizeParams"
        value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_24,))
        value_26 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_23, value_25, True)
        local_t2p_l779_c8c1da2317_26 = value_26
        value_28 = local_t2p_l778_53aa33fb10_21
        value_29 = local_t2p_l779_c8c1da2317_26
        value_30 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_28, value_29, True)
        local_t2p_l780_fbfd6948bc_30 = value_30
        value_32 = local_t2p_l780_fbfd6948bc_30
        value_33 = local_t2p_l778_53aa33fb10_21
        value_34 = local_t2p_l779_c8c1da2317_26
        value_35 = local_t2p_l776_8a3d472d54_4
        value_36 = _Cell(value_35)
        value_37 = _Vector([value_36], 1)
        local_t2p_l781_c47e86511d_37 = _Cell(value_37)
        value_39 = local_t2p_l781_c47e86511d_37
        value_40 = value_39
        value_41 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_32, value_33, value_34, value_40, True)
        value_42 = value_41
        value_43 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367(state, value_19, value_42, True)
        value_44 = local_t2p_l777_73013fae5a_9
        value_45 = local_t2p_l775_706758f197_3
        value_46 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_44, "includes", value_45, True)
        value_47 = local_t2p_l777_73013fae5a_9
        value_48 = value_47
        value_49 = _Cell(value_48)
        value_50 = _Vector([value_49], 1)
        local_t2p_l782_9fb05ece17_50 = _Cell(value_50)
        value_52 = local_t2p_l782_9fb05ece17_50
        value_53 = value_52
        value_54 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_8, value_53, True)
        return value_54
        value_55 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_55
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_aaec56936e = False
def fn____npm_cache_packages_e149b34141797f1bdf_aaec56936e(state, local_t2p_l839_a396722b54_0, local_t2p_l840_306f836722_1, local_t2p_l841_64d3f155f0_2, local_t2p_l842_6642327029_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_aaec56936e"
    if not _by_value:
        local_t2p_l842_6642327029_3 = local_t2p_l842_6642327029_3._value if not local_t2p_l842_6642327029_3._state else local_t2p_l842_6642327029_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_aaec56936e, unit_232313f05355, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_cf0af30de88f, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_aaec56936e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_npm_zod.units.v4.core import checks_200a5b4b9e as unit_cf0af30de88f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_aaec56936e = True
    try:
        value_5 = state.global____npm_cache_packages_e149b34141797f1bdf_8c89678a12
        value_5 = value_5._value if not value_5._state else value_5.get()
        value_6 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_5, True)
        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_6, "$ZodCheckOverwrite", True)
        value_8 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l843_fa5e63dcb0_8 = value_8
        value_10 = local_t2p_l843_fa5e63dcb0_8
        value_11 = "overwrite"
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
        value_13 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_10, "check", value_12, True)
        value_14 = local_t2p_l843_fa5e63dcb0_8
        value_15 = local_t2p_l842_6642327029_3
        value_16 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_14, "tx", value_15, True)
        value_17 = local_t2p_l843_fa5e63dcb0_8
        value_18 = value_17
        value_19 = _Cell(value_18)
        value_20 = _Vector([value_19], 1)
        local_t2p_l844_629c53ca5e_20 = _Cell(value_20)
        value_22 = local_t2p_l844_629c53ca5e_20
        value_23 = value_22
        value_24 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_7, value_23, True)
        return value_24
        value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_25
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_2ba8ba12d1 = False
def fn____npm_cache_packages_e149b34141797f1bdf_2ba8ba12d1(state, local_t2p_l939_cbe7f05893_0, local_t2p_l940_d44095e315_1, local_t2p_l941_c4eb588b19_2, local_t2p_l942_ac09700e8a_3, local_t2p_l943_4bfd2f2df0_4, local_t2p_l944_216d3a158f_5, local_t2p_l945_8ae1cd3c16_6, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_2ba8ba12d1"
    if not _by_value:
        local_t2p_l942_ac09700e8a_3 = local_t2p_l942_ac09700e8a_3._value if not local_t2p_l942_ac09700e8a_3._state else local_t2p_l942_ac09700e8a_3.get()
        local_t2p_l943_4bfd2f2df0_4 = local_t2p_l943_4bfd2f2df0_4._value if not local_t2p_l943_4bfd2f2df0_4._state else local_t2p_l943_4bfd2f2df0_4.get()
        local_t2p_l944_216d3a158f_5 = local_t2p_l944_216d3a158f_5._value if not local_t2p_l944_216d3a158f_5._state else local_t2p_l944_216d3a158f_5.get()
        local_t2p_l945_8ae1cd3c16_6 = local_t2p_l945_8ae1cd3c16_6._value if not local_t2p_l945_8ae1cd3c16_6._state else local_t2p_l945_8ae1cd3c16_6.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_2ba8ba12d1, unit_232313f05355, unit_27fa1200fdb8, unit_51fda80c043a, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_2ba8ba12d1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_2ba8ba12d1 = True
    try:
        value_8 = local_t2p_l942_ac09700e8a_3
        value_9 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l946_98d75d0a2a_9 = value_9
        value_11 = local_t2p_l946_98d75d0a2a_9
        value_12 = "record"
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
        value_14 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_11, "type", value_13, True)
        value_15 = local_t2p_l946_98d75d0a2a_9
        value_16 = local_t2p_l943_4bfd2f2df0_4
        value_17 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_15, "keyType", value_16, True)
        value_18 = local_t2p_l946_98d75d0a2a_9
        value_19 = local_t2p_l944_216d3a158f_5
        value_20 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_18, "valueType", value_19, True)
        value_21 = local_t2p_l946_98d75d0a2a_9
        value_22 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
        value_22 = value_22._value if not value_22._state else value_22.get()
        value_23 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_22, True)
        local_t2p_l947_dfaeb78d22_23 = value_23
        value_25 = local_t2p_l947_dfaeb78d22_23
        value_26 = "normalizeParams"
        value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_26,))
        value_28 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_25, value_27, True)
        local_t2p_l948_6a49b6293e_28 = value_28
        value_30 = local_t2p_l947_dfaeb78d22_23
        value_31 = local_t2p_l948_6a49b6293e_28
        value_32 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_30, value_31, True)
        local_t2p_l949_8b2ab5495f_32 = value_32
        value_34 = local_t2p_l949_8b2ab5495f_32
        value_35 = local_t2p_l947_dfaeb78d22_23
        value_36 = local_t2p_l948_6a49b6293e_28
        value_37 = local_t2p_l945_8ae1cd3c16_6
        value_38 = _Cell(value_37)
        value_39 = _Vector([value_38], 1)
        local_t2p_l950_7de07bd2bf_39 = _Cell(value_39)
        value_41 = local_t2p_l950_7de07bd2bf_39
        value_42 = value_41
        value_43 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_34, value_35, value_36, value_42, True)
        value_44 = value_43
        value_45 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367(state, value_21, value_44, True)
        value_46 = local_t2p_l946_98d75d0a2a_9
        value_47 = value_46
        value_48 = _Cell(value_47)
        value_49 = _Vector([value_48], 1)
        local_t2p_l951_11288e5c97_49 = _Cell(value_49)
        value_51 = local_t2p_l951_11288e5c97_49
        value_52 = value_51
        value_53 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_8, value_52, True)
        return value_53
        value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_54
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_f45b92cdff = False
def fn____npm_cache_packages_e149b34141797f1bdf_f45b92cdff(state, local_t2p_l1002_a29de88e82_0, local_t2p_l1003_db9667e87b_1, local_t2p_l1004_c427ada3bf_2, local_t2p_l1005_b9cccd6e93_3, local_t2p_l1006_14395d4aad_4, local_t2p_l1007_cf393ce8a8_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_f45b92cdff"
    if not _by_value:
        local_t2p_l1005_b9cccd6e93_3 = local_t2p_l1005_b9cccd6e93_3._value if not local_t2p_l1005_b9cccd6e93_3._state else local_t2p_l1005_b9cccd6e93_3.get()
        local_t2p_l1006_14395d4aad_4 = local_t2p_l1006_14395d4aad_4._value if not local_t2p_l1006_14395d4aad_4._state else local_t2p_l1006_14395d4aad_4.get()
        local_t2p_l1007_cf393ce8a8_5 = local_t2p_l1007_cf393ce8a8_5._value if not local_t2p_l1007_cf393ce8a8_5._state else local_t2p_l1007_cf393ce8a8_5.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_f45b92cdff, unit_232313f05355, unit_27fa1200fdb8, unit_51fda80c043a, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_f45b92cdff:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_f45b92cdff = True
    try:
        value_7 = local_t2p_l1005_b9cccd6e93_3
        value_8 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l1008_bf0a245b94_8 = value_8
        value_10 = local_t2p_l1008_bf0a245b94_8
        value_11 = "enum"
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
        value_13 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_10, "type", value_12, True)
        value_14 = local_t2p_l1008_bf0a245b94_8
        value_15 = local_t2p_l1006_14395d4aad_4
        value_16 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_14, "entries", value_15, True)
        value_17 = local_t2p_l1008_bf0a245b94_8
        value_18 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
        value_18 = value_18._value if not value_18._state else value_18.get()
        value_19 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_18, True)
        local_t2p_l1009_59750beb02_19 = value_19
        value_21 = local_t2p_l1009_59750beb02_19
        value_22 = "normalizeParams"
        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_22,))
        value_24 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_21, value_23, True)
        local_t2p_l1010_9d06159309_24 = value_24
        value_26 = local_t2p_l1009_59750beb02_19
        value_27 = local_t2p_l1010_9d06159309_24
        value_28 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_26, value_27, True)
        local_t2p_l1011_0b8148a55f_28 = value_28
        value_30 = local_t2p_l1011_0b8148a55f_28
        value_31 = local_t2p_l1009_59750beb02_19
        value_32 = local_t2p_l1010_9d06159309_24
        value_33 = local_t2p_l1007_cf393ce8a8_5
        value_34 = _Cell(value_33)
        value_35 = _Vector([value_34], 1)
        local_t2p_l1012_d9641f60b9_35 = _Cell(value_35)
        value_37 = local_t2p_l1012_d9641f60b9_35
        value_38 = value_37
        value_39 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_30, value_31, value_32, value_38, True)
        value_40 = value_39
        value_41 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367(state, value_17, value_40, True)
        value_42 = local_t2p_l1008_bf0a245b94_8
        value_43 = value_42
        value_44 = _Cell(value_43)
        value_45 = _Vector([value_44], 1)
        local_t2p_l1013_78f7c393d1_45 = _Cell(value_45)
        value_47 = local_t2p_l1013_78f7c393d1_45
        value_48 = value_47
        value_49 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_7, value_48, True)
        return value_49
        value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_50
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_9b381d7dad = False
def fn____npm_cache_packages_e149b34141797f1bdf_9b381d7dad(state, local_t2p_l1325_1b71715160_0, local_t2p_l1326_d8536add1b_1, local_t2p_l1327_535037eea0_2, local_t2p_l1328_df27689e03_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_9b381d7dad"
    if not _by_value:
        local_t2p_l1325_1b71715160_0 = local_t2p_l1325_1b71715160_0._value if not local_t2p_l1325_1b71715160_0._state else local_t2p_l1325_1b71715160_0.get()
        local_t2p_l1326_d8536add1b_1 = local_t2p_l1326_d8536add1b_1._value if not local_t2p_l1326_d8536add1b_1._state else local_t2p_l1326_d8536add1b_1.get()
        local_t2p_l1328_df27689e03_3 = local_t2p_l1328_df27689e03_3._value if not local_t2p_l1328_df27689e03_3._state else local_t2p_l1328_df27689e03_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_9b381d7dad, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_9b381d7dad:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_9b381d7dad = True
    try:
        value_5 = local_t2p_l1326_d8536add1b_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1328_df27689e03_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1325_1b71715160_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1328_df27689e03_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = fn____npm_cache_packages_e149b34141797f1bdf_aaec56936e(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_da563b4b21 = False
def fn____npm_cache_packages_e149b34141797f1bdf_da563b4b21(state, local_t2p_l1363_a1cdd80621_0, local_t2p_l1364_02d590daf2_1, local_t2p_l1365_b7974e2deb_2, local_t2p_l1366_2ccc6e7158_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_da563b4b21"
    if not _by_value:
        local_t2p_l1363_a1cdd80621_0 = local_t2p_l1363_a1cdd80621_0._value if not local_t2p_l1363_a1cdd80621_0._state else local_t2p_l1363_a1cdd80621_0.get()
        local_t2p_l1364_02d590daf2_1 = local_t2p_l1364_02d590daf2_1._value if not local_t2p_l1364_02d590daf2_1._state else local_t2p_l1364_02d590daf2_1.get()
        local_t2p_l1366_2ccc6e7158_3 = local_t2p_l1366_2ccc6e7158_3._value if not local_t2p_l1366_2ccc6e7158_3._state else local_t2p_l1366_2ccc6e7158_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_da563b4b21, unit_51fda80c043a, unit_c155941f91e8
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_da563b4b21:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_8 as unit_c155941f91e8
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_da563b4b21 = True
    try:
        value_5 = local_t2p_l1366_2ccc6e7158_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1363_a1cdd80621_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1364_02d590daf2_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1366_2ccc6e7158_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_c155941f91e8.fn____npm_cache_packages_e149b34141797f1bdf_55654d594a(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_4c1df55635 = False
def fn____npm_cache_packages_e149b34141797f1bdf_4c1df55635(state, local_t2p_l1659_bbf23fe095_0, local_t2p_l1660_fd26f1426b_1, local_t2p_l1661_52dbb4c987_2, local_t2p_l1662_2eeae88397_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_4c1df55635"
    if not _by_value:
        local_t2p_l1659_bbf23fe095_0 = local_t2p_l1659_bbf23fe095_0._value if not local_t2p_l1659_bbf23fe095_0._state else local_t2p_l1659_bbf23fe095_0.get()
        local_t2p_l1660_fd26f1426b_1 = local_t2p_l1660_fd26f1426b_1._value if not local_t2p_l1660_fd26f1426b_1._state else local_t2p_l1660_fd26f1426b_1.get()
        local_t2p_l1662_2eeae88397_3 = local_t2p_l1662_2eeae88397_3._value if not local_t2p_l1662_2eeae88397_3._state else local_t2p_l1662_2eeae88397_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_4c1df55635, unit_51fda80c043a, unit_d58cc8437eec
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_4c1df55635:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_1 as unit_d58cc8437eec
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_4c1df55635 = True
    try:
        value_5 = local_t2p_l1660_fd26f1426b_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1662_2eeae88397_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1659_bbf23fe095_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1662_2eeae88397_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l1662_2eeae88397_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_d58cc8437eec.fn____npm_cache_packages_e149b34141797f1bdf_d70f889ec9(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_be2378a4ff = False
def fn____npm_cache_packages_e149b34141797f1bdf_be2378a4ff(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_be2378a4ff"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_be2378a4ff, unit_73e301235121, unit_d58cc8437eec
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_be2378a4ff:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_1 as unit_d58cc8437eec
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_be2378a4ff = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_d58cc8437eec.fn____npm_cache_packages_e149b34141797f1bdf_9341504854(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_d58cc8437eec.fn____npm_cache_packages_e149b34141797f1bdf_9341504854, invoke, clone, state._function_code(unit_d58cc8437eec.fn____npm_cache_packages_e149b34141797f1bdf_9341504854), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_api_js:3794", "_xid", 2.0, "function _xid(Class, params) {\n    return new Class({\n        type: \"string\",\n        format: \"xid\",\n        check: \"string_format\",\n        abort: false,\n        ...util.normalizeParams(params),\n    });\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_ea74e72ad0 = False
def fn____npm_cache_packages_e149b34141797f1bdf_ea74e72ad0(state, local_t2p_l1699_9ba02651eb_0, local_t2p_l1700_2c73da1af7_1, local_t2p_l1701_d334225e2d_2, local_t2p_l1702_81478edeba_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ea74e72ad0"
    if not _by_value:
        local_t2p_l1699_9ba02651eb_0 = local_t2p_l1699_9ba02651eb_0._value if not local_t2p_l1699_9ba02651eb_0._state else local_t2p_l1699_9ba02651eb_0.get()
        local_t2p_l1700_2c73da1af7_1 = local_t2p_l1700_2c73da1af7_1._value if not local_t2p_l1700_2c73da1af7_1._state else local_t2p_l1700_2c73da1af7_1.get()
        local_t2p_l1702_81478edeba_3 = local_t2p_l1702_81478edeba_3._value if not local_t2p_l1702_81478edeba_3._state else local_t2p_l1702_81478edeba_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ea74e72ad0, unit_135e0e8c269b, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ea74e72ad0:
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_b as unit_135e0e8c269b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ea74e72ad0 = True
    try:
        value_5 = local_t2p_l1700_2c73da1af7_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1702_81478edeba_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1699_9ba02651eb_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1702_81478edeba_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l1702_81478edeba_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_135e0e8c269b.fn____npm_cache_packages_e149b34141797f1bdf_9831a1acf0(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_cee901f06b = False
def fn____npm_cache_packages_e149b34141797f1bdf_cee901f06b(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_cee901f06b"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_cee901f06b, unit_73e301235121, unit_ee3ad2c3b464
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_cee901f06b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_3 as unit_ee3ad2c3b464
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_cee901f06b = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_ee3ad2c3b464.fn____npm_cache_packages_e149b34141797f1bdf_62de27f4be(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_ee3ad2c3b464.fn____npm_cache_packages_e149b34141797f1bdf_62de27f4be, invoke, clone, state._function_code(unit_ee3ad2c3b464.fn____npm_cache_packages_e149b34141797f1bdf_62de27f4be), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_api_js:4750", "_mac", 2.0, "function _mac(Class, params) {\n    return new Class({\n        type: \"string\",\n        format: \"mac\",\n        check: \"string_format\",\n        abort: false,\n        ...util.normalizeParams(params),\n    });\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_16227f4054 = False
def fn____npm_cache_packages_e149b34141797f1bdf_16227f4054(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_16227f4054"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_16227f4054, unit_73e301235121, unit_7841458abb62
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_16227f4054:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_4 as unit_7841458abb62
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_16227f4054 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_7841458abb62.fn____npm_cache_packages_e149b34141797f1bdf_b601a21856(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_7841458abb62.fn____npm_cache_packages_e149b34141797f1bdf_b601a21856, invoke, clone, state._function_code(unit_7841458abb62.fn____npm_cache_packages_e149b34141797f1bdf_b601a21856), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_api_js:9135", "_int32", 2.0, "function _int32(Class, params) {\n    return new Class({\n        type: \"number\",\n        check: \"number_format\",\n        abort: false,\n        format: \"int32\",\n        ...util.normalizeParams(params),\n    });\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_40ecf0424b = False
def fn____npm_cache_packages_e149b34141797f1bdf_40ecf0424b(state, local_t2p_l1779_f7c40e9cf6_0, local_t2p_l1780_ea4bdc3f08_1, local_t2p_l1781_1b4cc8ff69_2, local_t2p_l1782_c3dc9bbc4e_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_40ecf0424b"
    if not _by_value:
        local_t2p_l1779_f7c40e9cf6_0 = local_t2p_l1779_f7c40e9cf6_0._value if not local_t2p_l1779_f7c40e9cf6_0._state else local_t2p_l1779_f7c40e9cf6_0.get()
        local_t2p_l1780_ea4bdc3f08_1 = local_t2p_l1780_ea4bdc3f08_1._value if not local_t2p_l1780_ea4bdc3f08_1._state else local_t2p_l1780_ea4bdc3f08_1.get()
        local_t2p_l1782_c3dc9bbc4e_3 = local_t2p_l1782_c3dc9bbc4e_3._value if not local_t2p_l1782_c3dc9bbc4e_3._state else local_t2p_l1782_c3dc9bbc4e_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_40ecf0424b, unit_51fda80c043a, unit_c67d7eb9eeb9
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_40ecf0424b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_f as unit_c67d7eb9eeb9
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_40ecf0424b = True
    try:
        value_5 = local_t2p_l1780_ea4bdc3f08_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1782_c3dc9bbc4e_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1779_f7c40e9cf6_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1782_c3dc9bbc4e_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l1782_c3dc9bbc4e_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_c67d7eb9eeb9.fn____npm_cache_packages_e149b34141797f1bdf_4962c8d341(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_8ea60230b1 = False
def fn____npm_cache_packages_e149b34141797f1bdf_8ea60230b1(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_8ea60230b1"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_8ea60230b1, unit_73e301235121, unit_7841458abb62
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_8ea60230b1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_4 as unit_7841458abb62
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_8ea60230b1 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_7841458abb62.fn____npm_cache_packages_e149b34141797f1bdf_61d11070fe(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_7841458abb62.fn____npm_cache_packages_e149b34141797f1bdf_61d11070fe, invoke, clone, state._function_code(unit_7841458abb62.fn____npm_cache_packages_e149b34141797f1bdf_61d11070fe), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_api_js:9978", "_bigint", 2.0, "function _bigint(Class, params) {\n    return new Class({\n        type: \"bigint\",\n        ...util.normalizeParams(params),\n    });\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_ebafdcabc3 = False
def fn____npm_cache_packages_e149b34141797f1bdf_ebafdcabc3(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ebafdcabc3"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ebafdcabc3, unit_73e301235121, unit_d970826ea183
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ebafdcabc3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_9 as unit_d970826ea183
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ebafdcabc3 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_d970826ea183.fn____npm_cache_packages_e149b34141797f1bdf_ac24c72d63(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_d970826ea183.fn____npm_cache_packages_e149b34141797f1bdf_ac24c72d63, invoke, clone, state._function_code(unit_d970826ea183.fn____npm_cache_packages_e149b34141797f1bdf_ac24c72d63), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_api_js:11308", "_any", 1.0, "function _any(Class) {\n    return new Class({\n        type: \"any\",\n    });\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_59a971fa7c = False
def fn____npm_cache_packages_e149b34141797f1bdf_59a971fa7c(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_59a971fa7c"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_59a971fa7c, unit_73e301235121, unit_997d38d68e54
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_59a971fa7c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_c as unit_997d38d68e54
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_59a971fa7c = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_997d38d68e54.fn____npm_cache_packages_e149b34141797f1bdf_7b8dd5f5d7(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_997d38d68e54.fn____npm_cache_packages_e149b34141797f1bdf_7b8dd5f5d7, invoke, clone, state._function_code(unit_997d38d68e54.fn____npm_cache_packages_e149b34141797f1bdf_7b8dd5f5d7), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_api_js:12356", "_lt", 2.0, "function _lt(value, params) {\n    return new checks.$ZodCheckLessThan({\n        check: \"less_than\",\n        ...util.normalizeParams(params),\n        value,\n        inclusive: false,\n    });\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_252347ceff = False
def fn____npm_cache_packages_e149b34141797f1bdf_252347ceff(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_252347ceff"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_252347ceff, unit_73e301235121, unit_cbf8e0083660
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_252347ceff:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_e as unit_cbf8e0083660
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_252347ceff = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_cbf8e0083660.fn____npm_cache_packages_e149b34141797f1bdf_72a997908d(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_cbf8e0083660.fn____npm_cache_packages_e149b34141797f1bdf_72a997908d, invoke, clone, state._function_code(unit_cbf8e0083660.fn____npm_cache_packages_e149b34141797f1bdf_72a997908d), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_api_js:14217", "_minSize", 2.0, "function _minSize(minimum, params) {\n    return new checks.$ZodCheckMinSize({\n        check: \"min_size\",\n        ...util.normalizeParams(params),\n        minimum,\n    });\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_bff234343a = False
def fn____npm_cache_packages_e149b34141797f1bdf_bff234343a(state, local_t2p_l1959_956617fd9c_0, local_t2p_l1960_1baf76544d_1, local_t2p_l1961_2b72974e14_2, local_t2p_l1962_a090753d35_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_bff234343a"
    if not _by_value:
        local_t2p_l1959_956617fd9c_0 = local_t2p_l1959_956617fd9c_0._value if not local_t2p_l1959_956617fd9c_0._state else local_t2p_l1959_956617fd9c_0.get()
        local_t2p_l1960_1baf76544d_1 = local_t2p_l1960_1baf76544d_1._value if not local_t2p_l1960_1baf76544d_1._state else local_t2p_l1960_1baf76544d_1.get()
        local_t2p_l1962_a090753d35_3 = local_t2p_l1962_a090753d35_3._value if not local_t2p_l1962_a090753d35_3._state else local_t2p_l1962_a090753d35_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_bff234343a, unit_51fda80c043a, unit_d83b3a878cfc
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_bff234343a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_6 as unit_d83b3a878cfc
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_bff234343a = True
    try:
        value_5 = local_t2p_l1960_1baf76544d_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1962_a090753d35_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1959_956617fd9c_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1962_a090753d35_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l1962_a090753d35_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = local_t2p_l1962_a090753d35_3
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 2.0, True)
        value_17 = local_t2p_l1962_a090753d35_3
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 3.0, True)
        value_19 = unit_d83b3a878cfc.fn____npm_cache_packages_e149b34141797f1bdf_15c938ac9f(state, value_6, value_8, value_10, value_12, value_14, value_16, value_18, True)
        return value_19
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_e265ae33c6 = False
def fn____npm_cache_packages_e149b34141797f1bdf_e265ae33c6(state, local_t2p_l1967_f4d726422e_0, local_t2p_l1968_aa7fe8e065_1, local_t2p_l1969_f58017f353_2, local_t2p_l1970_b71adb3bff_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e265ae33c6"
    if not _by_value:
        local_t2p_l1967_f4d726422e_0 = local_t2p_l1967_f4d726422e_0._value if not local_t2p_l1967_f4d726422e_0._state else local_t2p_l1967_f4d726422e_0.get()
        local_t2p_l1968_aa7fe8e065_1 = local_t2p_l1968_aa7fe8e065_1._value if not local_t2p_l1968_aa7fe8e065_1._state else local_t2p_l1968_aa7fe8e065_1.get()
        local_t2p_l1970_b71adb3bff_3 = local_t2p_l1970_b71adb3bff_3._value if not local_t2p_l1970_b71adb3bff_3._state else local_t2p_l1970_b71adb3bff_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e265ae33c6, unit_51fda80c043a, unit_cbf8e0083660
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e265ae33c6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_e as unit_cbf8e0083660
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e265ae33c6 = True
    try:
        value_5 = local_t2p_l1968_aa7fe8e065_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1970_b71adb3bff_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1967_f4d726422e_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1970_b71adb3bff_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l1970_b71adb3bff_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = local_t2p_l1970_b71adb3bff_3
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 2.0, True)
        value_17 = local_t2p_l1970_b71adb3bff_3
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 3.0, True)
        value_19 = unit_cbf8e0083660.fn____npm_cache_packages_e149b34141797f1bdf_25899084c7(state, value_6, value_8, value_10, value_12, value_14, value_16, value_18, True)
        return value_19
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_9bceefc3ec = False
def fn____npm_cache_packages_e149b34141797f1bdf_9bceefc3ec(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_9bceefc3ec"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_9bceefc3ec, unit_73e301235121, unit_d970826ea183
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_9bceefc3ec:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_9 as unit_d970826ea183
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_9bceefc3ec = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_d970826ea183.fn____npm_cache_packages_e149b34141797f1bdf_ef1898f3cc(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_d970826ea183.fn____npm_cache_packages_e149b34141797f1bdf_ef1898f3cc, invoke, clone, state._function_code(unit_d970826ea183.fn____npm_cache_packages_e149b34141797f1bdf_ef1898f3cc), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_api_js:19661", "_record", 4.0, "function _record(Class, keyType, valueType, params) {\n    return new Class({\n        type: \"record\",\n        keyType,\n        valueType,\n        ...util.normalizeParams(params),\n    });\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_83b9533912 = False
def fn____npm_cache_packages_e149b34141797f1bdf_83b9533912(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_83b9533912"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_83b9533912, unit_73e301235121, unit_d970826ea183
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_83b9533912:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_9 as unit_d970826ea183
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_83b9533912 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_d970826ea183.fn____npm_cache_packages_e149b34141797f1bdf_b9faeb66cb(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_d970826ea183.fn____npm_cache_packages_e149b34141797f1bdf_b9faeb66cb, invoke, clone, state._function_code(unit_d970826ea183.fn____npm_cache_packages_e149b34141797f1bdf_b9faeb66cb), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_api_js:23740", "_custom", 3.0, "function _custom(Class, fn, _params) {\n    const norm = util.normalizeParams(_params);\n    norm.abort ?? (norm.abort = true); // default to abort:false\n    const schema = new Class({\n        type: \"custom\",\n        check: \"custom\",\n        fn: fn,\n        ...norm,\n    });\n    return schema;\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value
