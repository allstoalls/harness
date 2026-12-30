# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cordis_src_utils_ts_t2p_ctor_227__407d640e0d = False
def fn_vendor_cordis_src_utils_ts_t2p_ctor_227__407d640e0d(state, local_t2p_l453_89415d9cf4_0, local_t2p_l454_5c168e2a85_1, local_t2p_l455_0676711305_2, _by_value=False):
    "Generated function: fn_vendor_cordis_src_utils_ts_t2p_ctor_227__407d640e0d"
    if not _by_value:
        local_t2p_l454_5c168e2a85_1 = local_t2p_l454_5c168e2a85_1._value if not local_t2p_l454_5c168e2a85_1._state else local_t2p_l454_5c168e2a85_1.get()
    global _linked_fn_vendor_cordis_src_utils_ts_t2p_ctor_227__407d640e0d, unit_73e301235121, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_utils_ts_t2p_ctor_227__407d640e0d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_utils_ts_t2p_ctor_227__407d640e0d = True
    try:
        value_4 = local_t2p_l454_5c168e2a85_1
        value_5 = 0.0
        value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_5,))
        value_7 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsDefineClassField_36923__14090ffac0(state, value_4, "sn", value_6, True)
        value_8 = local_t2p_l454_5c168e2a85_1
        value_9 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Map", True, True)
        value_10 = _Vector([], 0)
        local_t2p_l456_b9221b7e47_10 = _Cell(value_10)
        value_12 = local_t2p_l456_b9221b7e47_10
        value_13 = value_12
        value_14 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_9, value_13, True)
        value_15 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsDefineClassField_36923__14090ffac0(state, value_8, "map", value_14, True)
        value_16 = local_t2p_l454_5c168e2a85_1
        value_17 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "WeakMap", True, True)
        value_18 = _Vector([], 0)
        local_t2p_l457_5c93c63624_18 = _Cell(value_18)
        value_20 = local_t2p_l457_5c93c63624_18
        value_21 = value_20
        value_22 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_17, value_21, True)
        value_23 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsDefineClassField_36923__14090ffac0(state, value_16, "weak", value_22, True)
        value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_24
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_utils_ts_t2p_fn_5803___9c8ad48c7f = False
def fn_vendor_cordis_src_utils_ts_t2p_fn_5803___9c8ad48c7f(state, local_t2p_l538_5b7157ca52_0, local_t2p_l539_8d81df9e6d_1, local_t2p_l540_bee0969299_2, local_t2p_l541_21c83f85b0_3, local_t2p_l542_38d677de85_4, local_t2p_l543_2f6cc98940_5, local_t2p_l544_4bfd037262_6, local_t2p_l545_923cc8f8e1_7, local_t2p_l546_a6850d7b55_8, _by_value=False):
    "Generated function: fn_vendor_cordis_src_utils_ts_t2p_fn_5803___9c8ad48c7f"
    if not _by_value:
        local_t2p_l538_5b7157ca52_0 = local_t2p_l538_5b7157ca52_0._value if not local_t2p_l538_5b7157ca52_0._state else local_t2p_l538_5b7157ca52_0.get()
        local_t2p_l539_8d81df9e6d_1 = local_t2p_l539_8d81df9e6d_1._value if not local_t2p_l539_8d81df9e6d_1._state else local_t2p_l539_8d81df9e6d_1.get()
        local_t2p_l540_bee0969299_2 = local_t2p_l540_bee0969299_2._value if not local_t2p_l540_bee0969299_2._state else local_t2p_l540_bee0969299_2.get()
        local_t2p_l544_4bfd037262_6 = local_t2p_l544_4bfd037262_6._value if not local_t2p_l544_4bfd037262_6._state else local_t2p_l544_4bfd037262_6.get()
        local_t2p_l546_a6850d7b55_8 = local_t2p_l546_a6850d7b55_8._value if not local_t2p_l546_a6850d7b55_8._state else local_t2p_l546_a6850d7b55_8.get()
    global _linked_fn_vendor_cordis_src_utils_ts_t2p_fn_5803___9c8ad48c7f, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d0abf5c1cfe2, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_utils_ts_t2p_fn_5803___9c8ad48c7f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_9 as unit_d0abf5c1cfe2
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_utils_ts_t2p_fn_5803___9c8ad48c7f = True
    try:
        value_10 = local_t2p_l545_923cc8f8e1_7._value if not local_t2p_l545_923cc8f8e1_7._state else local_t2p_l545_923cc8f8e1_7.get()
        value_11 = local_t2p_l539_8d81df9e6d_1
        value_12 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_10, value_11, True)
        value_13 = value_12
        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_13,))
        value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_14, True)
        if value_15:
            value_16 = local_t2p_l540_bee0969299_2
            local_t2p_l547_9596fa1b52_16 = value_16
            value_18 = local_t2p_l547_9596fa1b52_16
            local_t2p_l545_923cc8f8e1_7._value = value_18
            local_t2p_l545_923cc8f8e1_7._state = 0
            value_19 = local_t2p_l547_9596fa1b52_16
            value_20 = value_19
            value_21 = value_20
        else:
            pass
        def value_22():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_d0abf5c1cfe2.fn_vendor_cordis_src_utils_ts_t2p_call_vend_5b2a645ba8(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_22()
            return _Function(unit_d0abf5c1cfe2.fn_vendor_cordis_src_utils_ts_t2p_call_vend_5b2a645ba8, invoke, clone, state._function_code(unit_d0abf5c1cfe2.fn_vendor_cordis_src_utils_ts_t2p_call_vend_5b2a645ba8), (state, ))
        value_23 = value_22()
        value_24 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "vendor_cordis_src_utils_ts:4220", "getTraceable", 2.0, "", True, True, value_23, True)
        value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_26 = local_t2p_l538_5b7157ca52_0
        value_27 = _Cell(value_26)
        value_28 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Reflect", True, True)
        local_t2p_l548_ea772ff224_28 = value_28
        value_30 = local_t2p_l548_ea772ff224_28
        value_31 = "apply"
        value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_31,))
        value_33 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_30, value_32, True)
        local_t2p_l549_ee579b0f4e_33 = value_33
        value_35 = local_t2p_l548_ea772ff224_28
        value_36 = local_t2p_l549_ee579b0f4e_33
        value_37 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_35, value_36, True)
        local_t2p_l550_f2642d36b1_37 = value_37
        value_39 = local_t2p_l550_f2642d36b1_37
        value_40 = local_t2p_l548_ea772ff224_28
        value_41 = local_t2p_l549_ee579b0f4e_33
        value_42 = local_t2p_l544_4bfd037262_6
        value_43 = _Cell(value_42)
        value_44 = local_t2p_l545_923cc8f8e1_7._value if not local_t2p_l545_923cc8f8e1_7._state else local_t2p_l545_923cc8f8e1_7.get()
        value_45 = _Cell(value_44)
        value_46 = local_t2p_l546_a6850d7b55_8
        value_47 = _Cell(value_46)
        value_48 = _Vector([value_43, value_45, value_47], 3)
        local_t2p_l551_4aa9d21e64_48 = _Cell(value_48)
        value_50 = local_t2p_l551_4aa9d21e64_48
        value_51 = value_50
        value_52 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_39, value_40, value_41, value_51, True)
        value_53 = value_52
        value_54 = _Cell(value_53)
        value_55 = _Vector([value_27, value_54], 2)
        local_t2p_l552_26016538c9_55 = _Cell(value_55)
        value_57 = local_t2p_l552_26016538c9_55
        value_58 = value_57
        value_59 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_24, value_25, value_58, "getTraceable", True, True)
        return value_59
        value_60 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_60
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_utils_ts_t2p_fn_9372___181feadc52 = False
def fn_vendor_cordis_src_utils_ts_t2p_fn_9372___181feadc52(state, local_t2p_l683_80b808841d_0, local_t2p_l684_6b13b4dad6_1, local_t2p_l685_bed57af6b0_2, local_t2p_l686_92366ffb5a_3, local_t2p_l687_bc56bf406b_4, local_t2p_l688_493fa9e565_5, local_t2p_l689_b1b645e8d3_6, _by_value=False):
    "Generated function: fn_vendor_cordis_src_utils_ts_t2p_fn_9372___181feadc52"
    if not _by_value:
        local_t2p_l683_80b808841d_0 = local_t2p_l683_80b808841d_0._value if not local_t2p_l683_80b808841d_0._state else local_t2p_l683_80b808841d_0.get()
        local_t2p_l684_6b13b4dad6_1 = local_t2p_l684_6b13b4dad6_1._value if not local_t2p_l684_6b13b4dad6_1._state else local_t2p_l684_6b13b4dad6_1.get()
        local_t2p_l688_493fa9e565_5 = local_t2p_l688_493fa9e565_5._value if not local_t2p_l688_493fa9e565_5._state else local_t2p_l688_493fa9e565_5.get()
        local_t2p_l689_b1b645e8d3_6 = local_t2p_l689_b1b645e8d3_6._value if not local_t2p_l689_b1b645e8d3_6._state else local_t2p_l689_b1b645e8d3_6.get()
    global _linked_fn_vendor_cordis_src_utils_ts_t2p_fn_9372___181feadc52, unit_3d0c4d3b503e, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f0446fde00dd, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_utils_ts_t2p_fn_9372___181feadc52:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_6 as unit_f0446fde00dd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_utils_ts_t2p_fn_9372___181feadc52 = True
    try:
        value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "proxy", False, True)
        local_t2p_l690_e5fb00f723_8 = value_8
        value_10 = local_t2p_l690_e5fb00f723_8
        def value_11():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_f0446fde00dd.fn_vendor_cordis_src_utils_ts_t2p_call_vend_2be9d2ebce(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_11()
            return _Function(unit_f0446fde00dd.fn_vendor_cordis_src_utils_ts_t2p_call_vend_2be9d2ebce, invoke, clone, state._function_code(unit_f0446fde00dd.fn_vendor_cordis_src_utils_ts_t2p_call_vend_2be9d2ebce), (state, ))
        value_12 = value_11()
        value_13 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "vendor_cordis_src_utils_ts:6178", "createTraceable", 3.0, "", True, True, value_12, True)
        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_15 = local_t2p_l684_6b13b4dad6_1
        value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_15, True)
        value_17 = "ctx"
        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_17,))
        value_19 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_16, value_18, True)
        value_20 = _Cell(value_19)
        value_21 = local_t2p_l684_6b13b4dad6_1
        value_22 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_21, True)
        value_23 = _Cell(value_22)
        value_24 = local_t2p_l683_80b808841d_0
        value_25 = _Cell(value_24)
        value_26 = _Vector([value_20, value_23, value_25], 3)
        local_t2p_l691_23161ab220_26 = _Cell(value_26)
        value_28 = local_t2p_l691_23161ab220_26
        value_29 = value_28
        value_30 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_13, value_14, value_29, "createTraceable", True, True)
        value_31 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_10, value_30, True)
        value_32 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Reflect", True, True)
        local_t2p_l692_134db50d7d_32 = value_32
        value_34 = local_t2p_l692_134db50d7d_32
        value_35 = "apply"
        value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_35,))
        value_37 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_34, value_36, True)
        local_t2p_l693_291882e2f9_37 = value_37
        value_39 = local_t2p_l692_134db50d7d_32
        value_40 = local_t2p_l693_291882e2f9_37
        value_41 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_39, value_40, True)
        local_t2p_l694_4663863b8a_41 = value_41
        value_43 = local_t2p_l694_4663863b8a_41
        value_44 = local_t2p_l692_134db50d7d_32
        value_45 = local_t2p_l693_291882e2f9_37
        value_46 = local_t2p_l690_e5fb00f723_8
        value_47 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_46, True)
        value_48 = _Cell(value_47)
        value_49 = local_t2p_l688_493fa9e565_5
        value_50 = _Cell(value_49)
        value_51 = local_t2p_l689_b1b645e8d3_6
        value_52 = _Cell(value_51)
        value_53 = _Vector([value_48, value_50, value_52], 3)
        local_t2p_l695_c036deef79_53 = _Cell(value_53)
        value_55 = local_t2p_l695_c036deef79_53
        value_56 = value_55
        value_57 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_43, value_44, value_45, value_56, True)
        value_58 = value_57
        return value_58
        value_59 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_59
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_utils_ts_GeneratorFunc_eba954ad89 = False
def fn_vendor_cordis_src_utils_ts_GeneratorFunc_eba954ad89(state):
    "Generated function: fn_vendor_cordis_src_utils_ts_GeneratorFunc_eba954ad89"
    global _linked_fn_vendor_cordis_src_utils_ts_GeneratorFunc_eba954ad89, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_utils_ts_GeneratorFunc_eba954ad89:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_utils_ts_GeneratorFunc_eba954ad89 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "GeneratorFunction", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value
