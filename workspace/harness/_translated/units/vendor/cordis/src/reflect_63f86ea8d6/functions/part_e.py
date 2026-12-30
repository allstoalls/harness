# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cordis_src_reflect_ts_t2p_module__41aa4c36c3 = False
def fn_vendor_cordis_src_reflect_ts_t2p_module__41aa4c36c3(state):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_module__41aa4c36c3"
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_module__41aa4c36c3, unit_1e10c5c55ee0, unit_5f1acd6a945c, unit_7e146a847f0c, unit_b692c8740207
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_module__41aa4c36c3:
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_9 as unit_1e10c5c55ee0
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_7 as unit_7e146a847f0c
        from harness._translated.units.vendor.cordis.src import reflect_63f86ea8d6 as unit_b692c8740207
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_module__41aa4c36c3 = True
    try:
        value_1 = state.global_vendor_cordis_src_reflect_ts_t2p_module__b1f2e03062
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke():
                return unit_7e146a847f0c.fn_vendor_cordis_src_reflect_ts_t2p_export__14821ff1dd(state)
            def clone():
                return value_2()
            return _Function(unit_7e146a847f0c.fn_vendor_cordis_src_reflect_ts_t2p_export__14821ff1dd, invoke, clone, state._function_code(unit_7e146a847f0c.fn_vendor_cordis_src_reflect_ts_t2p_export__14821ff1dd), (state, ))
        value_3 = value_2()
        value_4 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, "locate", value_1, "locate_7473", value_3, True)
        value_5 = _Cell(value_4)
        value_6 = state.global_vendor_cordis_src_reflect_ts_t2p_module__b1f2e03062
        value_6 = value_6._value if not value_6._state else value_6.get()
        def value_7():
            def invoke():
                return unit_1e10c5c55ee0.fn_vendor_cordis_src_reflect_ts_t2p_export__71742ad34c(state)
            def clone():
                return value_7()
            return _Function(unit_1e10c5c55ee0.fn_vendor_cordis_src_reflect_ts_t2p_export__71742ad34c, invoke, clone, state._function_code(unit_1e10c5c55ee0.fn_vendor_cordis_src_reflect_ts_t2p_export__71742ad34c), (state, ))
        value_8 = value_7()
        value_9 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, "ReflectService", value_6, "ReflectService_8482", value_8, True)
        value_10 = _Cell(value_9)
        value_11 = _Vector([value_5, value_10], 2)
        local_t2p_l99_92f082e013_11 = _Cell(value_11)
        value_13 = local_t2p_l99_92f082e013_11
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_reflect_ts_t2p_method__c84e9d6efb = False
def fn_vendor_cordis_src_reflect_ts_t2p_method__c84e9d6efb(state, local_t2p_l134_a802cd0be7_0, local_t2p_l135_096085a258_1, local_t2p_l136_ae846fa7aa_2, local_t2p_l137_81d478ef98_3, _by_value=False):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_method__c84e9d6efb"
    if not _by_value:
        local_t2p_l135_096085a258_1 = local_t2p_l135_096085a258_1._value if not local_t2p_l135_096085a258_1._state else local_t2p_l135_096085a258_1.get()
        local_t2p_l136_ae846fa7aa_2 = local_t2p_l136_ae846fa7aa_2._value if not local_t2p_l136_ae846fa7aa_2._state else local_t2p_l136_ae846fa7aa_2.get()
        local_t2p_l137_81d478ef98_3 = local_t2p_l137_81d478ef98_3._value if not local_t2p_l137_81d478ef98_3._state else local_t2p_l137_81d478ef98_3.get()
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_method__c84e9d6efb, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_abed5a0c2429, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_method__c84e9d6efb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_5 as unit_abed5a0c2429
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_method__c84e9d6efb = True
    try:
        def value_5():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_abed5a0c2429.fn_vendor_cordis_src_reflect_ts_t2p_call_ve_77f898f501(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_5()
            return _Function(unit_abed5a0c2429.fn_vendor_cordis_src_reflect_ts_t2p_call_ve_77f898f501, invoke, clone, state._function_code(unit_abed5a0c2429.fn_vendor_cordis_src_reflect_ts_t2p_call_ve_77f898f501), (state, ))
        value_6 = value_5()
        value_7 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "vendor_cordis_src_reflect_ts:4118", "isSpecialProperty", 1.0, "", True, True, value_6, True)
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_9 = local_t2p_l137_81d478ef98_3
        value_10 = _Cell(value_9)
        value_11 = _Vector([value_10], 1)
        local_t2p_l138_ca7e7b6362_11 = _Cell(value_11)
        value_13 = local_t2p_l138_ca7e7b6362_11
        value_14 = value_13
        value_15 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_7, value_8, value_14, "isSpecialProperty", True, True)
        value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_15, True)
        if value_16:
            value_17 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Reflect", True, True)
            local_t2p_l139_5521bc3a57_17 = value_17
            value_19 = local_t2p_l139_5521bc3a57_17
            value_20 = "has"
            value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_20,))
            value_22 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_19, value_21, True)
            local_t2p_l140_e536a2cffc_22 = value_22
            value_24 = local_t2p_l139_5521bc3a57_17
            value_25 = local_t2p_l140_e536a2cffc_22
            value_26 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_24, value_25, True)
            local_t2p_l141_870182163f_26 = value_26
            value_28 = local_t2p_l141_870182163f_26
            value_29 = local_t2p_l139_5521bc3a57_17
            value_30 = local_t2p_l140_e536a2cffc_22
            value_31 = local_t2p_l136_ae846fa7aa_2
            value_32 = _Cell(value_31)
            value_33 = local_t2p_l137_81d478ef98_3
            value_34 = _Cell(value_33)
            value_35 = _Vector([value_32, value_34], 2)
            local_t2p_l142_7614050236_35 = _Cell(value_35)
            value_37 = local_t2p_l142_7614050236_35
            value_38 = value_37
            value_39 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_28, value_29, value_30, value_38, True)
            value_40 = value_39
            return value_40
        else:
            pass
        value_41 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Reflect", True, True)
        local_t2p_l143_6d81c35155_41 = value_41
        value_43 = local_t2p_l143_6d81c35155_41
        value_44 = "has"
        value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_44,))
        value_46 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_43, value_45, True)
        local_t2p_l144_afba9a0f90_46 = value_46
        value_48 = local_t2p_l143_6d81c35155_41
        value_49 = local_t2p_l144_afba9a0f90_46
        value_50 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_48, value_49, True)
        local_t2p_l145_0cd52f4c23_50 = value_50
        value_52 = local_t2p_l145_0cd52f4c23_50
        value_53 = local_t2p_l143_6d81c35155_41
        value_54 = local_t2p_l144_afba9a0f90_46
        value_55 = local_t2p_l135_096085a258_1
        value_56 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_55, "ctx", True)
        value_57 = _Cell(value_56)
        value_58 = local_t2p_l135_096085a258_1
        value_59 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_58, "prefix", True)
        value_60 = local_t2p_l137_81d478ef98_3
        value_61 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_59, value_60, True)
        value_62 = _Cell(value_61)
        value_63 = _Vector([value_57, value_62], 2)
        local_t2p_l146_e0c98ecf34_63 = _Cell(value_63)
        value_65 = local_t2p_l146_e0c98ecf34_63
        value_66 = value_65
        value_67 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_52, value_53, value_54, value_66, True)
        value_68 = value_67
        return value_68
        value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_69
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_reflect_ts_t2p_async_1_6ba3257905 = False
def fn_vendor_cordis_src_reflect_ts_t2p_async_1_6ba3257905(state, local_t2p_l447_55e12650b7_0, local_t2p_l448_5962b1b3fa_1, local_t2p_l449_a4336b834a_2, local_t2p_l450_ac16e4845a_3, local_t2p_l451_be64301109_4, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_async_1_6ba3257905"
    if not _by_value:
        local_t2p_l447_55e12650b7_0 = local_t2p_l447_55e12650b7_0._value if not local_t2p_l447_55e12650b7_0._state else local_t2p_l447_55e12650b7_0.get()
        local_t2p_l448_5962b1b3fa_1 = local_t2p_l448_5962b1b3fa_1._value if not local_t2p_l448_5962b1b3fa_1._state else local_t2p_l448_5962b1b3fa_1.get()
        local_t2p_l449_a4336b834a_2 = local_t2p_l449_a4336b834a_2._value if not local_t2p_l449_a4336b834a_2._state else local_t2p_l449_a4336b834a_2.get()
        local_t2p_l450_ac16e4845a_3 = local_t2p_l450_ac16e4845a_3._value if not local_t2p_l450_ac16e4845a_3._state else local_t2p_l450_ac16e4845a_3.get()
        local_t2p_l451_be64301109_4 = local_t2p_l451_be64301109_4._value if not local_t2p_l451_be64301109_4._state else local_t2p_l451_be64301109_4.get()
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_async_1_6ba3257905, unit_0318d9b8e7b9, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_async_1_6ba3257905:
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_1 as unit_0318d9b8e7b9
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_async_1_6ba3257905 = True
    try:
        value_6 = local_t2p_l451_be64301109_4
        value_7 = local_t2p_l447_55e12650b7_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l448_5962b1b3fa_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l449_a4336b834a_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l450_ac16e4845a_3
        value_14 = _Cell(value_13)
        def value_15(capture0, capture1, capture2, capture3):
            def invoke(argument4):
                return unit_0318d9b8e7b9.fn_vendor_cordis_src_reflect_ts_t2p_async_1_daa851b864(state, capture0, capture1, capture2, capture3, _Cell(argument4))
            def clone():
                value_16 = capture0._value if not capture0._state else capture0.get()
                value_17 = _storage._copy_e18b50ad06c684(value_16, True)
                value_18 = _Cell(value_17)
                value_19 = capture1._value if not capture1._state else capture1.get()
                value_20 = _Cell(value_19)
                value_21 = capture2._value if not capture2._state else capture2.get()
                value_22 = _Cell(value_21)
                value_23 = capture3._value if not capture3._state else capture3.get()
                value_24 = _Cell(value_23)
                return value_15(value_18, value_20, value_22, value_24)
            return _Function(unit_0318d9b8e7b9.fn_vendor_cordis_src_reflect_ts_t2p_async_1_daa851b864, invoke, clone, state._function_code(unit_0318d9b8e7b9.fn_vendor_cordis_src_reflect_ts_t2p_async_1_daa851b864), (state, capture0, capture1, capture2, capture3,))
        value_25 = value_15(value_8, value_10, value_12, value_14)
        value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_25, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_1670_4b9a596e15 = False
def fn_vendor_cordis_src_reflect_ts_t2p_fn_1670_4b9a596e15(state, local_t2p_l638_6444e06f1d_0, local_t2p_l639_d53044111a_1, local_t2p_l640_85f8367caa_2, local_t2p_l641_85da2fe7a1_3, local_t2p_l642_998f1173c8_4, local_t2p_l643_9b82357b6d_5, local_t2p_l644_1fb6468999_6, _by_value=False):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_fn_1670_4b9a596e15"
    if not _by_value:
        local_t2p_l638_6444e06f1d_0 = local_t2p_l638_6444e06f1d_0._value if not local_t2p_l638_6444e06f1d_0._state else local_t2p_l638_6444e06f1d_0.get()
        local_t2p_l639_d53044111a_1 = local_t2p_l639_d53044111a_1._value if not local_t2p_l639_d53044111a_1._state else local_t2p_l639_d53044111a_1.get()
        local_t2p_l640_85f8367caa_2 = local_t2p_l640_85f8367caa_2._value if not local_t2p_l640_85f8367caa_2._state else local_t2p_l640_85f8367caa_2.get()
        local_t2p_l641_85da2fe7a1_3 = local_t2p_l641_85da2fe7a1_3._value if not local_t2p_l641_85da2fe7a1_3._state else local_t2p_l641_85da2fe7a1_3.get()
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_1670_4b9a596e15, unit_1e1d5992a89a, unit_232313f05355, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_1670_4b9a596e15:
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_8 as unit_1e1d5992a89a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_1670_4b9a596e15 = True
    try:
        value_8 = local_t2p_l639_d53044111a_1
        value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_8, "props", True)
        value_10 = local_t2p_l640_85f8367caa_2
        if value_10 is None:
            raise PortableFault(1, None)
        value_11 = value_10._value if not value_10._state else value_10.get()
        value_12 = unit_de618a50001c.fn_t2p_rt_core_ts_jsIn_399149____b5af548a2d(state, value_9, value_11, True)
        value_13 = value_12
        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_13,))
        value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_14, True)
        if value_15:
            value_16 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Error", True, True)
            value_17 = "property \""
            value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_17,))
            value_19 = local_t2p_l640_85f8367caa_2
            if value_19 is None:
                raise PortableFault(1, None)
            value_20 = value_19._value if not value_19._state else value_19.get()
            value_21 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_20, True)
            value_22 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_18, value_21, True)
            value_23 = "\" is already declared as "
            value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_23,))
            value_25 = local_t2p_l639_d53044111a_1
            value_26 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_25, "props", True)
            value_27 = local_t2p_l640_85f8367caa_2
            if value_27 is None:
                raise PortableFault(1, None)
            value_28 = value_27._value if not value_27._state else value_27.get()
            value_29 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_26, value_28, True)
            value_30 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_29, "type", True)
            value_31 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_30, True)
            value_32 = ""
            value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_32,))
            value_34 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_31, value_33, True)
            value_35 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_24, value_34, True)
            value_36 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_22, value_35, True)
            value_37 = _Cell(value_36)
            value_38 = _Vector([value_37], 1)
            local_t2p_l645_e74e9d1d11_38 = _Cell(value_38)
            value_40 = local_t2p_l645_e74e9d1d11_38
            value_41 = value_40
            value_42 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_16, value_41, True)
            raise _Thrown("_exception_e18b50ad06c684", value_42, True)
        else:
            pass
        value_43 = local_t2p_l639_d53044111a_1
        value_44 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_43, "props", True)
        local_t2p_l646_9f9576e58c_44 = value_44
        value_46 = local_t2p_l640_85f8367caa_2
        if value_46 is None:
            raise PortableFault(1, None)
        value_47 = value_46._value if not value_46._state else value_46.get()
        local_t2p_l647_f7fab69391_47 = value_47
        value_49 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l648_ad779565a6_49 = value_49
        value_51 = local_t2p_l648_ad779565a6_49
        value_52 = "accessor"
        value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_52,))
        value_54 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_51, "type", value_53, True)
        value_55 = local_t2p_l648_ad779565a6_49
        value_56 = local_t2p_l641_85da2fe7a1_3
        value_57 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367(state, value_55, value_56, True)
        value_58 = local_t2p_l648_ad779565a6_49
        value_59 = value_58
        local_t2p_l649_05842a0753_59 = value_59
        value_61 = local_t2p_l646_9f9576e58c_44
        value_62 = local_t2p_l647_f7fab69391_47
        value_63 = local_t2p_l649_05842a0753_59
        value_64 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_61, value_62, value_63, True, True)
        value_65 = local_t2p_l649_05842a0753_59
        value_66 = value_65
        value_67 = value_66
        value_68 = local_t2p_l638_6444e06f1d_0
        value_69 = _Cell(value_68)
        value_70 = local_t2p_l639_d53044111a_1
        value_71 = _Cell(value_70)
        value_72 = local_t2p_l640_85f8367caa_2
        value_73 = _Cell(value_72)
        def value_74(capture0, capture1, capture2):
            def invoke(argument3, argument4, argument5, argument6):
                return unit_1e1d5992a89a.fn_vendor_cordis_src_reflect_ts_t2p_call_16_863c5cf279(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
            def clone():
                value_75 = capture0._value if not capture0._state else capture0.get()
                value_76 = _Cell(value_75)
                value_77 = capture1._value if not capture1._state else capture1.get()
                value_78 = _storage._copy_e18b50ad06c684(value_77, True)
                value_79 = _Cell(value_78)
                value_80 = capture2._value if not capture2._state else capture2.get()
                value_81 = _Cell(value_80)
                return value_74(value_76, value_79, value_81)
            return _Function(unit_1e1d5992a89a.fn_vendor_cordis_src_reflect_ts_t2p_call_16_863c5cf279, invoke, clone, state._function_code(unit_1e1d5992a89a.fn_vendor_cordis_src_reflect_ts_t2p_call_16_863c5cf279), (state, capture0, capture1, capture2,))
        value_82 = value_74(value_69, value_71, value_73)
        value_83 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 0.0, "", False, True, value_82, True)
        raise _Return(value_83)
        value_84 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_84)
        return None
    except _Return as returned:
        return returned.value
