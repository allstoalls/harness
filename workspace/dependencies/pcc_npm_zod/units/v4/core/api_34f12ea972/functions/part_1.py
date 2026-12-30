# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_d70f889ec9 = False
def fn____npm_cache_packages_e149b34141797f1bdf_d70f889ec9(state, local_t2p_l88_53a4f681e3_0, local_t2p_l89_8ab40717a2_1, local_t2p_l90_7eadb0def4_2, local_t2p_l91_73f9084c56_3, local_t2p_l92_887e886a3b_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d70f889ec9"
    if not _by_value:
        local_t2p_l91_73f9084c56_3 = local_t2p_l91_73f9084c56_3._value if not local_t2p_l91_73f9084c56_3._state else local_t2p_l91_73f9084c56_3.get()
        local_t2p_l92_887e886a3b_4 = local_t2p_l92_887e886a3b_4._value if not local_t2p_l92_887e886a3b_4._state else local_t2p_l92_887e886a3b_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d70f889ec9, unit_232313f05355, unit_27fa1200fdb8, unit_51fda80c043a, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d70f889ec9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d70f889ec9 = True
    try:
        value_6 = local_t2p_l91_73f9084c56_3
        value_7 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l93_bae8f70828_7 = value_7
        value_9 = local_t2p_l93_bae8f70828_7
        value_10 = "string"
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
        value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_9, "type", value_11, True)
        value_13 = local_t2p_l93_bae8f70828_7
        value_14 = "uuid"
        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_14,))
        value_16 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_13, "format", value_15, True)
        value_17 = local_t2p_l93_bae8f70828_7
        value_18 = "string_format"
        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_18,))
        value_20 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_17, "check", value_19, True)
        value_21 = local_t2p_l93_bae8f70828_7
        value_22 = False
        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_22,))
        value_24 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_21, "abort", value_23, True)
        value_25 = local_t2p_l93_bae8f70828_7
        value_26 = "v7"
        value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_26,))
        value_28 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_25, "version", value_27, True)
        value_29 = local_t2p_l93_bae8f70828_7
        value_30 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
        value_30 = value_30._value if not value_30._state else value_30.get()
        value_31 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_30, True)
        local_t2p_l94_457d2acd90_31 = value_31
        value_33 = local_t2p_l94_457d2acd90_31
        value_34 = "normalizeParams"
        value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_34,))
        value_36 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_33, value_35, True)
        local_t2p_l95_83189293b8_36 = value_36
        value_38 = local_t2p_l94_457d2acd90_31
        value_39 = local_t2p_l95_83189293b8_36
        value_40 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_38, value_39, True)
        local_t2p_l96_15cb31a92e_40 = value_40
        value_42 = local_t2p_l96_15cb31a92e_40
        value_43 = local_t2p_l94_457d2acd90_31
        value_44 = local_t2p_l95_83189293b8_36
        value_45 = local_t2p_l92_887e886a3b_4
        value_46 = _Cell(value_45)
        value_47 = _Vector([value_46], 1)
        local_t2p_l97_710aa6b62f_47 = _Cell(value_47)
        value_49 = local_t2p_l97_710aa6b62f_47
        value_50 = value_49
        value_51 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_42, value_43, value_44, value_50, True)
        value_52 = value_51
        value_53 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367(state, value_29, value_52, True)
        value_54 = local_t2p_l93_bae8f70828_7
        value_55 = value_54
        value_56 = _Cell(value_55)
        value_57 = _Vector([value_56], 1)
        local_t2p_l98_fb80d8a83a_57 = _Cell(value_57)
        value_59 = local_t2p_l98_fb80d8a83a_57
        value_60 = value_59
        value_61 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_6, value_60, True)
        return value_61
        value_62 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_62
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_5bfe6577a7 = False
def fn____npm_cache_packages_e149b34141797f1bdf_5bfe6577a7(state, local_t2p_l389_3da7494dc8_0, local_t2p_l390_a7b6cdc305_1, local_t2p_l391_0a6d4143c5_2, local_t2p_l392_0156687b58_3, local_t2p_l393_684f42a4bb_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_5bfe6577a7"
    if not _by_value:
        local_t2p_l392_0156687b58_3 = local_t2p_l392_0156687b58_3._value if not local_t2p_l392_0156687b58_3._state else local_t2p_l392_0156687b58_3.get()
        local_t2p_l393_684f42a4bb_4 = local_t2p_l393_684f42a4bb_4._value if not local_t2p_l393_684f42a4bb_4._state else local_t2p_l393_684f42a4bb_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_5bfe6577a7, unit_232313f05355, unit_27fa1200fdb8, unit_51fda80c043a, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_5bfe6577a7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_5bfe6577a7 = True
    try:
        value_6 = local_t2p_l392_0156687b58_3
        value_7 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l394_ee865972b1_7 = value_7
        value_9 = local_t2p_l394_ee865972b1_7
        value_10 = "number"
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
        value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_9, "type", value_11, True)
        value_13 = local_t2p_l394_ee865972b1_7
        value_14 = "number_format"
        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_14,))
        value_16 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_13, "check", value_15, True)
        value_17 = local_t2p_l394_ee865972b1_7
        value_18 = False
        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_18,))
        value_20 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_17, "abort", value_19, True)
        value_21 = local_t2p_l394_ee865972b1_7
        value_22 = "float32"
        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_22,))
        value_24 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_21, "format", value_23, True)
        value_25 = local_t2p_l394_ee865972b1_7
        value_26 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
        value_26 = value_26._value if not value_26._state else value_26.get()
        value_27 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_26, True)
        local_t2p_l395_a63f6b0a08_27 = value_27
        value_29 = local_t2p_l395_a63f6b0a08_27
        value_30 = "normalizeParams"
        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_30,))
        value_32 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_29, value_31, True)
        local_t2p_l396_9ca710b6bd_32 = value_32
        value_34 = local_t2p_l395_a63f6b0a08_27
        value_35 = local_t2p_l396_9ca710b6bd_32
        value_36 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_34, value_35, True)
        local_t2p_l397_42544d1d8d_36 = value_36
        value_38 = local_t2p_l397_42544d1d8d_36
        value_39 = local_t2p_l395_a63f6b0a08_27
        value_40 = local_t2p_l396_9ca710b6bd_32
        value_41 = local_t2p_l393_684f42a4bb_4
        value_42 = _Cell(value_41)
        value_43 = _Vector([value_42], 1)
        local_t2p_l398_6356d2a8f4_43 = _Cell(value_43)
        value_45 = local_t2p_l398_6356d2a8f4_43
        value_46 = value_45
        value_47 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_38, value_39, value_40, value_46, True)
        value_48 = value_47
        value_49 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367(state, value_25, value_48, True)
        value_50 = local_t2p_l394_ee865972b1_7
        value_51 = value_50
        value_52 = _Cell(value_51)
        value_53 = _Vector([value_52], 1)
        local_t2p_l399_3667e9a70a_53 = _Cell(value_53)
        value_55 = local_t2p_l399_3667e9a70a_53
        value_56 = value_55
        value_57 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_6, value_56, True)
        return value_57
        value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_58
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_681213b30b = False
def fn____npm_cache_packages_e149b34141797f1bdf_681213b30b(state, local_t2p_l719_923b901014_0, local_t2p_l720_5eb1284116_1, local_t2p_l721_7cc20d5e03_2, local_t2p_l722_eadf510c11_3, local_t2p_l723_b1605f31d7_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_681213b30b"
    if not _by_value:
        local_t2p_l722_eadf510c11_3 = local_t2p_l722_eadf510c11_3._value if not local_t2p_l722_eadf510c11_3._state else local_t2p_l722_eadf510c11_3.get()
        local_t2p_l723_b1605f31d7_4 = local_t2p_l723_b1605f31d7_4._value if not local_t2p_l723_b1605f31d7_4._state else local_t2p_l723_b1605f31d7_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_681213b30b, unit_232313f05355, unit_27fa1200fdb8, unit_51fda80c043a, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_cf0af30de88f, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_681213b30b:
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
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_681213b30b = True
    try:
        value_6 = state.global____npm_cache_packages_e149b34141797f1bdf_8c89678a12
        value_6 = value_6._value if not value_6._state else value_6.get()
        value_7 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_6, True)
        value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_7, "$ZodCheckMinLength", True)
        value_9 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l724_f6c3da6884_9 = value_9
        value_11 = local_t2p_l724_f6c3da6884_9
        value_12 = "min_length"
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
        value_14 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_11, "check", value_13, True)
        value_15 = local_t2p_l724_f6c3da6884_9
        value_16 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
        value_16 = value_16._value if not value_16._state else value_16.get()
        value_17 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_16, True)
        local_t2p_l725_4c74794d5e_17 = value_17
        value_19 = local_t2p_l725_4c74794d5e_17
        value_20 = "normalizeParams"
        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_20,))
        value_22 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_19, value_21, True)
        local_t2p_l726_e7c44aaf9c_22 = value_22
        value_24 = local_t2p_l725_4c74794d5e_17
        value_25 = local_t2p_l726_e7c44aaf9c_22
        value_26 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_24, value_25, True)
        local_t2p_l727_e2574c6b2b_26 = value_26
        value_28 = local_t2p_l727_e2574c6b2b_26
        value_29 = local_t2p_l725_4c74794d5e_17
        value_30 = local_t2p_l726_e7c44aaf9c_22
        value_31 = local_t2p_l723_b1605f31d7_4
        value_32 = _Cell(value_31)
        value_33 = _Vector([value_32], 1)
        local_t2p_l728_caa1846780_33 = _Cell(value_33)
        value_35 = local_t2p_l728_caa1846780_33
        value_36 = value_35
        value_37 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_28, value_29, value_30, value_36, True)
        value_38 = value_37
        value_39 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367(state, value_15, value_38, True)
        value_40 = local_t2p_l724_f6c3da6884_9
        value_41 = local_t2p_l722_eadf510c11_3
        value_42 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_40, "minimum", value_41, True)
        value_43 = local_t2p_l724_f6c3da6884_9
        value_44 = value_43
        value_45 = _Cell(value_44)
        value_46 = _Vector([value_45], 1)
        local_t2p_l729_b24802e782_46 = _Cell(value_46)
        value_48 = local_t2p_l729_b24802e782_46
        value_49 = value_48
        value_50 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_8, value_49, True)
        return value_50
        value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_51
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_0222281805 = False
def fn____npm_cache_packages_e149b34141797f1bdf_0222281805(state, local_t2p_l783_2669cbf378_0, local_t2p_l784_c1f4f6aa18_1, local_t2p_l785_e1d90031cb_2, local_t2p_l786_6ad99cade3_3, local_t2p_l787_046bc2e8f1_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_0222281805"
    if not _by_value:
        local_t2p_l786_6ad99cade3_3 = local_t2p_l786_6ad99cade3_3._value if not local_t2p_l786_6ad99cade3_3._state else local_t2p_l786_6ad99cade3_3.get()
        local_t2p_l787_046bc2e8f1_4 = local_t2p_l787_046bc2e8f1_4._value if not local_t2p_l787_046bc2e8f1_4._state else local_t2p_l787_046bc2e8f1_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_0222281805, unit_232313f05355, unit_27fa1200fdb8, unit_51fda80c043a, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_cf0af30de88f, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_0222281805:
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
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_0222281805 = True
    try:
        value_6 = state.global____npm_cache_packages_e149b34141797f1bdf_8c89678a12
        value_6 = value_6._value if not value_6._state else value_6.get()
        value_7 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_6, True)
        value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_7, "$ZodCheckStartsWith", True)
        value_9 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l788_cc7389185a_9 = value_9
        value_11 = local_t2p_l788_cc7389185a_9
        value_12 = "string_format"
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
        value_14 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_11, "check", value_13, True)
        value_15 = local_t2p_l788_cc7389185a_9
        value_16 = "starts_with"
        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_16,))
        value_18 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_15, "format", value_17, True)
        value_19 = local_t2p_l788_cc7389185a_9
        value_20 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
        value_20 = value_20._value if not value_20._state else value_20.get()
        value_21 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_20, True)
        local_t2p_l789_b9b5eeef75_21 = value_21
        value_23 = local_t2p_l789_b9b5eeef75_21
        value_24 = "normalizeParams"
        value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_24,))
        value_26 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_23, value_25, True)
        local_t2p_l790_c854a6275b_26 = value_26
        value_28 = local_t2p_l789_b9b5eeef75_21
        value_29 = local_t2p_l790_c854a6275b_26
        value_30 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_28, value_29, True)
        local_t2p_l791_77a3dcc44d_30 = value_30
        value_32 = local_t2p_l791_77a3dcc44d_30
        value_33 = local_t2p_l789_b9b5eeef75_21
        value_34 = local_t2p_l790_c854a6275b_26
        value_35 = local_t2p_l787_046bc2e8f1_4
        value_36 = _Cell(value_35)
        value_37 = _Vector([value_36], 1)
        local_t2p_l792_e80decd9ae_37 = _Cell(value_37)
        value_39 = local_t2p_l792_e80decd9ae_37
        value_40 = value_39
        value_41 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_32, value_33, value_34, value_40, True)
        value_42 = value_41
        value_43 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367(state, value_19, value_42, True)
        value_44 = local_t2p_l788_cc7389185a_9
        value_45 = local_t2p_l786_6ad99cade3_3
        value_46 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_44, "prefix", value_45, True)
        value_47 = local_t2p_l788_cc7389185a_9
        value_48 = value_47
        value_49 = _Cell(value_48)
        value_50 = _Vector([value_49], 1)
        local_t2p_l793_344a959441_50 = _Cell(value_50)
        value_52 = local_t2p_l793_344a959441_50
        value_53 = value_52
        value_54 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_8, value_53, True)
        return value_54
        value_55 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_55
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_4ce1a77c80 = False
def fn____npm_cache_packages_e149b34141797f1bdf_4ce1a77c80(state, local_t2p_l952_472874aa9d_0, local_t2p_l953_200146000a_1, local_t2p_l954_f29885f9c6_2, local_t2p_l955_ed4038ec66_3, local_t2p_l956_b36f784e82_4, local_t2p_l957_c869e195b8_5, local_t2p_l958_98f1915cd5_6, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_4ce1a77c80"
    if not _by_value:
        local_t2p_l955_ed4038ec66_3 = local_t2p_l955_ed4038ec66_3._value if not local_t2p_l955_ed4038ec66_3._state else local_t2p_l955_ed4038ec66_3.get()
        local_t2p_l956_b36f784e82_4 = local_t2p_l956_b36f784e82_4._value if not local_t2p_l956_b36f784e82_4._state else local_t2p_l956_b36f784e82_4.get()
        local_t2p_l957_c869e195b8_5 = local_t2p_l957_c869e195b8_5._value if not local_t2p_l957_c869e195b8_5._state else local_t2p_l957_c869e195b8_5.get()
        local_t2p_l958_98f1915cd5_6 = local_t2p_l958_98f1915cd5_6._value if not local_t2p_l958_98f1915cd5_6._state else local_t2p_l958_98f1915cd5_6.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_4ce1a77c80, unit_232313f05355, unit_27fa1200fdb8, unit_51fda80c043a, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_4ce1a77c80:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_4ce1a77c80 = True
    try:
        value_8 = local_t2p_l955_ed4038ec66_3
        value_9 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l959_2bb5b029e5_9 = value_9
        value_11 = local_t2p_l959_2bb5b029e5_9
        value_12 = "map"
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
        value_14 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_11, "type", value_13, True)
        value_15 = local_t2p_l959_2bb5b029e5_9
        value_16 = local_t2p_l956_b36f784e82_4
        value_17 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_15, "keyType", value_16, True)
        value_18 = local_t2p_l959_2bb5b029e5_9
        value_19 = local_t2p_l957_c869e195b8_5
        value_20 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_18, "valueType", value_19, True)
        value_21 = local_t2p_l959_2bb5b029e5_9
        value_22 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
        value_22 = value_22._value if not value_22._state else value_22.get()
        value_23 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_22, True)
        local_t2p_l960_822107ecc4_23 = value_23
        value_25 = local_t2p_l960_822107ecc4_23
        value_26 = "normalizeParams"
        value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_26,))
        value_28 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_25, value_27, True)
        local_t2p_l961_2d46d8b4ae_28 = value_28
        value_30 = local_t2p_l960_822107ecc4_23
        value_31 = local_t2p_l961_2d46d8b4ae_28
        value_32 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_30, value_31, True)
        local_t2p_l962_0bd80b9ec5_32 = value_32
        value_34 = local_t2p_l962_0bd80b9ec5_32
        value_35 = local_t2p_l960_822107ecc4_23
        value_36 = local_t2p_l961_2d46d8b4ae_28
        value_37 = local_t2p_l958_98f1915cd5_6
        value_38 = _Cell(value_37)
        value_39 = _Vector([value_38], 1)
        local_t2p_l963_56f6105e34_39 = _Cell(value_39)
        value_41 = local_t2p_l963_56f6105e34_39
        value_42 = value_41
        value_43 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_34, value_35, value_36, value_42, True)
        value_44 = value_43
        value_45 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367(state, value_21, value_44, True)
        value_46 = local_t2p_l959_2bb5b029e5_9
        value_47 = value_46
        value_48 = _Cell(value_47)
        value_49 = _Vector([value_48], 1)
        local_t2p_l964_7a71a6f838_49 = _Cell(value_49)
        value_51 = local_t2p_l964_7a71a6f838_49
        value_52 = value_51
        value_53 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_8, value_52, True)
        return value_53
        value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_54
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_7ca91c3ef7 = False
def fn____npm_cache_packages_e149b34141797f1bdf_7ca91c3ef7(state, local_t2p_l1117_af23be2dfd_0, local_t2p_l1118_aebb9bd0d5_1, local_t2p_l1119_a7f4635d43_2, local_t2p_l1120_c39107b961_3, local_t2p_l1121_bb05cbfa67_4, local_t2p_l1122_b3c1f89f72_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_7ca91c3ef7"
    if not _by_value:
        local_t2p_l1120_c39107b961_3 = local_t2p_l1120_c39107b961_3._value if not local_t2p_l1120_c39107b961_3._state else local_t2p_l1120_c39107b961_3.get()
        local_t2p_l1121_bb05cbfa67_4 = local_t2p_l1121_bb05cbfa67_4._value if not local_t2p_l1121_bb05cbfa67_4._state else local_t2p_l1121_bb05cbfa67_4.get()
        local_t2p_l1122_b3c1f89f72_5 = local_t2p_l1122_b3c1f89f72_5._value if not local_t2p_l1122_b3c1f89f72_5._state else local_t2p_l1122_b3c1f89f72_5.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_7ca91c3ef7, unit_232313f05355, unit_27fa1200fdb8, unit_51fda80c043a, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_7ca91c3ef7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_7ca91c3ef7 = True
    try:
        value_7 = local_t2p_l1120_c39107b961_3
        value_8 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l1123_ac5b5e871f_8 = value_8
        value_10 = local_t2p_l1123_ac5b5e871f_8
        value_11 = "template_literal"
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
        value_13 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_10, "type", value_12, True)
        value_14 = local_t2p_l1123_ac5b5e871f_8
        value_15 = local_t2p_l1121_bb05cbfa67_4
        value_16 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_14, "parts", value_15, True)
        value_17 = local_t2p_l1123_ac5b5e871f_8
        value_18 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
        value_18 = value_18._value if not value_18._state else value_18.get()
        value_19 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_18, True)
        local_t2p_l1124_23445257a5_19 = value_19
        value_21 = local_t2p_l1124_23445257a5_19
        value_22 = "normalizeParams"
        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_22,))
        value_24 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_21, value_23, True)
        local_t2p_l1125_d5b13939e9_24 = value_24
        value_26 = local_t2p_l1124_23445257a5_19
        value_27 = local_t2p_l1125_d5b13939e9_24
        value_28 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_26, value_27, True)
        local_t2p_l1126_0bb08889cf_28 = value_28
        value_30 = local_t2p_l1126_0bb08889cf_28
        value_31 = local_t2p_l1124_23445257a5_19
        value_32 = local_t2p_l1125_d5b13939e9_24
        value_33 = local_t2p_l1122_b3c1f89f72_5
        value_34 = _Cell(value_33)
        value_35 = _Vector([value_34], 1)
        local_t2p_l1127_4f25995696_35 = _Cell(value_35)
        value_37 = local_t2p_l1127_4f25995696_35
        value_38 = value_37
        value_39 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_30, value_31, value_32, value_38, True)
        value_40 = value_39
        value_41 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367(state, value_17, value_40, True)
        value_42 = local_t2p_l1123_ac5b5e871f_8
        value_43 = value_42
        value_44 = _Cell(value_43)
        value_45 = _Vector([value_44], 1)
        local_t2p_l1128_a1f5f07b7e_45 = _Cell(value_45)
        value_47 = local_t2p_l1128_a1f5f07b7e_45
        value_48 = value_47
        value_49 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_7, value_48, True)
        return value_49
        value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_50
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_19f938ebf3 = False
def fn____npm_cache_packages_e149b34141797f1bdf_19f938ebf3(state, local_t2p_l1375_ec670c2adc_0, local_t2p_l1376_1843ceeb01_1, local_t2p_l1377_36a11e78b3_2, local_t2p_l1378_074fdf6454_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_19f938ebf3"
    if not _by_value:
        local_t2p_l1375_ec670c2adc_0 = local_t2p_l1375_ec670c2adc_0._value if not local_t2p_l1375_ec670c2adc_0._state else local_t2p_l1375_ec670c2adc_0.get()
        local_t2p_l1376_1843ceeb01_1 = local_t2p_l1376_1843ceeb01_1._value if not local_t2p_l1376_1843ceeb01_1._state else local_t2p_l1376_1843ceeb01_1.get()
        local_t2p_l1378_074fdf6454_3 = local_t2p_l1378_074fdf6454_3._value if not local_t2p_l1378_074fdf6454_3._state else local_t2p_l1378_074fdf6454_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_19f938ebf3, unit_51fda80c043a, unit_d970826ea183
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_19f938ebf3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_9 as unit_d970826ea183
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_19f938ebf3 = True
    try:
        value_5 = local_t2p_l1378_074fdf6454_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1375_ec670c2adc_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1376_1843ceeb01_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1378_074fdf6454_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_d970826ea183.fn____npm_cache_packages_e149b34141797f1bdf_5beff70c36(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_42ffe090f4 = False
def fn____npm_cache_packages_e149b34141797f1bdf_42ffe090f4(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_42ffe090f4"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_42ffe090f4, unit_73e301235121, unit_c155941f91e8
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_42ffe090f4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_8 as unit_c155941f91e8
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_42ffe090f4 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_c155941f91e8.fn____npm_cache_packages_e149b34141797f1bdf_3af570a9a3(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_c155941f91e8.fn____npm_cache_packages_e149b34141797f1bdf_3af570a9a3, invoke, clone, state._function_code(unit_c155941f91e8.fn____npm_cache_packages_e149b34141797f1bdf_3af570a9a3), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_api_js:309", "_string", 2.0, "function _string(Class, params) {\n    return new Class(snapshotChecks({ type: \"string\", ...util.normalizeParams(params) }));\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_7933f099c2 = False
def fn____npm_cache_packages_e149b34141797f1bdf_7933f099c2(state, local_t2p_l1643_d4ad2a95d2_0, local_t2p_l1644_911c238d9f_1, local_t2p_l1645_351ce8d156_2, local_t2p_l1646_078e8ba391_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_7933f099c2"
    if not _by_value:
        local_t2p_l1643_d4ad2a95d2_0 = local_t2p_l1643_d4ad2a95d2_0._value if not local_t2p_l1643_d4ad2a95d2_0._state else local_t2p_l1643_d4ad2a95d2_0.get()
        local_t2p_l1644_911c238d9f_1 = local_t2p_l1644_911c238d9f_1._value if not local_t2p_l1644_911c238d9f_1._state else local_t2p_l1644_911c238d9f_1.get()
        local_t2p_l1646_078e8ba391_3 = local_t2p_l1646_078e8ba391_3._value if not local_t2p_l1646_078e8ba391_3._state else local_t2p_l1646_078e8ba391_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_7933f099c2, unit_51fda80c043a, unit_5f2b0be46afa
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_7933f099c2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_7 as unit_5f2b0be46afa
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_7933f099c2 = True
    try:
        value_5 = local_t2p_l1644_911c238d9f_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1646_078e8ba391_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1643_d4ad2a95d2_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1646_078e8ba391_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l1646_078e8ba391_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_5f2b0be46afa.fn____npm_cache_packages_e149b34141797f1bdf_27d29eb045(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_9341504854 = False
def fn____npm_cache_packages_e149b34141797f1bdf_9341504854(state, local_t2p_l1687_333aa36c35_0, local_t2p_l1688_0a5879c86c_1, local_t2p_l1689_c3f853fbdd_2, local_t2p_l1690_235914cbbd_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_9341504854"
    if not _by_value:
        local_t2p_l1687_333aa36c35_0 = local_t2p_l1687_333aa36c35_0._value if not local_t2p_l1687_333aa36c35_0._state else local_t2p_l1687_333aa36c35_0.get()
        local_t2p_l1688_0a5879c86c_1 = local_t2p_l1688_0a5879c86c_1._value if not local_t2p_l1688_0a5879c86c_1._state else local_t2p_l1688_0a5879c86c_1.get()
        local_t2p_l1690_235914cbbd_3 = local_t2p_l1690_235914cbbd_3._value if not local_t2p_l1690_235914cbbd_3._state else local_t2p_l1690_235914cbbd_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_9341504854, unit_51fda80c043a, unit_5f2b0be46afa
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_9341504854:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_7 as unit_5f2b0be46afa
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_9341504854 = True
    try:
        value_5 = local_t2p_l1688_0a5879c86c_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1690_235914cbbd_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1687_333aa36c35_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1690_235914cbbd_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l1690_235914cbbd_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_5f2b0be46afa.fn____npm_cache_packages_e149b34141797f1bdf_7a250c0c04(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_a62c3baf1d = False
def fn____npm_cache_packages_e149b34141797f1bdf_a62c3baf1d(state, local_t2p_l1695_0aae7a2891_0, local_t2p_l1696_7c082f9cd6_1, local_t2p_l1697_c311290fba_2, local_t2p_l1698_874b103f2b_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_a62c3baf1d"
    if not _by_value:
        local_t2p_l1695_0aae7a2891_0 = local_t2p_l1695_0aae7a2891_0._value if not local_t2p_l1695_0aae7a2891_0._state else local_t2p_l1695_0aae7a2891_0.get()
        local_t2p_l1696_7c082f9cd6_1 = local_t2p_l1696_7c082f9cd6_1._value if not local_t2p_l1696_7c082f9cd6_1._state else local_t2p_l1696_7c082f9cd6_1.get()
        local_t2p_l1698_874b103f2b_3 = local_t2p_l1698_874b103f2b_3._value if not local_t2p_l1698_874b103f2b_3._state else local_t2p_l1698_874b103f2b_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_a62c3baf1d, unit_51fda80c043a, unit_c155941f91e8
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_a62c3baf1d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_8 as unit_c155941f91e8
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_a62c3baf1d = True
    try:
        value_5 = local_t2p_l1696_7c082f9cd6_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1698_874b103f2b_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1695_0aae7a2891_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1698_874b103f2b_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l1698_874b103f2b_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_c155941f91e8.fn____npm_cache_packages_e149b34141797f1bdf_56caf37776(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_7dd42c476d = False
def fn____npm_cache_packages_e149b34141797f1bdf_7dd42c476d(state, local_t2p_l1711_eff5b67206_0, local_t2p_l1712_3c4a552f24_1, local_t2p_l1713_0e73cc2573_2, local_t2p_l1714_0656b8ade9_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_7dd42c476d"
    if not _by_value:
        local_t2p_l1711_eff5b67206_0 = local_t2p_l1711_eff5b67206_0._value if not local_t2p_l1711_eff5b67206_0._state else local_t2p_l1711_eff5b67206_0.get()
        local_t2p_l1712_3c4a552f24_1 = local_t2p_l1712_3c4a552f24_1._value if not local_t2p_l1712_3c4a552f24_1._state else local_t2p_l1712_3c4a552f24_1.get()
        local_t2p_l1714_0656b8ade9_3 = local_t2p_l1714_0656b8ade9_3._value if not local_t2p_l1714_0656b8ade9_3._state else local_t2p_l1714_0656b8ade9_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_7dd42c476d, unit_51fda80c043a, unit_c28a3c58d23a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_7dd42c476d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_a as unit_c28a3c58d23a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_7dd42c476d = True
    try:
        value_5 = local_t2p_l1712_3c4a552f24_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1714_0656b8ade9_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1711_eff5b67206_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1714_0656b8ade9_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l1714_0656b8ade9_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_c28a3c58d23a.fn____npm_cache_packages_e149b34141797f1bdf_733e8db290(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_6e81fc6cd0 = False
def fn____npm_cache_packages_e149b34141797f1bdf_6e81fc6cd0(state, local_t2p_l1731_c24e0893ea_0, local_t2p_l1732_87c7f8248c_1, local_t2p_l1733_9f592727ef_2, local_t2p_l1734_7752b93034_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_6e81fc6cd0"
    if not _by_value:
        local_t2p_l1731_c24e0893ea_0 = local_t2p_l1731_c24e0893ea_0._value if not local_t2p_l1731_c24e0893ea_0._state else local_t2p_l1731_c24e0893ea_0.get()
        local_t2p_l1732_87c7f8248c_1 = local_t2p_l1732_87c7f8248c_1._value if not local_t2p_l1732_87c7f8248c_1._state else local_t2p_l1732_87c7f8248c_1.get()
        local_t2p_l1734_7752b93034_3 = local_t2p_l1734_7752b93034_3._value if not local_t2p_l1734_7752b93034_3._state else local_t2p_l1734_7752b93034_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_6e81fc6cd0, unit_51fda80c043a, unit_5f2b0be46afa
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_6e81fc6cd0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_7 as unit_5f2b0be46afa
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_6e81fc6cd0 = True
    try:
        value_5 = local_t2p_l1732_87c7f8248c_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1734_7752b93034_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1731_c24e0893ea_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1734_7752b93034_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l1734_7752b93034_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_5f2b0be46afa.fn____npm_cache_packages_e149b34141797f1bdf_6c2d9a4d35(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_0e28ab88db = False
def fn____npm_cache_packages_e149b34141797f1bdf_0e28ab88db(state, local_t2p_l1759_d77ab98d2b_0, local_t2p_l1760_a56754c5c5_1, local_t2p_l1761_226bbb179e_2, local_t2p_l1762_7b5c061821_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_0e28ab88db"
    if not _by_value:
        local_t2p_l1759_d77ab98d2b_0 = local_t2p_l1759_d77ab98d2b_0._value if not local_t2p_l1759_d77ab98d2b_0._state else local_t2p_l1759_d77ab98d2b_0.get()
        local_t2p_l1760_a56754c5c5_1 = local_t2p_l1760_a56754c5c5_1._value if not local_t2p_l1760_a56754c5c5_1._state else local_t2p_l1760_a56754c5c5_1.get()
        local_t2p_l1762_7b5c061821_3 = local_t2p_l1762_7b5c061821_3._value if not local_t2p_l1762_7b5c061821_3._state else local_t2p_l1762_7b5c061821_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_0e28ab88db, unit_51fda80c043a, unit_5f2b0be46afa
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_0e28ab88db:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_7 as unit_5f2b0be46afa
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_0e28ab88db = True
    try:
        value_5 = local_t2p_l1760_a56754c5c5_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1762_7b5c061821_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1759_d77ab98d2b_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1762_7b5c061821_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l1762_7b5c061821_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_5f2b0be46afa.fn____npm_cache_packages_e149b34141797f1bdf_d7c2b225b5(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_3e8d8d3bf6 = False
def fn____npm_cache_packages_e149b34141797f1bdf_3e8d8d3bf6(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_3e8d8d3bf6"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_3e8d8d3bf6, unit_73e301235121, unit_c5833279ab71
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_3e8d8d3bf6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_2 as unit_c5833279ab71
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_3e8d8d3bf6 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_c5833279ab71.fn____npm_cache_packages_e149b34141797f1bdf_e7b9902d2a(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_c5833279ab71.fn____npm_cache_packages_e149b34141797f1bdf_e7b9902d2a, invoke, clone, state._function_code(unit_c5833279ab71.fn____npm_cache_packages_e149b34141797f1bdf_e7b9902d2a), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_api_js:11532", "_never", 2.0, "function _never(Class, params) {\n    return new Class({\n        type: \"never\",\n        ...util.normalizeParams(params),\n    });\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_45aa243f30 = False
def fn____npm_cache_packages_e149b34141797f1bdf_45aa243f30(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_45aa243f30"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_45aa243f30, unit_73e301235121, unit_997d38d68e54
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_45aa243f30:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_c as unit_997d38d68e54
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_45aa243f30 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_997d38d68e54.fn____npm_cache_packages_e149b34141797f1bdf_45fb3fb029(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_997d38d68e54.fn____npm_cache_packages_e149b34141797f1bdf_45fb3fb029, invoke, clone, state._function_code(unit_997d38d68e54.fn____npm_cache_packages_e149b34141797f1bdf_45fb3fb029), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_api_js:13804", "_multipleOf", 2.0, "function _multipleOf(value, params) {\n    return new checks.$ZodCheckMultipleOf({\n        check: \"multiple_of\",\n        ...util.normalizeParams(params),\n        value,\n    });\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_1c88d8807f = False
def fn____npm_cache_packages_e149b34141797f1bdf_1c88d8807f(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1c88d8807f"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_1c88d8807f, unit_0cabd0e8d364, unit_73e301235121
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_1c88d8807f:
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_0 as unit_0cabd0e8d364
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_1c88d8807f = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_0cabd0e8d364.fn____npm_cache_packages_e149b34141797f1bdf_fd8db6044b(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_0cabd0e8d364.fn____npm_cache_packages_e149b34141797f1bdf_fd8db6044b, invoke, clone, state._function_code(unit_0cabd0e8d364.fn____npm_cache_packages_e149b34141797f1bdf_fd8db6044b), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_api_js:15061", "_length", 2.0, "function _length(length, params) {\n    return new checks.$ZodCheckLengthEquals({\n        check: \"length_equals\",\n        ...util.normalizeParams(params),\n        length,\n    });\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_c98edaab89 = False
def fn____npm_cache_packages_e149b34141797f1bdf_c98edaab89(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_c98edaab89"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_c98edaab89, unit_73e301235121, unit_d970826ea183
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_c98edaab89:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_9 as unit_d970826ea183
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_c98edaab89 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_d970826ea183.fn____npm_cache_packages_e149b34141797f1bdf_60254ebc46(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_d970826ea183.fn____npm_cache_packages_e149b34141797f1bdf_60254ebc46, invoke, clone, state._function_code(unit_d970826ea183.fn____npm_cache_packages_e149b34141797f1bdf_60254ebc46), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_api_js:22047", "_default", 3.0, "function _default(Class, innerType, defaultValue) {\n    return new Class({\n        type: \"default\",\n        innerType,\n        get defaultValue() {\n            return typeof defaultValue === \"function\" ? defaultValue() : util.shallowClone(defaultValue);\n        },\n    });\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_6a89d08f9a = False
def fn____npm_cache_packages_e149b34141797f1bdf_6a89d08f9a(state, local_t2p_l2059_8a28fed5bd_0, local_t2p_l2060_27627d0809_1, local_t2p_l2061_8bd6a5e5f5_2, local_t2p_l2062_97c7cb64ef_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_6a89d08f9a"
    if not _by_value:
        local_t2p_l2059_8a28fed5bd_0 = local_t2p_l2059_8a28fed5bd_0._value if not local_t2p_l2059_8a28fed5bd_0._state else local_t2p_l2059_8a28fed5bd_0.get()
        local_t2p_l2060_27627d0809_1 = local_t2p_l2060_27627d0809_1._value if not local_t2p_l2060_27627d0809_1._state else local_t2p_l2060_27627d0809_1.get()
        local_t2p_l2062_97c7cb64ef_3 = local_t2p_l2062_97c7cb64ef_3._value if not local_t2p_l2062_97c7cb64ef_3._state else local_t2p_l2062_97c7cb64ef_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_6a89d08f9a, unit_51fda80c043a, unit_f45ac231a06c
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_6a89d08f9a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_d as unit_f45ac231a06c
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_6a89d08f9a = True
    try:
        value_5 = local_t2p_l2060_27627d0809_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l2062_97c7cb64ef_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2059_8a28fed5bd_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l2062_97c7cb64ef_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_f45ac231a06c.fn____npm_cache_packages_e149b34141797f1bdf_24e6780948(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_bdad88421d = False
def fn____npm_cache_packages_e149b34141797f1bdf_bdad88421d(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_bdad88421d"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_bdad88421d, unit_5f1acd6a945c, unit_5f2b0be46afa, unit_75a29e424bc1, unit_c67d7eb9eeb9, unit_cbf8e0083660, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_bdad88421d:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_7 as unit_5f2b0be46afa
        from pcc_npm_zod.units.v4.core import api_34f12ea972 as unit_75a29e424bc1
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_f as unit_c67d7eb9eeb9
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_e as unit_cbf8e0083660
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_bdad88421d = True
    try:
        value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_7f2f5ed3bb
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke():
                return unit_5f2b0be46afa.fn____npm_cache_packages_e149b34141797f1bdf_268096308e(state)
            def clone():
                return value_2()
            return _Function(unit_5f2b0be46afa.fn____npm_cache_packages_e149b34141797f1bdf_268096308e, invoke, clone, state._function_code(unit_5f2b0be46afa.fn____npm_cache_packages_e149b34141797f1bdf_268096308e), (state, ))
        value_3 = value_2()
        def value_4():
            def invoke():
                return unit_c67d7eb9eeb9.fn____npm_cache_packages_e149b34141797f1bdf_9dfdd11b60(state)
            def clone():
                return value_4()
            return _Function(unit_c67d7eb9eeb9.fn____npm_cache_packages_e149b34141797f1bdf_9dfdd11b60, invoke, clone, state._function_code(unit_c67d7eb9eeb9.fn____npm_cache_packages_e149b34141797f1bdf_9dfdd11b60), (state, ))
        value_5 = value_4()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleConfigure_4875__aba4a9a57c(state, value_1, value_3, value_5, True)
        value_7 = state.global____npm_cache_packages_e149b34141797f1bdf_7f2f5ed3bb
        value_7 = value_7._value if not value_7._state else value_7.get()
        def value_8():
            def invoke():
                return unit_cbf8e0083660.fn____npm_cache_packages_e149b34141797f1bdf_6a9a1c4dcd(state)
            def clone():
                return value_8()
            return _Function(unit_cbf8e0083660.fn____npm_cache_packages_e149b34141797f1bdf_6a9a1c4dcd, invoke, clone, state._function_code(unit_cbf8e0083660.fn____npm_cache_packages_e149b34141797f1bdf_6a9a1c4dcd), (state, ))
        value_9 = value_8()
        def value_10():
            def invoke():
                return unit_5f2b0be46afa.fn____npm_cache_packages_e149b34141797f1bdf_6d8dbf86d6(state)
            def clone():
                return value_10()
            return _Function(unit_5f2b0be46afa.fn____npm_cache_packages_e149b34141797f1bdf_6d8dbf86d6, invoke, clone, state._function_code(unit_5f2b0be46afa.fn____npm_cache_packages_e149b34141797f1bdf_6d8dbf86d6), (state, ))
        value_11 = value_10()
        value_12 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleExports_e8b085077c(state, value_7, value_9, value_11, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_eb096d3e4f = False
def fn____npm_cache_packages_e149b34141797f1bdf_eb096d3e4f(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_eb096d3e4f"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_eb096d3e4f, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_eb096d3e4f:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_eb096d3e4f = True
    try:
        value_1 = _Vector([], 0)
        local_t2p_l0_f2d30b3280_1 = _Cell(value_1)
        value_3 = local_t2p_l0_f2d30b3280_1
        value_4 = value_3
        value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleNew_2069____adae88c456(state, value_4, True)
        return value_5
        return None
    except _Return as returned:
        return returned.value
