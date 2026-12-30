# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_4962c8d341 = False
def fn____npm_cache_packages_e149b34141797f1bdf_4962c8d341(state, local_t2p_l422_e0d8907585_0, local_t2p_l423_fc274b76e1_1, local_t2p_l424_7b20a309d4_2, local_t2p_l425_ecf64a3b95_3, local_t2p_l426_7af04a8f4d_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_4962c8d341"
    if not _by_value:
        local_t2p_l425_ecf64a3b95_3 = local_t2p_l425_ecf64a3b95_3._value if not local_t2p_l425_ecf64a3b95_3._state else local_t2p_l425_ecf64a3b95_3.get()
        local_t2p_l426_7af04a8f4d_4 = local_t2p_l426_7af04a8f4d_4._value if not local_t2p_l426_7af04a8f4d_4._state else local_t2p_l426_7af04a8f4d_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_4962c8d341, unit_232313f05355, unit_27fa1200fdb8, unit_51fda80c043a, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_4962c8d341:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_4962c8d341 = True
    try:
        value_6 = local_t2p_l425_ecf64a3b95_3
        value_7 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l427_7597dba74e_7 = value_7
        value_9 = local_t2p_l427_7597dba74e_7
        value_10 = "number"
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
        value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_9, "type", value_11, True)
        value_13 = local_t2p_l427_7597dba74e_7
        value_14 = "number_format"
        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_14,))
        value_16 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_13, "check", value_15, True)
        value_17 = local_t2p_l427_7597dba74e_7
        value_18 = False
        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_18,))
        value_20 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_17, "abort", value_19, True)
        value_21 = local_t2p_l427_7597dba74e_7
        value_22 = "uint32"
        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_22,))
        value_24 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_21, "format", value_23, True)
        value_25 = local_t2p_l427_7597dba74e_7
        value_26 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
        value_26 = value_26._value if not value_26._state else value_26.get()
        value_27 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_26, True)
        local_t2p_l428_bb839307d8_27 = value_27
        value_29 = local_t2p_l428_bb839307d8_27
        value_30 = "normalizeParams"
        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_30,))
        value_32 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_29, value_31, True)
        local_t2p_l429_566fb868c4_32 = value_32
        value_34 = local_t2p_l428_bb839307d8_27
        value_35 = local_t2p_l429_566fb868c4_32
        value_36 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_34, value_35, True)
        local_t2p_l430_688a88d892_36 = value_36
        value_38 = local_t2p_l430_688a88d892_36
        value_39 = local_t2p_l428_bb839307d8_27
        value_40 = local_t2p_l429_566fb868c4_32
        value_41 = local_t2p_l426_7af04a8f4d_4
        value_42 = _Cell(value_41)
        value_43 = _Vector([value_42], 1)
        local_t2p_l431_a3c7a6ae7b_43 = _Cell(value_43)
        value_45 = local_t2p_l431_a3c7a6ae7b_43
        value_46 = value_45
        value_47 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_38, value_39, value_40, value_46, True)
        value_48 = value_47
        value_49 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367(state, value_25, value_48, True)
        value_50 = local_t2p_l427_7597dba74e_7
        value_51 = value_50
        value_52 = _Cell(value_51)
        value_53 = _Vector([value_52], 1)
        local_t2p_l432_a407c87dff_53 = _Cell(value_53)
        value_55 = local_t2p_l432_a407c87dff_53
        value_56 = value_55
        value_57 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_6, value_56, True)
        return value_57
        value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_58
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_982901b013 = False
def fn____npm_cache_packages_e149b34141797f1bdf_982901b013(state, local_t2p_l730_a369769739_0, local_t2p_l731_e461b371ea_1, local_t2p_l732_e28acc78b3_2, local_t2p_l733_6213e045f8_3, local_t2p_l734_5594816b35_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_982901b013"
    if not _by_value:
        local_t2p_l733_6213e045f8_3 = local_t2p_l733_6213e045f8_3._value if not local_t2p_l733_6213e045f8_3._state else local_t2p_l733_6213e045f8_3.get()
        local_t2p_l734_5594816b35_4 = local_t2p_l734_5594816b35_4._value if not local_t2p_l734_5594816b35_4._state else local_t2p_l734_5594816b35_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_982901b013, unit_232313f05355, unit_27fa1200fdb8, unit_51fda80c043a, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_cf0af30de88f, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_982901b013:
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
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_982901b013 = True
    try:
        value_6 = state.global____npm_cache_packages_e149b34141797f1bdf_8c89678a12
        value_6 = value_6._value if not value_6._state else value_6.get()
        value_7 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_6, True)
        value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_7, "$ZodCheckLengthEquals", True)
        value_9 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l735_f2e3b34d93_9 = value_9
        value_11 = local_t2p_l735_f2e3b34d93_9
        value_12 = "length_equals"
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
        value_14 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_11, "check", value_13, True)
        value_15 = local_t2p_l735_f2e3b34d93_9
        value_16 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
        value_16 = value_16._value if not value_16._state else value_16.get()
        value_17 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_16, True)
        local_t2p_l736_ceda6febf0_17 = value_17
        value_19 = local_t2p_l736_ceda6febf0_17
        value_20 = "normalizeParams"
        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_20,))
        value_22 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_19, value_21, True)
        local_t2p_l737_ae3796d40f_22 = value_22
        value_24 = local_t2p_l736_ceda6febf0_17
        value_25 = local_t2p_l737_ae3796d40f_22
        value_26 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_24, value_25, True)
        local_t2p_l738_fd51c84d26_26 = value_26
        value_28 = local_t2p_l738_fd51c84d26_26
        value_29 = local_t2p_l736_ceda6febf0_17
        value_30 = local_t2p_l737_ae3796d40f_22
        value_31 = local_t2p_l734_5594816b35_4
        value_32 = _Cell(value_31)
        value_33 = _Vector([value_32], 1)
        local_t2p_l739_4aee615c49_33 = _Cell(value_33)
        value_35 = local_t2p_l739_4aee615c49_33
        value_36 = value_35
        value_37 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_28, value_29, value_30, value_36, True)
        value_38 = value_37
        value_39 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367(state, value_15, value_38, True)
        value_40 = local_t2p_l735_f2e3b34d93_9
        value_41 = local_t2p_l733_6213e045f8_3
        value_42 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_40, "length", value_41, True)
        value_43 = local_t2p_l735_f2e3b34d93_9
        value_44 = value_43
        value_45 = _Cell(value_44)
        value_46 = _Vector([value_45], 1)
        local_t2p_l740_230f100a43_46 = _Cell(value_46)
        value_48 = local_t2p_l740_230f100a43_46
        value_49 = value_48
        value_50 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_8, value_49, True)
        return value_50
        value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_51
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_9b83ff5bc6 = False
def fn____npm_cache_packages_e149b34141797f1bdf_9b83ff5bc6(state, local_t2p_l845_203952d32f_0, local_t2p_l846_4f06959680_1, local_t2p_l847_6e7a22aa7c_2, local_t2p_l848_a567c30fd7_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_9b83ff5bc6"
    if not _by_value:
        local_t2p_l848_a567c30fd7_3 = local_t2p_l848_a567c30fd7_3._value if not local_t2p_l848_a567c30fd7_3._state else local_t2p_l848_a567c30fd7_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_9b83ff5bc6, unit_73e301235121, unit_978244ecfe9e, unit_a47092e9b420, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_9b83ff5bc6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_5 as unit_a47092e9b420
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_9b83ff5bc6 = True
    try:
        def value_5():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_a47092e9b420.fn____npm_cache_packages_e149b34141797f1bdf_9b381d7dad(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_5()
            return _Function(unit_a47092e9b420.fn____npm_cache_packages_e149b34141797f1bdf_9b381d7dad, invoke, clone, state._function_code(unit_a47092e9b420.fn____npm_cache_packages_e149b34141797f1bdf_9b381d7dad), (state, ))
        value_6 = value_5()
        value_7 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_api_js:17302", "_overwrite", 1.0, "function _overwrite(tx) {\n    return new checks.$ZodCheckOverwrite({\n        check: \"overwrite\",\n        tx,\n    });\n}", True, True, value_6, True)
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_9 = local_t2p_l848_a567c30fd7_3
        value_10 = _Cell(value_9)
        def value_11(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return fn____npm_cache_packages_e149b34141797f1bdf_aa26e40951(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_12 = capture0._value if not capture0._state else capture0.get()
                value_13 = _storage._copy_e18b50ad06c684(value_12, True)
                value_14 = _Cell(value_13)
                return value_11(value_14)
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_aa26e40951, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_aa26e40951), (state, capture0,))
        value_15 = value_11(value_10)
        value_16 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "(input) => input.normalize(form)", False, True, value_15, True)
        value_17 = _Cell(value_16)
        value_18 = _Vector([value_17], 1)
        local_t2p_l849_f06c4e3c00_18 = _Cell(value_18)
        value_20 = local_t2p_l849_f06c4e3c00_18
        value_21 = value_20
        value_22 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_7, value_8, value_21, "_overwrite", True, True)
        return value_22
        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_23
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_02ffbbf8a4 = False
def fn____npm_cache_packages_e149b34141797f1bdf_02ffbbf8a4(state, local_t2p_l866_cb98f1d38d_0, local_t2p_l867_d5f4830ac0_1, local_t2p_l868_2819ecb2dc_2, local_t2p_l869_068c6b426f_3, local_t2p_l870_1c97df3b8c_4, local_t2p_l871_93477ab4a2_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_02ffbbf8a4"
    if not _by_value:
        local_t2p_l869_068c6b426f_3 = local_t2p_l869_068c6b426f_3._value if not local_t2p_l869_068c6b426f_3._state else local_t2p_l869_068c6b426f_3.get()
        local_t2p_l870_1c97df3b8c_4 = local_t2p_l870_1c97df3b8c_4._value if not local_t2p_l870_1c97df3b8c_4._state else local_t2p_l870_1c97df3b8c_4.get()
        local_t2p_l871_93477ab4a2_5 = local_t2p_l871_93477ab4a2_5._value if not local_t2p_l871_93477ab4a2_5._state else local_t2p_l871_93477ab4a2_5.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_02ffbbf8a4, unit_232313f05355, unit_27fa1200fdb8, unit_51fda80c043a, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_02ffbbf8a4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_02ffbbf8a4 = True
    try:
        value_7 = local_t2p_l869_068c6b426f_3
        value_8 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l872_b37558516d_8 = value_8
        value_10 = local_t2p_l872_b37558516d_8
        value_11 = "array"
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
        value_13 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_10, "type", value_12, True)
        value_14 = local_t2p_l872_b37558516d_8
        value_15 = local_t2p_l870_1c97df3b8c_4
        value_16 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_14, "element", value_15, True)
        value_17 = local_t2p_l872_b37558516d_8
        value_18 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
        value_18 = value_18._value if not value_18._state else value_18.get()
        value_19 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_18, True)
        local_t2p_l873_0f0d041dcc_19 = value_19
        value_21 = local_t2p_l873_0f0d041dcc_19
        value_22 = "normalizeParams"
        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_22,))
        value_24 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_21, value_23, True)
        local_t2p_l874_6b05b47c9c_24 = value_24
        value_26 = local_t2p_l873_0f0d041dcc_19
        value_27 = local_t2p_l874_6b05b47c9c_24
        value_28 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_26, value_27, True)
        local_t2p_l875_a1e9e482e6_28 = value_28
        value_30 = local_t2p_l875_a1e9e482e6_28
        value_31 = local_t2p_l873_0f0d041dcc_19
        value_32 = local_t2p_l874_6b05b47c9c_24
        value_33 = local_t2p_l871_93477ab4a2_5
        value_34 = _Cell(value_33)
        value_35 = _Vector([value_34], 1)
        local_t2p_l876_47a0f54ff9_35 = _Cell(value_35)
        value_37 = local_t2p_l876_47a0f54ff9_35
        value_38 = value_37
        value_39 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_30, value_31, value_32, value_38, True)
        value_40 = value_39
        value_41 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367(state, value_17, value_40, True)
        value_42 = local_t2p_l872_b37558516d_8
        value_43 = value_42
        value_44 = _Cell(value_43)
        value_45 = _Vector([value_44], 1)
        local_t2p_l877_419d30831f_45 = _Cell(value_45)
        value_47 = local_t2p_l877_419d30831f_45
        value_48 = value_47
        value_49 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_7, value_48, True)
        return value_49
        value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_50
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_0a102e39ac = False
def fn____npm_cache_packages_e149b34141797f1bdf_0a102e39ac(state, local_t2p_l1056_07a6cac437_0, local_t2p_l1057_38a370793d_1, local_t2p_l1058_45c2ad1b1e_2, local_t2p_l1059_28710943fe_3, local_t2p_l1060_b52a25be5c_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_0a102e39ac"
    if not _by_value:
        local_t2p_l1059_28710943fe_3 = local_t2p_l1059_28710943fe_3._value if not local_t2p_l1059_28710943fe_3._state else local_t2p_l1059_28710943fe_3.get()
        local_t2p_l1060_b52a25be5c_4 = local_t2p_l1060_b52a25be5c_4._value if not local_t2p_l1060_b52a25be5c_4._state else local_t2p_l1060_b52a25be5c_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_0a102e39ac, unit_232313f05355, unit_73e301235121, unit_7b3fe7ddb961, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_0a102e39ac:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_0a102e39ac = True
    try:
        value_6 = local_t2p_l1059_28710943fe_3
        value_7 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l1061_5e89641294_7 = value_7
        value_9 = local_t2p_l1061_5e89641294_7
        value_10 = "nullable"
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
        value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_9, "type", value_11, True)
        value_13 = local_t2p_l1061_5e89641294_7
        value_14 = local_t2p_l1060_b52a25be5c_4
        value_15 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_13, "innerType", value_14, True)
        value_16 = local_t2p_l1061_5e89641294_7
        value_17 = value_16
        value_18 = _Cell(value_17)
        value_19 = _Vector([value_18], 1)
        local_t2p_l1062_6b4fc901c6_19 = _Cell(value_19)
        value_21 = local_t2p_l1062_6b4fc901c6_19
        value_22 = value_21
        value_23 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_6, value_22, True)
        return value_23
        value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_24
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_9dfdd11b60 = False
def fn____npm_cache_packages_e149b34141797f1bdf_9dfdd11b60(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_9dfdd11b60"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_9dfdd11b60, unit_232313f05355, unit_75a29e424bc1, unit_7b3fe7ddb961, unit_d79bc5f7d0bd, unit_de618a50001c, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_9dfdd11b60:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core import api_34f12ea972 as unit_75a29e424bc1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_9dfdd11b60 = True
    try:
        value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_936ac8f559
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l1301_92099740ff_2 = value_2
        value_4 = local_t2p_l1301_92099740ff_2
        value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        value_6 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_4, "Any", value_5, True)
        value_7 = local_t2p_l1301_92099740ff_2
        value_8 = 1.0
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_8,))
        value_10 = unit_de618a50001c.fn_t2p_rt_core_ts_jsNegate_157033____b480cfc7b5(state, value_9, True)
        value_11 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_7, "Minute", value_10, True)
        value_12 = local_t2p_l1301_92099740ff_2
        value_13 = 0.0
        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_13,))
        value_15 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_12, "Second", value_14, True)
        value_16 = local_t2p_l1301_92099740ff_2
        value_17 = 3.0
        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_17,))
        value_19 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_16, "Millisecond", value_18, True)
        value_20 = local_t2p_l1301_92099740ff_2
        value_21 = 6.0
        value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_21,))
        value_23 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_20, "Microsecond", value_22, True)
        value_24 = local_t2p_l1301_92099740ff_2
        value_25 = value_24
        value_26 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1, value_25, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_aa26e40951 = False
