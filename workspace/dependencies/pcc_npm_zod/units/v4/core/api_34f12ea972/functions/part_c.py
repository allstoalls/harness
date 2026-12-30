# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_25a0d23af3 = False
def fn____npm_cache_packages_e149b34141797f1bdf_25a0d23af3(state, local_t2p_l110_ea352cdc7a_0, local_t2p_l111_90fcc95819_1, local_t2p_l112_d2555c70f0_2, local_t2p_l113_2af19f2002_3, local_t2p_l114_c1b047f1d0_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_25a0d23af3"
    if not _by_value:
        local_t2p_l113_2af19f2002_3 = local_t2p_l113_2af19f2002_3._value if not local_t2p_l113_2af19f2002_3._state else local_t2p_l113_2af19f2002_3.get()
        local_t2p_l114_c1b047f1d0_4 = local_t2p_l114_c1b047f1d0_4._value if not local_t2p_l114_c1b047f1d0_4._state else local_t2p_l114_c1b047f1d0_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_25a0d23af3, unit_232313f05355, unit_27fa1200fdb8, unit_51fda80c043a, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_25a0d23af3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_25a0d23af3 = True
    try:
        value_6 = local_t2p_l113_2af19f2002_3
        value_7 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l115_7d3eede67d_7 = value_7
        value_9 = local_t2p_l115_7d3eede67d_7
        value_10 = "string"
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
        value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_9, "type", value_11, True)
        value_13 = local_t2p_l115_7d3eede67d_7
        value_14 = "emoji"
        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_14,))
        value_16 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_13, "format", value_15, True)
        value_17 = local_t2p_l115_7d3eede67d_7
        value_18 = "string_format"
        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_18,))
        value_20 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_17, "check", value_19, True)
        value_21 = local_t2p_l115_7d3eede67d_7
        value_22 = False
        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_22,))
        value_24 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_21, "abort", value_23, True)
        value_25 = local_t2p_l115_7d3eede67d_7
        value_26 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
        value_26 = value_26._value if not value_26._state else value_26.get()
        value_27 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_26, True)
        local_t2p_l116_1b5eaeac14_27 = value_27
        value_29 = local_t2p_l116_1b5eaeac14_27
        value_30 = "normalizeParams"
        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_30,))
        value_32 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_29, value_31, True)
        local_t2p_l117_eddef7ff3e_32 = value_32
        value_34 = local_t2p_l116_1b5eaeac14_27
        value_35 = local_t2p_l117_eddef7ff3e_32
        value_36 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_34, value_35, True)
        local_t2p_l118_0f6ac37989_36 = value_36
        value_38 = local_t2p_l118_0f6ac37989_36
        value_39 = local_t2p_l116_1b5eaeac14_27
        value_40 = local_t2p_l117_eddef7ff3e_32
        value_41 = local_t2p_l114_c1b047f1d0_4
        value_42 = _Cell(value_41)
        value_43 = _Vector([value_42], 1)
        local_t2p_l119_ee62bc8e3f_43 = _Cell(value_43)
        value_45 = local_t2p_l119_ee62bc8e3f_43
        value_46 = value_45
        value_47 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_38, value_39, value_40, value_46, True)
        value_48 = value_47
        value_49 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367(state, value_25, value_48, True)
        value_50 = local_t2p_l115_7d3eede67d_7
        value_51 = value_50
        value_52 = _Cell(value_51)
        value_53 = _Vector([value_52], 1)
        local_t2p_l120_83e9545801_53 = _Cell(value_53)
        value_55 = local_t2p_l120_83e9545801_53
        value_56 = value_55
        value_57 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_6, value_56, True)
        return value_57
        value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_58
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_14fdda112c = False
def fn____npm_cache_packages_e149b34141797f1bdf_14fdda112c(state, local_t2p_l264_f5e4a8caf5_0, local_t2p_l265_b22032509d_1, local_t2p_l266_fee92970db_2, local_t2p_l267_652bd99482_3, local_t2p_l268_7121389634_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_14fdda112c"
    if not _by_value:
        local_t2p_l267_652bd99482_3 = local_t2p_l267_652bd99482_3._value if not local_t2p_l267_652bd99482_3._state else local_t2p_l267_652bd99482_3.get()
        local_t2p_l268_7121389634_4 = local_t2p_l268_7121389634_4._value if not local_t2p_l268_7121389634_4._state else local_t2p_l268_7121389634_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_14fdda112c, unit_232313f05355, unit_27fa1200fdb8, unit_51fda80c043a, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_14fdda112c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_14fdda112c = True
    try:
        value_6 = local_t2p_l267_652bd99482_3
        value_7 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l269_2fffba3d24_7 = value_7
        value_9 = local_t2p_l269_2fffba3d24_7
        value_10 = "string"
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
        value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_9, "type", value_11, True)
        value_13 = local_t2p_l269_2fffba3d24_7
        value_14 = "e164"
        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_14,))
        value_16 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_13, "format", value_15, True)
        value_17 = local_t2p_l269_2fffba3d24_7
        value_18 = "string_format"
        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_18,))
        value_20 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_17, "check", value_19, True)
        value_21 = local_t2p_l269_2fffba3d24_7
        value_22 = False
        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_22,))
        value_24 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_21, "abort", value_23, True)
        value_25 = local_t2p_l269_2fffba3d24_7
        value_26 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
        value_26 = value_26._value if not value_26._state else value_26.get()
        value_27 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_26, True)
        local_t2p_l270_e75ef8568a_27 = value_27
        value_29 = local_t2p_l270_e75ef8568a_27
        value_30 = "normalizeParams"
        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_30,))
        value_32 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_29, value_31, True)
        local_t2p_l271_bf8de92c10_32 = value_32
        value_34 = local_t2p_l270_e75ef8568a_27
        value_35 = local_t2p_l271_bf8de92c10_32
        value_36 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_34, value_35, True)
        local_t2p_l272_de3e04135b_36 = value_36
        value_38 = local_t2p_l272_de3e04135b_36
        value_39 = local_t2p_l270_e75ef8568a_27
        value_40 = local_t2p_l271_bf8de92c10_32
        value_41 = local_t2p_l268_7121389634_4
        value_42 = _Cell(value_41)
        value_43 = _Vector([value_42], 1)
        local_t2p_l273_599ca134c8_43 = _Cell(value_43)
        value_45 = local_t2p_l273_599ca134c8_43
        value_46 = value_45
        value_47 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_38, value_39, value_40, value_46, True)
        value_48 = value_47
        value_49 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367(state, value_25, value_48, True)
        value_50 = local_t2p_l269_2fffba3d24_7
        value_51 = value_50
        value_52 = _Cell(value_51)
        value_53 = _Vector([value_52], 1)
        local_t2p_l274_814c01004e_53 = _Cell(value_53)
        value_55 = local_t2p_l274_814c01004e_53
        value_56 = value_55
        value_57 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_6, value_56, True)
        return value_57
        value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_58
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_e65ef5bf34 = False
def fn____npm_cache_packages_e149b34141797f1bdf_e65ef5bf34(state, local_t2p_l510_f728cb540b_0, local_t2p_l511_fda375da5f_1, local_t2p_l512_06d1e42187_2, local_t2p_l513_e75f8ec5d5_3, local_t2p_l514_a1b60fd3d9_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e65ef5bf34"
    if not _by_value:
        local_t2p_l513_e75f8ec5d5_3 = local_t2p_l513_e75f8ec5d5_3._value if not local_t2p_l513_e75f8ec5d5_3._state else local_t2p_l513_e75f8ec5d5_3.get()
        local_t2p_l514_a1b60fd3d9_4 = local_t2p_l514_a1b60fd3d9_4._value if not local_t2p_l514_a1b60fd3d9_4._state else local_t2p_l514_a1b60fd3d9_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e65ef5bf34, unit_232313f05355, unit_27fa1200fdb8, unit_51fda80c043a, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e65ef5bf34:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e65ef5bf34 = True
    try:
        value_6 = local_t2p_l513_e75f8ec5d5_3
        value_7 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l515_5a7553e71f_7 = value_7
        value_9 = local_t2p_l515_5a7553e71f_7
        value_10 = "undefined"
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
        value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_9, "type", value_11, True)
        value_13 = local_t2p_l515_5a7553e71f_7
        value_14 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
        value_14 = value_14._value if not value_14._state else value_14.get()
        value_15 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_14, True)
        local_t2p_l516_ae30b01bc5_15 = value_15
        value_17 = local_t2p_l516_ae30b01bc5_15
        value_18 = "normalizeParams"
        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_18,))
        value_20 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_17, value_19, True)
        local_t2p_l517_0d317d136f_20 = value_20
        value_22 = local_t2p_l516_ae30b01bc5_15
        value_23 = local_t2p_l517_0d317d136f_20
        value_24 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_22, value_23, True)
        local_t2p_l518_0660c091ee_24 = value_24
        value_26 = local_t2p_l518_0660c091ee_24
        value_27 = local_t2p_l516_ae30b01bc5_15
        value_28 = local_t2p_l517_0d317d136f_20
        value_29 = local_t2p_l514_a1b60fd3d9_4
        value_30 = _Cell(value_29)
        value_31 = _Vector([value_30], 1)
        local_t2p_l519_8cffd8b1b1_31 = _Cell(value_31)
        value_33 = local_t2p_l519_8cffd8b1b1_31
        value_34 = value_33
        value_35 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_26, value_27, value_28, value_34, True)
        value_36 = value_35
        value_37 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367(state, value_13, value_36, True)
        value_38 = local_t2p_l515_5a7553e71f_7
        value_39 = value_38
        value_40 = _Cell(value_39)
        value_41 = _Vector([value_40], 1)
        local_t2p_l520_24a0ed1c81_41 = _Cell(value_41)
        value_43 = local_t2p_l520_24a0ed1c81_41
        value_44 = value_43
        value_45 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_6, value_44, True)
        return value_45
        value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_46
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_6eb8bb7423 = False
def fn____npm_cache_packages_e149b34141797f1bdf_6eb8bb7423(state, local_t2p_l532_691e756ac2_0, local_t2p_l533_ecda6dd5e5_1, local_t2p_l534_4bfc2a95c8_2, local_t2p_l535_ce7ac7303c_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_6eb8bb7423"
    if not _by_value:
        local_t2p_l535_ce7ac7303c_3 = local_t2p_l535_ce7ac7303c_3._value if not local_t2p_l535_ce7ac7303c_3._state else local_t2p_l535_ce7ac7303c_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_6eb8bb7423, unit_232313f05355, unit_73e301235121, unit_7b3fe7ddb961, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_6eb8bb7423:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_6eb8bb7423 = True
    try:
        value_5 = local_t2p_l535_ce7ac7303c_3
        value_6 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l536_9efe786c56_6 = value_6
        value_8 = local_t2p_l536_9efe786c56_6
        value_9 = "any"
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
        value_11 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_8, "type", value_10, True)
        value_12 = local_t2p_l536_9efe786c56_6
        value_13 = value_12
        value_14 = _Cell(value_13)
        value_15 = _Vector([value_14], 1)
        local_t2p_l537_b6bbef3564_15 = _Cell(value_15)
        value_17 = local_t2p_l537_b6bbef3564_15
        value_18 = value_17
        value_19 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_5, value_18, True)
        return value_19
        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_20
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_82e3cbaf54 = False
def fn____npm_cache_packages_e149b34141797f1bdf_82e3cbaf54(state, local_t2p_l538_5b7157ca52_0, local_t2p_l539_8d81df9e6d_1, local_t2p_l540_bee0969299_2, local_t2p_l541_21c83f85b0_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_82e3cbaf54"
    if not _by_value:
        local_t2p_l541_21c83f85b0_3 = local_t2p_l541_21c83f85b0_3._value if not local_t2p_l541_21c83f85b0_3._state else local_t2p_l541_21c83f85b0_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_82e3cbaf54, unit_232313f05355, unit_73e301235121, unit_7b3fe7ddb961, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_82e3cbaf54:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_82e3cbaf54 = True
    try:
        value_5 = local_t2p_l541_21c83f85b0_3
        value_6 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l542_38d677de85_6 = value_6
        value_8 = local_t2p_l542_38d677de85_6
        value_9 = "unknown"
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
        value_11 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_8, "type", value_10, True)
        value_12 = local_t2p_l542_38d677de85_6
        value_13 = value_12
        value_14 = _Cell(value_13)
        value_15 = _Vector([value_14], 1)
        local_t2p_l543_2f6cc98940_15 = _Cell(value_15)
        value_17 = local_t2p_l543_2f6cc98940_15
        value_18 = value_17
        value_19 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_5, value_18, True)
        return value_19
        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_20
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_7b70440eb1 = False
def fn____npm_cache_packages_e149b34141797f1bdf_7b70440eb1(state, local_t2p_l1049_1a0bc7ea77_0, local_t2p_l1050_c6e972a369_1, local_t2p_l1051_c275c7fbfe_2, local_t2p_l1052_78b45c0cec_3, local_t2p_l1053_2918442e62_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_7b70440eb1"
    if not _by_value:
        local_t2p_l1052_78b45c0cec_3 = local_t2p_l1052_78b45c0cec_3._value if not local_t2p_l1052_78b45c0cec_3._state else local_t2p_l1052_78b45c0cec_3.get()
        local_t2p_l1053_2918442e62_4 = local_t2p_l1053_2918442e62_4._value if not local_t2p_l1053_2918442e62_4._state else local_t2p_l1053_2918442e62_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_7b70440eb1, unit_232313f05355, unit_73e301235121, unit_7b3fe7ddb961, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_7b70440eb1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_7b70440eb1 = True
    try:
        value_6 = local_t2p_l1052_78b45c0cec_3
        value_7 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l1054_6d22659b4b_7 = value_7
        value_9 = local_t2p_l1054_6d22659b4b_7
        value_10 = "optional"
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
        value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_9, "type", value_11, True)
        value_13 = local_t2p_l1054_6d22659b4b_7
        value_14 = local_t2p_l1053_2918442e62_4
        value_15 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_13, "innerType", value_14, True)
        value_16 = local_t2p_l1054_6d22659b4b_7
        value_17 = value_16
        value_18 = _Cell(value_17)
        value_19 = _Vector([value_18], 1)
        local_t2p_l1055_c754651b30_19 = _Cell(value_19)
        value_21 = local_t2p_l1055_c754651b30_19
        value_22 = value_21
        value_23 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_6, value_22, True)
        return value_23
        value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_24
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_1e828b71fb = False
def fn____npm_cache_packages_e149b34141797f1bdf_1e828b71fb(state, local_t2p_l1083_5432959034_0, local_t2p_l1084_e30b5e190e_1, local_t2p_l1085_1218bcd9c5_2, local_t2p_l1086_57a3be4a1d_3, local_t2p_l1087_3316335c97_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1e828b71fb"
    if not _by_value:
        local_t2p_l1086_57a3be4a1d_3 = local_t2p_l1086_57a3be4a1d_3._value if not local_t2p_l1086_57a3be4a1d_3._state else local_t2p_l1086_57a3be4a1d_3.get()
        local_t2p_l1087_3316335c97_4 = local_t2p_l1087_3316335c97_4._value if not local_t2p_l1087_3316335c97_4._state else local_t2p_l1087_3316335c97_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_1e828b71fb, unit_232313f05355, unit_73e301235121, unit_7b3fe7ddb961, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_1e828b71fb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_1e828b71fb = True
    try:
        value_6 = local_t2p_l1086_57a3be4a1d_3
        value_7 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l1088_6ec90a5108_7 = value_7
        value_9 = local_t2p_l1088_6ec90a5108_7
        value_10 = "success"
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
        value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_9, "type", value_11, True)
        value_13 = local_t2p_l1088_6ec90a5108_7
        value_14 = local_t2p_l1087_3316335c97_4
        value_15 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_13, "innerType", value_14, True)
        value_16 = local_t2p_l1088_6ec90a5108_7
        value_17 = value_16
        value_18 = _Cell(value_17)
        value_19 = _Vector([value_18], 1)
        local_t2p_l1089_a8052eb324_19 = _Cell(value_19)
        value_21 = local_t2p_l1089_a8052eb324_19
        value_22 = value_21
        value_23 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_6, value_22, True)
        return value_23
        value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_24
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_91d250958a = False
def fn____npm_cache_packages_e149b34141797f1bdf_91d250958a(state, local_t2p_l1110_fb1984120f_0, local_t2p_l1111_d7942d751b_1, local_t2p_l1112_37cf3d75dc_2, local_t2p_l1113_b2a2107126_3, local_t2p_l1114_b0fac9944d_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_91d250958a"
    if not _by_value:
        local_t2p_l1113_b2a2107126_3 = local_t2p_l1113_b2a2107126_3._value if not local_t2p_l1113_b2a2107126_3._state else local_t2p_l1113_b2a2107126_3.get()
        local_t2p_l1114_b0fac9944d_4 = local_t2p_l1114_b0fac9944d_4._value if not local_t2p_l1114_b0fac9944d_4._state else local_t2p_l1114_b0fac9944d_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_91d250958a, unit_232313f05355, unit_73e301235121, unit_7b3fe7ddb961, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_91d250958a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_91d250958a = True
    try:
        value_6 = local_t2p_l1113_b2a2107126_3
        value_7 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l1115_dbd1b89ee8_7 = value_7
        value_9 = local_t2p_l1115_dbd1b89ee8_7
        value_10 = "readonly"
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
        value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_9, "type", value_11, True)
        value_13 = local_t2p_l1115_dbd1b89ee8_7
        value_14 = local_t2p_l1114_b0fac9944d_4
        value_15 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_13, "innerType", value_14, True)
        value_16 = local_t2p_l1115_dbd1b89ee8_7
        value_17 = value_16
        value_18 = _Cell(value_17)
        value_19 = _Vector([value_18], 1)
        local_t2p_l1116_2736728410_19 = _Cell(value_19)
        value_21 = local_t2p_l1116_2736728410_19
        value_22 = value_21
        value_23 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_6, value_22, True)
        return value_23
        value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_24
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_7b8dd5f5d7 = False
def fn____npm_cache_packages_e149b34141797f1bdf_7b8dd5f5d7(state, local_t2p_l1313_2e9ecc8816_0, local_t2p_l1314_037bf3f312_1, local_t2p_l1315_6d85839cc5_2, local_t2p_l1316_94b83c0777_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_7b8dd5f5d7"
    if not _by_value:
        local_t2p_l1313_2e9ecc8816_0 = local_t2p_l1313_2e9ecc8816_0._value if not local_t2p_l1313_2e9ecc8816_0._state else local_t2p_l1313_2e9ecc8816_0.get()
        local_t2p_l1314_037bf3f312_1 = local_t2p_l1314_037bf3f312_1._value if not local_t2p_l1314_037bf3f312_1._state else local_t2p_l1314_037bf3f312_1.get()
        local_t2p_l1316_94b83c0777_3 = local_t2p_l1316_94b83c0777_3._value if not local_t2p_l1316_94b83c0777_3._state else local_t2p_l1316_94b83c0777_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_7b8dd5f5d7, unit_51fda80c043a, unit_c5833279ab71
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_7b8dd5f5d7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_2 as unit_c5833279ab71
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_7b8dd5f5d7 = True
    try:
        value_5 = local_t2p_l1314_037bf3f312_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1316_94b83c0777_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1313_2e9ecc8816_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1316_94b83c0777_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l1316_94b83c0777_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_c5833279ab71.fn____npm_cache_packages_e149b34141797f1bdf_c3893ddd9e(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_0331c1a351 = False
def fn____npm_cache_packages_e149b34141797f1bdf_0331c1a351(state, local_t2p_l1321_25514f801d_0, local_t2p_l1322_756a391089_1, local_t2p_l1323_d093f98300_2, local_t2p_l1324_4e4b2a8f03_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_0331c1a351"
    if not _by_value:
        local_t2p_l1321_25514f801d_0 = local_t2p_l1321_25514f801d_0._value if not local_t2p_l1321_25514f801d_0._state else local_t2p_l1321_25514f801d_0.get()
        local_t2p_l1322_756a391089_1 = local_t2p_l1322_756a391089_1._value if not local_t2p_l1322_756a391089_1._state else local_t2p_l1322_756a391089_1.get()
        local_t2p_l1324_4e4b2a8f03_3 = local_t2p_l1324_4e4b2a8f03_3._value if not local_t2p_l1324_4e4b2a8f03_3._state else local_t2p_l1324_4e4b2a8f03_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_0331c1a351, unit_51fda80c043a, unit_7841458abb62
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_0331c1a351:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_4 as unit_7841458abb62
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_0331c1a351 = True
    try:
        value_5 = local_t2p_l1322_756a391089_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1324_4e4b2a8f03_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1321_25514f801d_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1324_4e4b2a8f03_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l1324_4e4b2a8f03_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_7841458abb62.fn____npm_cache_packages_e149b34141797f1bdf_5ba63935b2(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_a0f1518faa = False
def fn____npm_cache_packages_e149b34141797f1bdf_a0f1518faa(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_a0f1518faa"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_a0f1518faa, unit_73e301235121, unit_c155941f91e8
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_a0f1518faa:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_8 as unit_c155941f91e8
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_a0f1518faa = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_c155941f91e8.fn____npm_cache_packages_e149b34141797f1bdf_8caa43c9c2(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_c155941f91e8.fn____npm_cache_packages_e149b34141797f1bdf_8caa43c9c2, invoke, clone, state._function_code(unit_c155941f91e8.fn____npm_cache_packages_e149b34141797f1bdf_8caa43c9c2), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_api_js:467", "_coercedString", 2.0, "function _coercedString(Class, params) {\n    return new Class(snapshotChecks({ type: \"string\", coerce: true, ...util.normalizeParams(params) }));\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_a58a15057d = False
def fn____npm_cache_packages_e149b34141797f1bdf_a58a15057d(state, local_t2p_l1707_3c87365ab9_0, local_t2p_l1708_1a9188ee38_1, local_t2p_l1709_3be538cd91_2, local_t2p_l1710_9db5d9f9de_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_a58a15057d"
    if not _by_value:
        local_t2p_l1707_3c87365ab9_0 = local_t2p_l1707_3c87365ab9_0._value if not local_t2p_l1707_3c87365ab9_0._state else local_t2p_l1707_3c87365ab9_0.get()
        local_t2p_l1708_1a9188ee38_1 = local_t2p_l1708_1a9188ee38_1._value if not local_t2p_l1708_1a9188ee38_1._state else local_t2p_l1708_1a9188ee38_1.get()
        local_t2p_l1710_9db5d9f9de_3 = local_t2p_l1710_9db5d9f9de_3._value if not local_t2p_l1710_9db5d9f9de_3._state else local_t2p_l1710_9db5d9f9de_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_a58a15057d, unit_51fda80c043a, unit_5f2b0be46afa
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_a58a15057d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_7 as unit_5f2b0be46afa
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_a58a15057d = True
    try:
        value_5 = local_t2p_l1708_1a9188ee38_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1710_9db5d9f9de_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1707_3c87365ab9_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1710_9db5d9f9de_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l1710_9db5d9f9de_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_5f2b0be46afa.fn____npm_cache_packages_e149b34141797f1bdf_2b349bc4bf(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_02ddb57a72 = False
def fn____npm_cache_packages_e149b34141797f1bdf_02ddb57a72(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_02ddb57a72"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_02ddb57a72, unit_73e301235121
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_02ddb57a72:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_02ddb57a72 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return fn____npm_cache_packages_e149b34141797f1bdf_a58a15057d(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_a58a15057d, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_a58a15057d), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_api_js:4987", "_cidrv4", 2.0, "function _cidrv4(Class, params) {\n    return new Class({\n        type: \"string\",\n        format: \"cidrv4\",\n        check: \"string_format\",\n        abort: false,\n        ...util.normalizeParams(params),\n    });\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_fe1ea7e1d9 = False
def fn____npm_cache_packages_e149b34141797f1bdf_fe1ea7e1d9(state, local_t2p_l1735_548abfbf50_0, local_t2p_l1736_d5257b47c1_1, local_t2p_l1737_c8d83a8490_2, local_t2p_l1738_b927b68822_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_fe1ea7e1d9"
    if not _by_value:
        local_t2p_l1735_548abfbf50_0 = local_t2p_l1735_548abfbf50_0._value if not local_t2p_l1735_548abfbf50_0._state else local_t2p_l1735_548abfbf50_0.get()
        local_t2p_l1736_d5257b47c1_1 = local_t2p_l1736_d5257b47c1_1._value if not local_t2p_l1736_d5257b47c1_1._state else local_t2p_l1736_d5257b47c1_1.get()
        local_t2p_l1738_b927b68822_3 = local_t2p_l1738_b927b68822_3._value if not local_t2p_l1738_b927b68822_3._state else local_t2p_l1738_b927b68822_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_fe1ea7e1d9, unit_51fda80c043a, unit_f45ac231a06c
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_fe1ea7e1d9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_d as unit_f45ac231a06c
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_fe1ea7e1d9 = True
    try:
        value_5 = local_t2p_l1736_d5257b47c1_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1738_b927b68822_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1735_548abfbf50_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1738_b927b68822_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l1738_b927b68822_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_f45ac231a06c.fn____npm_cache_packages_e149b34141797f1bdf_dc91eec1ee(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_fe5edfb169 = False
def fn____npm_cache_packages_e149b34141797f1bdf_fe5edfb169(state, local_t2p_l1751_5e65aafe8c_0, local_t2p_l1752_a379a55461_1, local_t2p_l1753_86c471d44f_2, local_t2p_l1754_c6fa8987d4_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_fe5edfb169"
    if not _by_value:
        local_t2p_l1751_5e65aafe8c_0 = local_t2p_l1751_5e65aafe8c_0._value if not local_t2p_l1751_5e65aafe8c_0._state else local_t2p_l1751_5e65aafe8c_0.get()
        local_t2p_l1752_a379a55461_1 = local_t2p_l1752_a379a55461_1._value if not local_t2p_l1752_a379a55461_1._state else local_t2p_l1752_a379a55461_1.get()
        local_t2p_l1754_c6fa8987d4_3 = local_t2p_l1754_c6fa8987d4_3._value if not local_t2p_l1754_c6fa8987d4_3._state else local_t2p_l1754_c6fa8987d4_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_fe5edfb169, unit_135e0e8c269b, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_fe5edfb169:
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_b as unit_135e0e8c269b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_fe5edfb169 = True
    try:
        value_5 = local_t2p_l1752_a379a55461_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1754_c6fa8987d4_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1751_5e65aafe8c_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1754_c6fa8987d4_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l1754_c6fa8987d4_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_135e0e8c269b.fn____npm_cache_packages_e149b34141797f1bdf_b799b10c56(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_50520ad591 = False
def fn____npm_cache_packages_e149b34141797f1bdf_50520ad591(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_50520ad591"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_50520ad591, unit_73e301235121, unit_ee3ad2c3b464
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_50520ad591:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_3 as unit_ee3ad2c3b464
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_50520ad591 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_ee3ad2c3b464.fn____npm_cache_packages_e149b34141797f1bdf_eb7922ae5e(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_ee3ad2c3b464.fn____npm_cache_packages_e149b34141797f1bdf_eb7922ae5e, invoke, clone, state._function_code(unit_ee3ad2c3b464.fn____npm_cache_packages_e149b34141797f1bdf_eb7922ae5e), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_api_js:10141", "_coercedBigint", 2.0, "function _coercedBigint(Class, params) {\n    return new Class({\n        type: \"bigint\",\n        coerce: true,\n        ...util.normalizeParams(params),\n    });\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_91151733af = False
def fn____npm_cache_packages_e149b34141797f1bdf_91151733af(state, local_t2p_l1815_54b1aa7ace_0, local_t2p_l1816_4de8ee08d1_1, local_t2p_l1817_f1d8fe27b6_2, local_t2p_l1818_e739cb0fcb_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_91151733af"
    if not _by_value:
        local_t2p_l1815_54b1aa7ace_0 = local_t2p_l1815_54b1aa7ace_0._value if not local_t2p_l1815_54b1aa7ace_0._state else local_t2p_l1815_54b1aa7ace_0.get()
        local_t2p_l1816_4de8ee08d1_1 = local_t2p_l1816_4de8ee08d1_1._value if not local_t2p_l1816_4de8ee08d1_1._state else local_t2p_l1816_4de8ee08d1_1.get()
        local_t2p_l1818_e739cb0fcb_3 = local_t2p_l1818_e739cb0fcb_3._value if not local_t2p_l1818_e739cb0fcb_3._state else local_t2p_l1818_e739cb0fcb_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_91151733af, unit_51fda80c043a, unit_7841458abb62
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_91151733af:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_4 as unit_7841458abb62
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_91151733af = True
    try:
        value_5 = local_t2p_l1816_4de8ee08d1_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1818_e739cb0fcb_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1815_54b1aa7ace_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1818_e739cb0fcb_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l1818_e739cb0fcb_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_7841458abb62.fn____npm_cache_packages_e149b34141797f1bdf_23d320f1ad(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_bf2be9fffd = False
def fn____npm_cache_packages_e149b34141797f1bdf_bf2be9fffd(state, local_t2p_l1823_5641d3b67c_0, local_t2p_l1824_952d32cf88_1, local_t2p_l1825_e924b29b3d_2, local_t2p_l1826_6cd1953177_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_bf2be9fffd"
    if not _by_value:
        local_t2p_l1823_5641d3b67c_0 = local_t2p_l1823_5641d3b67c_0._value if not local_t2p_l1823_5641d3b67c_0._state else local_t2p_l1823_5641d3b67c_0.get()
        local_t2p_l1824_952d32cf88_1 = local_t2p_l1824_952d32cf88_1._value if not local_t2p_l1824_952d32cf88_1._state else local_t2p_l1824_952d32cf88_1.get()
        local_t2p_l1826_6cd1953177_3 = local_t2p_l1826_6cd1953177_3._value if not local_t2p_l1826_6cd1953177_3._state else local_t2p_l1826_6cd1953177_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_bf2be9fffd, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_bf2be9fffd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_bf2be9fffd = True
    try:
        value_5 = local_t2p_l1824_952d32cf88_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1826_6cd1953177_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1823_5641d3b67c_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1826_6cd1953177_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = fn____npm_cache_packages_e149b34141797f1bdf_82e3cbaf54(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_4f4e731701 = False
def fn____npm_cache_packages_e149b34141797f1bdf_4f4e731701(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_4f4e731701"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_4f4e731701, unit_73e301235121
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_4f4e731701:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_4f4e731701 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return fn____npm_cache_packages_e149b34141797f1bdf_bf2be9fffd(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_bf2be9fffd, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_bf2be9fffd), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_api_js:11416", "_unknown", 1.0, "function _unknown(Class) {\n    return new Class({\n        type: \"unknown\",\n    });\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_871bbc4728 = False
def fn____npm_cache_packages_e149b34141797f1bdf_871bbc4728(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_871bbc4728"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_871bbc4728, unit_73e301235121, unit_d83b3a878cfc
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_871bbc4728:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_6 as unit_d83b3a878cfc
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_871bbc4728 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_d83b3a878cfc.fn____npm_cache_packages_e149b34141797f1bdf_44e521adb9(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_d83b3a878cfc.fn____npm_cache_packages_e149b34141797f1bdf_44e521adb9, invoke, clone, state._function_code(unit_d83b3a878cfc.fn____npm_cache_packages_e149b34141797f1bdf_44e521adb9), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_api_js:12011", "_coercedDate", 2.0, "function _coercedDate(Class, params) {\n    return new Class({\n        type: \"date\",\n        coerce: true,\n        ...util.normalizeParams(params),\n    });\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_45fb3fb029 = False
def fn____npm_cache_packages_e149b34141797f1bdf_45fb3fb029(state, local_t2p_l1863_e76151f006_0, local_t2p_l1864_a067946e3c_1, local_t2p_l1865_3054ec7dc7_2, local_t2p_l1866_e0aae943ee_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_45fb3fb029"
    if not _by_value:
        local_t2p_l1863_e76151f006_0 = local_t2p_l1863_e76151f006_0._value if not local_t2p_l1863_e76151f006_0._state else local_t2p_l1863_e76151f006_0.get()
        local_t2p_l1864_a067946e3c_1 = local_t2p_l1864_a067946e3c_1._value if not local_t2p_l1864_a067946e3c_1._state else local_t2p_l1864_a067946e3c_1.get()
        local_t2p_l1866_e0aae943ee_3 = local_t2p_l1866_e0aae943ee_3._value if not local_t2p_l1866_e0aae943ee_3._state else local_t2p_l1866_e0aae943ee_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_45fb3fb029, unit_51fda80c043a, unit_d83b3a878cfc
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_45fb3fb029:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_6 as unit_d83b3a878cfc
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_45fb3fb029 = True
    try:
        value_5 = local_t2p_l1864_a067946e3c_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1866_e0aae943ee_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1863_e76151f006_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1866_e0aae943ee_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l1866_e0aae943ee_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_d83b3a878cfc.fn____npm_cache_packages_e149b34141797f1bdf_60ebb2e566(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_a57c128785 = False
def fn____npm_cache_packages_e149b34141797f1bdf_a57c128785(state, local_t2p_l1875_b917b22da8_0, local_t2p_l1876_600a8ef9d1_1, local_t2p_l1877_7db9bedb31_2, local_t2p_l1878_8fe7fe1461_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_a57c128785"
    if not _by_value:
        local_t2p_l1875_b917b22da8_0 = local_t2p_l1875_b917b22da8_0._value if not local_t2p_l1875_b917b22da8_0._state else local_t2p_l1875_b917b22da8_0.get()
        local_t2p_l1876_600a8ef9d1_1 = local_t2p_l1876_600a8ef9d1_1._value if not local_t2p_l1876_600a8ef9d1_1._state else local_t2p_l1876_600a8ef9d1_1.get()
        local_t2p_l1878_8fe7fe1461_3 = local_t2p_l1878_8fe7fe1461_3._value if not local_t2p_l1878_8fe7fe1461_3._state else local_t2p_l1878_8fe7fe1461_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_a57c128785, unit_51fda80c043a, unit_c28a3c58d23a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_a57c128785:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_a as unit_c28a3c58d23a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_a57c128785 = True
    try:
        value_5 = local_t2p_l1876_600a8ef9d1_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1878_8fe7fe1461_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1875_b917b22da8_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1878_8fe7fe1461_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l1878_8fe7fe1461_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_c28a3c58d23a.fn____npm_cache_packages_e149b34141797f1bdf_a73058e4c9(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_79a786f41d = False
def fn____npm_cache_packages_e149b34141797f1bdf_79a786f41d(state, local_t2p_l1891_a5f4bf42ff_0, local_t2p_l1892_7e834fefd5_1, local_t2p_l1893_8b144a1ce0_2, local_t2p_l1894_2c10ac8920_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_79a786f41d"
    if not _by_value:
        local_t2p_l1891_a5f4bf42ff_0 = local_t2p_l1891_a5f4bf42ff_0._value if not local_t2p_l1891_a5f4bf42ff_0._state else local_t2p_l1891_a5f4bf42ff_0.get()
        local_t2p_l1892_7e834fefd5_1 = local_t2p_l1892_7e834fefd5_1._value if not local_t2p_l1892_7e834fefd5_1._state else local_t2p_l1892_7e834fefd5_1.get()
        local_t2p_l1894_2c10ac8920_3 = local_t2p_l1894_2c10ac8920_3._value if not local_t2p_l1894_2c10ac8920_3._state else local_t2p_l1894_2c10ac8920_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_79a786f41d, unit_51fda80c043a, unit_c155941f91e8
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_79a786f41d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_8 as unit_c155941f91e8
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_79a786f41d = True
    try:
        value_5 = local_t2p_l1892_7e834fefd5_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1894_2c10ac8920_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1891_a5f4bf42ff_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1894_2c10ac8920_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l1894_2c10ac8920_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_c155941f91e8.fn____npm_cache_packages_e149b34141797f1bdf_514050ec13(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_f9c5f64a80 = False
def fn____npm_cache_packages_e149b34141797f1bdf_f9c5f64a80(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_f9c5f64a80"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_f9c5f64a80, unit_135e0e8c269b, unit_73e301235121
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_f9c5f64a80:
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_b as unit_135e0e8c269b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_f9c5f64a80 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_135e0e8c269b.fn____npm_cache_packages_e149b34141797f1bdf_cd15159d23(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_135e0e8c269b.fn____npm_cache_packages_e149b34141797f1bdf_cd15159d23, invoke, clone, state._function_code(unit_135e0e8c269b.fn____npm_cache_packages_e149b34141797f1bdf_cd15159d23), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_api_js:16657", "_property", 3.0, "function _property(property, schema, params) {\n    return new checks.$ZodCheckProperty({\n        check: \"property\",\n        property,\n        schema,\n        ...util.normalizeParams(params),\n    });\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_addbdb183a = False
def fn____npm_cache_packages_e149b34141797f1bdf_addbdb183a(state, local_t2p_l1995_68253e7ea1_0, local_t2p_l1996_356c446084_1, local_t2p_l1997_acde40acd6_2, local_t2p_l1998_b44d98d499_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_addbdb183a"
    if not _by_value:
        local_t2p_l1995_68253e7ea1_0 = local_t2p_l1995_68253e7ea1_0._value if not local_t2p_l1995_68253e7ea1_0._state else local_t2p_l1995_68253e7ea1_0.get()
        local_t2p_l1996_356c446084_1 = local_t2p_l1996_356c446084_1._value if not local_t2p_l1996_356c446084_1._state else local_t2p_l1996_356c446084_1.get()
        local_t2p_l1998_b44d98d499_3 = local_t2p_l1998_b44d98d499_3._value if not local_t2p_l1998_b44d98d499_3._state else local_t2p_l1998_b44d98d499_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_addbdb183a, unit_51fda80c043a, unit_d970826ea183
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_addbdb183a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_9 as unit_d970826ea183
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_addbdb183a = True
    try:
        value_5 = local_t2p_l1996_356c446084_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1998_b44d98d499_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1995_68253e7ea1_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1998_b44d98d499_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l1998_b44d98d499_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_d970826ea183.fn____npm_cache_packages_e149b34141797f1bdf_c0265740cd(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_5c3b5ddab7 = False
def fn____npm_cache_packages_e149b34141797f1bdf_5c3b5ddab7(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_5c3b5ddab7"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_5c3b5ddab7, unit_5f2b0be46afa, unit_73e301235121
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_5c3b5ddab7:
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_7 as unit_5f2b0be46afa
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_5c3b5ddab7 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_5f2b0be46afa.fn____npm_cache_packages_e149b34141797f1bdf_e93d5e3447(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_5f2b0be46afa.fn____npm_cache_packages_e149b34141797f1bdf_e93d5e3447, invoke, clone, state._function_code(unit_5f2b0be46afa.fn____npm_cache_packages_e149b34141797f1bdf_e93d5e3447), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_api_js:26319", "_stringbool", 2.0, "function _stringbool(Classes, _params) {\n    const params = util.normalizeParams(_params);\n    let truthyArray = params.truthy ?? [\"true\", \"1\", \"yes\", \"on\", \"y\", \"enabled\"];\n    let falsyArray = params.falsy ?? [\"false\", \"0\", \"no\", \"off\", \"n\", \"disabled\"];\n    if (params.case !== \"sensitive\") {\n        truthyArray = truthyArray.map((v) => (typeof v === \"string\" ? v.toLowerCase() : v));\n        falsyArray = falsyArray.map((v) => (typeof v === \"string\" ? v.toLowerCase() : v));\n    }\n    const truthySet = new Set(truthyArray);\n    const falsySet = new Set(falsyArray);\n    const _Codec = Classes.Codec ?? schemas.$ZodCodec;\n    const _Boolean = Classes.Boolean ?? schemas.$ZodBoolean;\n    const _String = Classes.String ?? schemas.$ZodString;\n    const stringSchema = new _String({ type: \"string\", error: params.error });\n    const booleanSchema = new _Boolean({ type: \"boolean\", error: params.error });\n    const codec = new _Codec({\n        type: \"pipe\",\n        in: stringSchema,\n        out: booleanSchema,\n        transform: ((input, payload) => {\n            let data = input;\n            if (params.case !== \"sensitive\")\n                data = data.toLowerCase();\n            if (truthySet.has(data)) {\n                return true;\n            }\n            else if (falsySet.has(data)) {\n                return false;\n            }\n            else {\n                payload.issues.push({\n                    code: \"invalid_value\",\n                    expected: \"stringbool\",\n                    values: [...truthySet, ...falsySet],\n                    input: payload.value,\n                    inst: codec,\n                    continue: false,\n                });\n                return {};\n            }\n        }),\n        reverseTransform: ((input, _payload) => {\n            if (input === true) {\n                return truthyArray[0] || \"true\";\n            }\n            else {\n                return falsyArray[0] || \"false\";\n            }\n        }),\n        error: params.error,\n    });\n    codec._zod.bag.truthy = truthyArray;\n    codec._zod.bag.falsy = falsyArray;\n    codec._zod.bag.case = params.case ?? \"insensitive\";\n    return codec;\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_cf82a6029e = False
def fn____npm_cache_packages_e149b34141797f1bdf_cf82a6029e(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_cf82a6029e"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_cf82a6029e, unit_73e301235121, unit_7841458abb62
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_cf82a6029e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_4 as unit_7841458abb62
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_cf82a6029e = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_7841458abb62.fn____npm_cache_packages_e149b34141797f1bdf_a857f138fd(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_7841458abb62.fn____npm_cache_packages_e149b34141797f1bdf_a857f138fd, invoke, clone, state._function_code(unit_7841458abb62.fn____npm_cache_packages_e149b34141797f1bdf_a857f138fd), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_api_js:28513", "_stringFormat", 3.0, "function _stringFormat(Class, format, fnOrRegex, _params = {}) {\n    const params = util.normalizeParams(_params);\n    const def = {\n        check: \"string_format\",\n        type: \"string\",\n        format,\n        fn: typeof fnOrRegex === \"function\" ? fnOrRegex : (val) => fnOrRegex.test(val),\n        ...params,\n    };\n    if (fnOrRegex instanceof RegExp) {\n        def.pattern = fnOrRegex;\n    }\n    const inst = new Class(def);\n    return inst;\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value