def fn____npm_cache_packages_e149b34141797f1bdf_aa26e40951(state, local_t2p_l1338_7ba322e636_0, local_t2p_l1339_d829d05837_1, local_t2p_l1340_856eb1152f_2, local_t2p_l1341_bd7abc058d_3, local_t2p_l1342_ce08cb95c6_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_aa26e40951"
    if not _by_value:
        local_t2p_l1338_7ba322e636_0 = local_t2p_l1338_7ba322e636_0._value if not local_t2p_l1338_7ba322e636_0._state else local_t2p_l1338_7ba322e636_0.get()
        local_t2p_l1339_d829d05837_1 = local_t2p_l1339_d829d05837_1._value if not local_t2p_l1339_d829d05837_1._state else local_t2p_l1339_d829d05837_1.get()
        local_t2p_l1340_856eb1152f_2 = local_t2p_l1340_856eb1152f_2._value if not local_t2p_l1340_856eb1152f_2._state else local_t2p_l1340_856eb1152f_2.get()
        local_t2p_l1342_ce08cb95c6_4 = local_t2p_l1342_ce08cb95c6_4._value if not local_t2p_l1342_ce08cb95c6_4._state else local_t2p_l1342_ce08cb95c6_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_aa26e40951, unit_135e0e8c269b, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_aa26e40951:
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_b as unit_135e0e8c269b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_aa26e40951 = True
    try:
        value_6 = local_t2p_l1338_7ba322e636_0
        value_7 = local_t2p_l1342_ce08cb95c6_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1339_d829d05837_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1340_856eb1152f_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l1342_ce08cb95c6_4
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
        value_15 = unit_135e0e8c269b.fn____npm_cache_packages_e149b34141797f1bdf_40a07296cf(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_1b5522d3b0 = False
def fn____npm_cache_packages_e149b34141797f1bdf_1b5522d3b0(state, local_t2p_l1466_d158c475a8_0, local_t2p_l1467_43e691ddd3_1, local_t2p_l1468_99361554e0_2, local_t2p_l1469_c888454b4f_3, local_t2p_l1470_f9526dd42e_4, local_t2p_l1471_c1b24d0379_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1b5522d3b0"
    if not _by_value:
        local_t2p_l1466_d158c475a8_0 = local_t2p_l1466_d158c475a8_0._value if not local_t2p_l1466_d158c475a8_0._state else local_t2p_l1466_d158c475a8_0.get()
        local_t2p_l1467_43e691ddd3_1 = local_t2p_l1467_43e691ddd3_1._value if not local_t2p_l1467_43e691ddd3_1._state else local_t2p_l1467_43e691ddd3_1.get()
        local_t2p_l1471_c1b24d0379_5 = local_t2p_l1471_c1b24d0379_5._value if not local_t2p_l1471_c1b24d0379_5._state else local_t2p_l1471_c1b24d0379_5.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_1b5522d3b0, unit_4d89f1d7a209, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c155941f91e8, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_1b5522d3b0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_8 as unit_c155941f91e8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_1b5522d3b0 = True
    try:
        value_7 = local_t2p_l1471_c1b24d0379_5
        local_t2p_l1472_3e9a4efca9_7 = value_7
        value_9 = "addIssue"
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
        local_t2p_l1473_33b15d7068_10 = value_10
        value_12 = local_t2p_l1467_43e691ddd3_1
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l1471_c1b24d0379_5
        value_15 = _Cell(value_14)
        def value_16(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return unit_c155941f91e8.fn____npm_cache_packages_e149b34141797f1bdf_9971d2260b(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_17 = capture0._value if not capture0._state else capture0.get()
                value_18 = _Cell(value_17)
                value_19 = capture1._value if not capture1._state else capture1.get()
                value_20 = _storage._copy_e18b50ad06c684(value_19, True)
                value_21 = _Cell(value_20)
                return value_16(value_18, value_21)
            return _Function(unit_c155941f91e8.fn____npm_cache_packages_e149b34141797f1bdf_9971d2260b, invoke, clone, state._function_code(unit_c155941f91e8.fn____npm_cache_packages_e149b34141797f1bdf_9971d2260b), (state, capture0, capture1,))
        value_22 = value_16(value_13, value_15)
        value_23 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "(issue) => {\n            if (typeof issue === \"string\") {\n                payload.issues.push(util.issue(issue, payload.value, ch._zod.def));\n            }\n            else {\n                // for Zod 3 backwards compatibility\n                const _issue = issue;\n                if (_issue.fatal)\n                    _issue.continue = false;\n                _issue.code ?? (_issue.code = \"custom\");\n                if (!(\"input\" in _issue))\n                    _issue.input = payload.value;\n                _issue.inst ?? (_issue.inst = ch);\n                _issue.continue ?? (_issue.continue = !ch._zod.def.abort); // abort is always undefined, so this is always true...\n                payload.issues.push(util.issue(_issue));\n            }\n        }", False, True, value_22, True)
        local_t2p_l1474_7692a397d6_23 = value_23
        value_25 = local_t2p_l1472_3e9a4efca9_7
        value_26 = local_t2p_l1473_33b15d7068_10
        value_27 = local_t2p_l1474_7692a397d6_23
        value_28 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_25, value_26, value_27, True, True)
        value_29 = local_t2p_l1474_7692a397d6_23
        value_30 = value_29
        value_31 = value_30
        value_32 = local_t2p_l1466_d158c475a8_0
        value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_34 = local_t2p_l1471_c1b24d0379_5
        value_35 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_34, "value", True)
        value_36 = _Cell(value_35)
        value_37 = local_t2p_l1471_c1b24d0379_5
        value_38 = _Cell(value_37)
        value_39 = _Vector([value_36, value_38], 2)
        local_t2p_l1475_3ec11760ae_39 = _Cell(value_39)
        value_41 = local_t2p_l1475_3ec11760ae_39
        value_42 = value_41
        value_43 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_32, value_33, value_42, "fn", True, True)
        return value_43
        value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_44
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_45fb642b3b = False
def fn____npm_cache_packages_e149b34141797f1bdf_45fb642b3b(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_45fb642b3b"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_45fb642b3b, unit_73e301235121, unit_c28a3c58d23a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_45fb642b3b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_a as unit_c28a3c58d23a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_45fb642b3b = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_c28a3c58d23a.fn____npm_cache_packages_e149b34141797f1bdf_e4ed1c328b(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_c28a3c58d23a.fn____npm_cache_packages_e149b34141797f1bdf_e4ed1c328b, invoke, clone, state._function_code(unit_c28a3c58d23a.fn____npm_cache_packages_e149b34141797f1bdf_e4ed1c328b), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_api_js:1365", "_uuidv4", 2.0, "function _uuidv4(Class, params) {\n    return new Class({\n        type: \"string\",\n        format: \"uuid\",\n        check: \"string_format\",\n        abort: false,\n        version: \"v4\",\n        ...util.normalizeParams(params),\n    });\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_9f8c64f38c = False
def fn____npm_cache_packages_e149b34141797f1bdf_9f8c64f38c(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_9f8c64f38c"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_9f8c64f38c, unit_73e301235121, unit_c28a3c58d23a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_9f8c64f38c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_a as unit_c28a3c58d23a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_9f8c64f38c = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_c28a3c58d23a.fn____npm_cache_packages_e149b34141797f1bdf_03e24157ae(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_c28a3c58d23a.fn____npm_cache_packages_e149b34141797f1bdf_03e24157ae, invoke, clone, state._function_code(unit_c28a3c58d23a.fn____npm_cache_packages_e149b34141797f1bdf_03e24157ae), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_api_js:5965", "_e164", 2.0, "function _e164(Class, params) {\n    return new Class({\n        type: \"string\",\n        format: \"e164\",\n        check: \"string_format\",\n        abort: false,\n        ...util.normalizeParams(params),\n    });\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_ecd6af1810 = False
def fn____npm_cache_packages_e149b34141797f1bdf_ecd6af1810(state, local_t2p_l1727_5c9ab8bba3_0, local_t2p_l1728_bc9a76fea5_1, local_t2p_l1729_d5fb8267a7_2, local_t2p_l1730_05bb28ad5a_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ecd6af1810"
    if not _by_value:
        local_t2p_l1727_5c9ab8bba3_0 = local_t2p_l1727_5c9ab8bba3_0._value if not local_t2p_l1727_5c9ab8bba3_0._state else local_t2p_l1727_5c9ab8bba3_0.get()
        local_t2p_l1728_bc9a76fea5_1 = local_t2p_l1728_bc9a76fea5_1._value if not local_t2p_l1728_bc9a76fea5_1._state else local_t2p_l1728_bc9a76fea5_1.get()
        local_t2p_l1730_05bb28ad5a_3 = local_t2p_l1730_05bb28ad5a_3._value if not local_t2p_l1730_05bb28ad5a_3._state else local_t2p_l1730_05bb28ad5a_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ecd6af1810, unit_51fda80c043a, unit_ee3ad2c3b464
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ecd6af1810:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_3 as unit_ee3ad2c3b464
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ecd6af1810 = True
    try:
        value_5 = local_t2p_l1728_bc9a76fea5_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1730_05bb28ad5a_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1727_5c9ab8bba3_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1730_05bb28ad5a_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l1730_05bb28ad5a_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_ee3ad2c3b464.fn____npm_cache_packages_e149b34141797f1bdf_879e76bf5c(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d2270b42ab = False
def fn____npm_cache_packages_e149b34141797f1bdf_d2270b42ab(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d2270b42ab"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d2270b42ab, unit_73e301235121, unit_c28a3c58d23a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d2270b42ab:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_a as unit_c28a3c58d23a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d2270b42ab = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_c28a3c58d23a.fn____npm_cache_packages_e149b34141797f1bdf_038eeff9d6(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_c28a3c58d23a.fn____npm_cache_packages_e149b34141797f1bdf_038eeff9d6, invoke, clone, state._function_code(unit_c28a3c58d23a.fn____npm_cache_packages_e149b34141797f1bdf_038eeff9d6), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_api_js:7052", "_isoDateTime", 2.0, "function _isoDateTime(Class, params) {\n    return new Class({\n        type: \"string\",\n        format: \"datetime\",\n        check: \"string_format\",\n        offset: false,\n        local: false,\n        precision: null,\n        ...util.normalizeParams(params),\n    });\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_68317d77b7 = False
def fn____npm_cache_packages_e149b34141797f1bdf_68317d77b7(state, local_t2p_l1767_da81caf929_0, local_t2p_l1768_42c9df9c34_1, local_t2p_l1769_49d1eccc2f_2, local_t2p_l1770_1bbe12fe52_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_68317d77b7"
    if not _by_value:
        local_t2p_l1767_da81caf929_0 = local_t2p_l1767_da81caf929_0._value if not local_t2p_l1767_da81caf929_0._state else local_t2p_l1767_da81caf929_0.get()
        local_t2p_l1768_42c9df9c34_1 = local_t2p_l1768_42c9df9c34_1._value if not local_t2p_l1768_42c9df9c34_1._state else local_t2p_l1768_42c9df9c34_1.get()
        local_t2p_l1770_1bbe12fe52_3 = local_t2p_l1770_1bbe12fe52_3._value if not local_t2p_l1770_1bbe12fe52_3._state else local_t2p_l1770_1bbe12fe52_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_68317d77b7, unit_51fda80c043a, unit_d58cc8437eec
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_68317d77b7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_1 as unit_d58cc8437eec
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_68317d77b7 = True
    try:
        value_5 = local_t2p_l1768_42c9df9c34_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1770_1bbe12fe52_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1767_da81caf929_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1770_1bbe12fe52_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l1770_1bbe12fe52_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_d58cc8437eec.fn____npm_cache_packages_e149b34141797f1bdf_5bfe6577a7(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_3113beeb92 = False
def fn____npm_cache_packages_e149b34141797f1bdf_3113beeb92(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_3113beeb92"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_3113beeb92, unit_73e301235121, unit_d970826ea183
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_3113beeb92:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_9 as unit_d970826ea183
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_3113beeb92 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_d970826ea183.fn____npm_cache_packages_e149b34141797f1bdf_8ad50189ea(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_d970826ea183.fn____npm_cache_packages_e149b34141797f1bdf_8ad50189ea, invoke, clone, state._function_code(unit_d970826ea183.fn____npm_cache_packages_e149b34141797f1bdf_8ad50189ea), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_api_js:9619", "_boolean", 2.0, "function _boolean(Class, params) {\n    return new Class({\n        type: \"boolean\",\n        ...util.normalizeParams(params),\n    });\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d8d3da5caf = False
def fn____npm_cache_packages_e149b34141797f1bdf_d8d3da5caf(state, local_t2p_l1799_9a9d270da1_0, local_t2p_l1800_9f6d11f8b0_1, local_t2p_l1801_9eb8df6596_2, local_t2p_l1802_17c11b5b6a_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d8d3da5caf"
    if not _by_value:
        local_t2p_l1799_9a9d270da1_0 = local_t2p_l1799_9a9d270da1_0._value if not local_t2p_l1799_9a9d270da1_0._state else local_t2p_l1799_9a9d270da1_0.get()
        local_t2p_l1800_9f6d11f8b0_1 = local_t2p_l1800_9f6d11f8b0_1._value if not local_t2p_l1800_9f6d11f8b0_1._state else local_t2p_l1800_9f6d11f8b0_1.get()
        local_t2p_l1802_17c11b5b6a_3 = local_t2p_l1802_17c11b5b6a_3._value if not local_t2p_l1802_17c11b5b6a_3._state else local_t2p_l1802_17c11b5b6a_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d8d3da5caf, unit_51fda80c043a, unit_cbf8e0083660
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d8d3da5caf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_e as unit_cbf8e0083660
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d8d3da5caf = True
    try:
        value_5 = local_t2p_l1800_9f6d11f8b0_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1802_17c11b5b6a_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1799_9a9d270da1_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1802_17c11b5b6a_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l1802_17c11b5b6a_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_cbf8e0083660.fn____npm_cache_packages_e149b34141797f1bdf_adee39c162(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_4a7d38cfe5 = False
def fn____npm_cache_packages_e149b34141797f1bdf_4a7d38cfe5(state, local_t2p_l1807_3763327257_0, local_t2p_l1808_8d3b704df6_1, local_t2p_l1809_c7c1522d57_2, local_t2p_l1810_149d83d473_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_4a7d38cfe5"
    if not _by_value:
        local_t2p_l1807_3763327257_0 = local_t2p_l1807_3763327257_0._value if not local_t2p_l1807_3763327257_0._state else local_t2p_l1807_3763327257_0.get()
        local_t2p_l1808_8d3b704df6_1 = local_t2p_l1808_8d3b704df6_1._value if not local_t2p_l1808_8d3b704df6_1._state else local_t2p_l1808_8d3b704df6_1.get()
        local_t2p_l1810_149d83d473_3 = local_t2p_l1810_149d83d473_3._value if not local_t2p_l1810_149d83d473_3._state else local_t2p_l1810_149d83d473_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_4a7d38cfe5, unit_51fda80c043a, unit_cbf8e0083660
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_4a7d38cfe5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_e as unit_cbf8e0083660
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_4a7d38cfe5 = True
    try:
        value_5 = local_t2p_l1808_8d3b704df6_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1810_149d83d473_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1807_3763327257_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1810_149d83d473_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l1810_149d83d473_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_cbf8e0083660.fn____npm_cache_packages_e149b34141797f1bdf_5cd6c1c139(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_9a9a4af842 = False
def fn____npm_cache_packages_e149b34141797f1bdf_9a9a4af842(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_9a9a4af842"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_9a9a4af842, unit_5f2b0be46afa, unit_73e301235121
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_9a9a4af842:
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_7 as unit_5f2b0be46afa
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_9a9a4af842 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_5f2b0be46afa.fn____npm_cache_packages_e149b34141797f1bdf_db59747b22(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_5f2b0be46afa.fn____npm_cache_packages_e149b34141797f1bdf_db59747b22, invoke, clone, state._function_code(unit_5f2b0be46afa.fn____npm_cache_packages_e149b34141797f1bdf_db59747b22), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_api_js:13711", "_nonnegative", 1.0, "function _nonnegative(params) {\n    return _gte(0, params);\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_5f40b9fb97 = False
def fn____npm_cache_packages_e149b34141797f1bdf_5f40b9fb97(state, local_t2p_l1899_e0223ac5aa_0, local_t2p_l1900_6b9eb2f883_1, local_t2p_l1901_1e9e4abafe_2, local_t2p_l1902_d8903ce474_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_5f40b9fb97"
    if not _by_value:
        local_t2p_l1899_e0223ac5aa_0 = local_t2p_l1899_e0223ac5aa_0._value if not local_t2p_l1899_e0223ac5aa_0._state else local_t2p_l1899_e0223ac5aa_0.get()
        local_t2p_l1900_6b9eb2f883_1 = local_t2p_l1900_6b9eb2f883_1._value if not local_t2p_l1900_6b9eb2f883_1._state else local_t2p_l1900_6b9eb2f883_1.get()
        local_t2p_l1902_d8903ce474_3 = local_t2p_l1902_d8903ce474_3._value if not local_t2p_l1902_d8903ce474_3._state else local_t2p_l1902_d8903ce474_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_5f40b9fb97, unit_51fda80c043a, unit_c28a3c58d23a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_5f40b9fb97:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_a as unit_c28a3c58d23a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_5f40b9fb97 = True
    try:
        value_5 = local_t2p_l1900_6b9eb2f883_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1902_d8903ce474_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1899_e0223ac5aa_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1902_d8903ce474_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_c28a3c58d23a.fn____npm_cache_packages_e149b34141797f1bdf_c1bbeb8109(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_a303281053 = False
def fn____npm_cache_packages_e149b34141797f1bdf_a303281053(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_a303281053"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_a303281053, unit_73e301235121, unit_cbf8e0083660
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_a303281053:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_e as unit_cbf8e0083660
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_a303281053 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_cbf8e0083660.fn____npm_cache_packages_e149b34141797f1bdf_aa0931dc1e(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_cbf8e0083660.fn____npm_cache_packages_e149b34141797f1bdf_aa0931dc1e, invoke, clone, state._function_code(unit_cbf8e0083660.fn____npm_cache_packages_e149b34141797f1bdf_aa0931dc1e), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_api_js:17960", "_slugify", 0.0, "function _slugify() {\n    return _overwrite((input) => util.slugify(input));\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_69e0ee80ce = False
def fn____npm_cache_packages_e149b34141797f1bdf_69e0ee80ce(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_69e0ee80ce"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_69e0ee80ce, unit_73e301235121, unit_d970826ea183
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_69e0ee80ce:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_9 as unit_d970826ea183
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_69e0ee80ce = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_d970826ea183.fn____npm_cache_packages_e149b34141797f1bdf_d809524454(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_d970826ea183.fn____npm_cache_packages_e149b34141797f1bdf_d809524454, invoke, clone, state._function_code(unit_d970826ea183.fn____npm_cache_packages_e149b34141797f1bdf_d809524454), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_api_js:18327", "_union", 3.0, "function _union(Class, options, params) {\n    return new Class({\n        type: \"union\",\n        options,\n        ...util.normalizeParams(params),\n    });\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_2baeffa29f = False
def fn____npm_cache_packages_e149b34141797f1bdf_2baeffa29f(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_2baeffa29f"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_2baeffa29f, unit_73e301235121, unit_a47092e9b420
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_2baeffa29f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_5 as unit_a47092e9b420
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_2baeffa29f = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_a47092e9b420.fn____npm_cache_packages_e149b34141797f1bdf_e265ae33c6(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_a47092e9b420.fn____npm_cache_packages_e149b34141797f1bdf_e265ae33c6, invoke, clone, state._function_code(unit_a47092e9b420.fn____npm_cache_packages_e149b34141797f1bdf_e265ae33c6), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_api_js:19282", "_tuple", 4.0, "function _tuple(Class, items, _paramsOrRest, _params) {\n    const hasRest = _paramsOrRest instanceof schemas.$ZodType;\n    const params = hasRest ? _params : _paramsOrRest;\n    const rest = hasRest ? _paramsOrRest : null;\n    return new Class({\n        type: \"tuple\",\n        items,\n        rest,\n        ...util.normalizeParams(params),\n    });\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_84f75d74c3 = False
def fn____npm_cache_packages_e149b34141797f1bdf_84f75d74c3(state, local_t2p_l1975_bfdb10d27a_0, local_t2p_l1976_c970d5e38d_1, local_t2p_l1977_65456ad143_2, local_t2p_l1978_833417d2ba_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_84f75d74c3"
    if not _by_value:
        local_t2p_l1975_bfdb10d27a_0 = local_t2p_l1975_bfdb10d27a_0._value if not local_t2p_l1975_bfdb10d27a_0._state else local_t2p_l1975_bfdb10d27a_0.get()
        local_t2p_l1976_c970d5e38d_1 = local_t2p_l1976_c970d5e38d_1._value if not local_t2p_l1976_c970d5e38d_1._state else local_t2p_l1976_c970d5e38d_1.get()
        local_t2p_l1978_833417d2ba_3 = local_t2p_l1978_833417d2ba_3._value if not local_t2p_l1978_833417d2ba_3._state else local_t2p_l1978_833417d2ba_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_84f75d74c3, unit_51fda80c043a, unit_d58cc8437eec
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_84f75d74c3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_1 as unit_d58cc8437eec
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_84f75d74c3 = True
    try:
        value_5 = local_t2p_l1976_c970d5e38d_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1978_833417d2ba_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1975_bfdb10d27a_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1978_833417d2ba_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l1978_833417d2ba_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = local_t2p_l1978_833417d2ba_3
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 2.0, True)
        value_17 = local_t2p_l1978_833417d2ba_3
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 3.0, True)
        value_19 = unit_d58cc8437eec.fn____npm_cache_packages_e149b34141797f1bdf_4ce1a77c80(state, value_6, value_8, value_10, value_12, value_14, value_16, value_18, True)
        return value_19
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_6a54e49462 = False
def fn____npm_cache_packages_e149b34141797f1bdf_6a54e49462(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_6a54e49462"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_6a54e49462, unit_73e301235121
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_6a54e49462:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_6a54e49462 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return fn____npm_cache_packages_e149b34141797f1bdf_84f75d74c3(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_84f75d74c3, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_84f75d74c3), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_api_js:19880", "_map", 4.0, "function _map(Class, keyType, valueType, params) {\n    return new Class({\n        type: \"map\",\n        keyType,\n        valueType,\n        ...util.normalizeParams(params),\n    });\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_85b58adebe = False
def fn____npm_cache_packages_e149b34141797f1bdf_85b58adebe(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_85b58adebe"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_85b58adebe, unit_5f2b0be46afa, unit_73e301235121
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_85b58adebe:
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_7 as unit_5f2b0be46afa
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_85b58adebe = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_5f2b0be46afa.fn____npm_cache_packages_e149b34141797f1bdf_a5c44ca02e(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_5f2b0be46afa.fn____npm_cache_packages_e149b34141797f1bdf_a5c44ca02e, invoke, clone, state._function_code(unit_5f2b0be46afa.fn____npm_cache_packages_e149b34141797f1bdf_a5c44ca02e), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_api_js:21751", "_optional", 2.0, "function _optional(Class, innerType) {\n    return new Class({\n        type: \"optional\",\n        innerType,\n    });\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_de6cdd5cd5 = False
def fn____npm_cache_packages_e149b34141797f1bdf_de6cdd5cd5(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_de6cdd5cd5"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_de6cdd5cd5, unit_0cabd0e8d364, unit_73e301235121
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_de6cdd5cd5:
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_0 as unit_0cabd0e8d364
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_de6cdd5cd5 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_0cabd0e8d364.fn____npm_cache_packages_e149b34141797f1bdf_a970885e71(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_0cabd0e8d364.fn____npm_cache_packages_e149b34141797f1bdf_a970885e71, invoke, clone, state._function_code(unit_0cabd0e8d364.fn____npm_cache_packages_e149b34141797f1bdf_a970885e71), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_api_js:24349", "_superRefine", 2.0, "function _superRefine(fn, params) {\n    const ch = _check((payload) => {\n        payload.addIssue = (issue) => {\n            if (typeof issue === \"string\") {\n                payload.issues.push(util.issue(issue, payload.value, ch._zod.def));\n            }\n            else {\n                // for Zod 3 backwards compatibility\n                const _issue = issue;\n                if (_issue.fatal)\n                    _issue.continue = false;\n                _issue.code ?? (_issue.code = \"custom\");\n                if (!(\"input\" in _issue))\n                    _issue.input = payload.value;\n                _issue.inst ?? (_issue.inst = ch);\n                _issue.continue ?? (_issue.continue = !ch._zod.def.abort); // abort is always undefined, so this is always true...\n                payload.issues.push(util.issue(_issue));\n            }\n        };\n        return fn(payload.value, payload);\n    }, params);\n    return ch;\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value
