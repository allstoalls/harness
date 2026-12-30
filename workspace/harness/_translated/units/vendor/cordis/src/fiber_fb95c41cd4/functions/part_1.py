# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cordis_src_fiber_ts_t2p_construct_6fbde71534 = False
def fn_vendor_cordis_src_fiber_ts_t2p_construct_6fbde71534(state, local_t2p_l238_82cc8a8f4f_0, local_t2p_l239_4a1fc9c484_1, local_t2p_l240_b2de68daa3_2, local_t2p_l241_ea025e53d8_3, local_t2p_l242_b6edf2537f_4, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_construct_6fbde71534"
    if not _by_value:
        local_t2p_l238_82cc8a8f4f_0 = local_t2p_l238_82cc8a8f4f_0._value if not local_t2p_l238_82cc8a8f4f_0._state else local_t2p_l238_82cc8a8f4f_0.get()
        local_t2p_l239_4a1fc9c484_1 = local_t2p_l239_4a1fc9c484_1._value if not local_t2p_l239_4a1fc9c484_1._state else local_t2p_l239_4a1fc9c484_1.get()
        local_t2p_l240_b2de68daa3_2 = local_t2p_l240_b2de68daa3_2._value if not local_t2p_l240_b2de68daa3_2._state else local_t2p_l240_b2de68daa3_2.get()
        local_t2p_l241_ea025e53d8_3 = local_t2p_l241_ea025e53d8_3._value if not local_t2p_l241_ea025e53d8_3._state else local_t2p_l241_ea025e53d8_3.get()
        local_t2p_l242_b6edf2537f_4 = local_t2p_l242_b6edf2537f_4._value if not local_t2p_l242_b6edf2537f_4._state else local_t2p_l242_b6edf2537f_4.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_construct_6fbde71534, unit_51fda80c043a, unit_a0a667bbea49, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_construct_6fbde71534:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_d as unit_a0a667bbea49
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_construct_6fbde71534 = True
    try:
        value_6 = local_t2p_l238_82cc8a8f4f_0
        value_7 = local_t2p_l240_b2de68daa3_2
        value_8 = local_t2p_l239_4a1fc9c484_1
        value_9 = local_t2p_l241_ea025e53d8_3
        value_10 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_9, 0.0, True)
        value_11 = local_t2p_l241_ea025e53d8_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 1.0, True)
        value_13 = local_t2p_l242_b6edf2537f_4
        value_14 = unit_a0a667bbea49.fn_vendor_cordis_src_fiber_ts_t2p_ctor_6331_34ebf14287(state, value_6, value_7, value_8, value_10, value_12, value_13, True)
        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_14673__1c14dd074e = False
def fn_vendor_cordis_src_fiber_ts_t2p_fn_14673__1c14dd074e(state, local_t2p_l310_3975a271aa_0, local_t2p_l311_53ad2dc0e0_1, local_t2p_l312_ab6f8b126c_2, local_t2p_l313_f74b5ddcdd_3, local_t2p_l314_1c638b37ab_4, local_t2p_l315_124c45f2b1_5, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_fn_14673__1c14dd074e"
    if not _by_value:
        local_t2p_l311_53ad2dc0e0_1 = local_t2p_l311_53ad2dc0e0_1._value if not local_t2p_l311_53ad2dc0e0_1._state else local_t2p_l311_53ad2dc0e0_1.get()
        local_t2p_l312_ab6f8b126c_2 = local_t2p_l312_ab6f8b126c_2._value if not local_t2p_l312_ab6f8b126c_2._state else local_t2p_l312_ab6f8b126c_2.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_14673__1c14dd074e, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_14673__1c14dd074e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_14673__1c14dd074e = True
    try:
        value_7 = local_t2p_l311_53ad2dc0e0_1
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_7, True)
        value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_8, "tasks", True)
        local_t2p_l316_152145f1e3_9 = value_9
        value_11 = local_t2p_l316_152145f1e3_9
        value_12 = "delete"
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
        value_14 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_11, value_13, True)
        local_t2p_l317_421895d534_14 = value_14
        value_16 = local_t2p_l316_152145f1e3_9
        value_17 = local_t2p_l317_421895d534_14
        value_18 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_16, value_17, True)
        local_t2p_l318_9016ab678c_18 = value_18
        value_20 = local_t2p_l318_9016ab678c_18
        value_21 = local_t2p_l316_152145f1e3_9
        value_22 = local_t2p_l317_421895d534_14
        value_23 = local_t2p_l312_ab6f8b126c_2
        value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_23, True)
        value_25 = _Cell(value_24)
        value_26 = _Vector([value_25], 1)
        local_t2p_l319_55f9447d0a_26 = _Cell(value_26)
        value_28 = local_t2p_l319_55f9447d0a_26
        value_29 = value_28
        value_30 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_20, value_21, value_22, value_29, True)
        value_31 = value_30
        return value_31
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_14876__7049b89b65 = False
def fn_vendor_cordis_src_fiber_ts_t2p_fn_14876__7049b89b65(state, local_t2p_l526_573d1a5220_0, local_t2p_l527_e0c5459c24_1, local_t2p_l528_c499f3437c_2, local_t2p_l529_e1ecbfe862_3, local_t2p_l530_ba9203539e_4, local_t2p_l531_fc838e851f_5, local_t2p_l532_691e756ac2_6, local_t2p_l533_ecda6dd5e5_7, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_fn_14876__7049b89b65"
    if not _by_value:
        local_t2p_l526_573d1a5220_0 = local_t2p_l526_573d1a5220_0._value if not local_t2p_l526_573d1a5220_0._state else local_t2p_l526_573d1a5220_0.get()
        local_t2p_l527_e0c5459c24_1 = local_t2p_l527_e0c5459c24_1._value if not local_t2p_l527_e0c5459c24_1._state else local_t2p_l527_e0c5459c24_1.get()
        local_t2p_l528_c499f3437c_2 = local_t2p_l528_c499f3437c_2._value if not local_t2p_l528_c499f3437c_2._state else local_t2p_l528_c499f3437c_2.get()
        local_t2p_l529_e1ecbfe862_3 = local_t2p_l529_e1ecbfe862_3._value if not local_t2p_l529_e1ecbfe862_3._state else local_t2p_l529_e1ecbfe862_3.get()
        local_t2p_l533_ecda6dd5e5_7 = local_t2p_l533_ecda6dd5e5_7._value if not local_t2p_l533_ecda6dd5e5_7._state else local_t2p_l533_ecda6dd5e5_7.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_14876__7049b89b65, unit_4d89f1d7a209, unit_51fda80c043a, unit_5af20307eeeb, unit_5b13a77dc822, unit_5eff9a3dc39c, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_14876__7049b89b65:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_6 as unit_5af20307eeeb
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from harness._translated.units.vendor.cosmokit.src import index_58ce598c87 as unit_5eff9a3dc39c
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_14876__7049b89b65 = True
    try:
        value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "safeCollect", False, True)
        local_t2p_l534_4bfc2a95c8_9 = value_9
        value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "effect", False, True)
        local_t2p_l535_ce7ac7303c_11 = value_11
        value_13 = local_t2p_l534_4bfc2a95c8_9
        value_14 = local_t2p_l526_573d1a5220_0
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l528_c499f3437c_2
        value_17 = _Cell(value_16)
        def value_18(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return unit_5af20307eeeb.fn_vendor_cordis_src_fiber_ts_t2p_call_1491_c01425748a(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_19 = capture0._value if not capture0._state else capture0.get()
                value_20 = _Cell(value_19)
                value_21 = capture1._value if not capture1._state else capture1.get()
                value_22 = _storage._copy_e18b50ad06c684(value_21, True)
                value_23 = _Cell(value_22)
                return value_18(value_20, value_23)
            return _Function(unit_5af20307eeeb.fn_vendor_cordis_src_fiber_ts_t2p_call_1491_c01425748a, invoke, clone, state._function_code(unit_5af20307eeeb.fn_vendor_cordis_src_fiber_ts_t2p_call_1491_c01425748a), (state, capture0, capture1,))
        value_24 = value_18(value_15, value_17)
        value_25 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "safeCollect", 1.0, "", False, True, value_24, True)
        value_26 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_13, value_25, True)
        value_27 = local_t2p_l535_ce7ac7303c_11
        value_28 = local_t2p_l528_c499f3437c_2
        value_29 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_28, "execute", True)
        local_t2p_l536_9efe786c56_29 = value_29
        value_31 = local_t2p_l536_9efe786c56_29
        value_32 = "call"
        value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_32,))
        value_34 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_31, value_33, True)
        local_t2p_l537_b6bbef3564_34 = value_34
        value_36 = local_t2p_l536_9efe786c56_29
        value_37 = local_t2p_l537_b6bbef3564_34
        value_38 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_36, value_37, True)
        local_t2p_l538_5b7157ca52_38 = value_38
        value_40 = local_t2p_l538_5b7157ca52_38
        value_41 = local_t2p_l536_9efe786c56_29
        value_42 = local_t2p_l537_b6bbef3564_34
        value_43 = local_t2p_l527_e0c5459c24_1
        value_44 = _Cell(value_43)
        value_45 = _Vector([value_44], 1)
        local_t2p_l539_8d81df9e6d_45 = _Cell(value_45)
        value_47 = local_t2p_l539_8d81df9e6d_45
        value_48 = value_47
        value_49 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_40, value_41, value_42, value_48, True)
        value_50 = value_49
        value_51 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_27, value_50, True)
        local_t2p_l540_bee0969299_51 = True
        value_53 = local_t2p_l540_bee0969299_51
        if value_53:
            value_54 = local_t2p_l535_ce7ac7303c_11
            value_55 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_54, True)
            value_56 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_55, True)
            value_57 = value_56
            value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_57,))
            value_59 = "function"
            value_60 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_59,))
            value_61 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_58, value_60, True)
            value_62 = value_61
            value_63 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_62,))
            value_64 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_63, True)
            if value_64:
                local_t2p_l540_bee0969299_51 = False
                value_65 = local_t2p_l528_c499f3437c_2
                local_t2p_l541_21c83f85b0_65 = value_65
                value_67 = local_t2p_l541_21c83f85b0_65
                value_68 = "collect"
                value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_68,))
                value_70 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_67, value_69, True)
                local_t2p_l542_38d677de85_70 = value_70
                value_72 = local_t2p_l541_21c83f85b0_65
                value_73 = local_t2p_l542_38d677de85_70
                value_74 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_72, value_73, True)
                local_t2p_l543_2f6cc98940_74 = value_74
                value_76 = local_t2p_l543_2f6cc98940_74
                value_77 = local_t2p_l541_21c83f85b0_65
                value_78 = local_t2p_l542_38d677de85_70
                def value_79():
                    nonlocal local_t2p_l526_573d1a5220_0, local_t2p_l527_e0c5459c24_1, local_t2p_l528_c499f3437c_2, local_t2p_l529_e1ecbfe862_3, local_t2p_l533_ecda6dd5e5_7, local_t2p_l540_bee0969299_51
                    value_80 = local_t2p_l535_ce7ac7303c_11
                    value_81 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_80, True)
                    value_82 = _Cell(value_81)
                    value_83 = _Vector([value_82], 1)
                    local_t2p_l544_4bfd037262_83 = _Cell(value_83)
                    value_85 = local_t2p_l544_4bfd037262_83
                    value_86 = value_85
                    return value_86
                value_87 = value_79()
                value_88 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_76, value_77, value_78, value_87, True)
                value_89 = value_88
                raise _Return(value_89)
            else:
                pass
        else:
            pass
        value_90 = local_t2p_l540_bee0969299_51
        if value_90:
            value_91 = state.global_vendor_cosmokit_src_index_ts_t2p_module__15ef790459
            value_91 = value_91._value if not value_91._state else value_91.get()
            value_92 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_91, "isNullable", "isNullable", True)
            value_93 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_94 = local_t2p_l535_ce7ac7303c_11
            value_95 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_94, True)
            value_96 = _Cell(value_95)
            value_97 = _Vector([value_96], 1)
            local_t2p_l545_923cc8f8e1_97 = _Cell(value_97)
            value_99 = local_t2p_l545_923cc8f8e1_97
            value_100 = value_99
            value_101 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_92, value_93, value_100, "isNullable", True, True)
            value_102 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_101, True)
            if value_102:
                local_t2p_l540_bee0969299_51 = False
            else:
                pass
        else:
            pass
        value_103 = local_t2p_l540_bee0969299_51
        if value_103:
            value_104 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
            value_104 = value_104._value if not value_104._state else value_104.get()
            value_105 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_104, "isObject", "isObject", True)
            value_106 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_107 = local_t2p_l535_ce7ac7303c_11
            value_108 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_107, True)
            value_109 = _Cell(value_108)
            value_110 = _Vector([value_109], 1)
            local_t2p_l546_a6850d7b55_110 = _Cell(value_110)
            value_112 = local_t2p_l546_a6850d7b55_110
            value_113 = value_112
            value_114 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_105, value_106, value_113, "isObject", True, True)
            value_115 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_114, True)
            value_116 = not (value_115)
            value_117 = value_116
            value_118 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_117,))
            value_119 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_118, True)
            if value_119:
                local_t2p_l540_bee0969299_51 = False
                value_120 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "TypeError", True, True)
                value_121 = "Invalid effect"
                value_122 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_121,))
                value_123 = _Cell(value_122)
                value_124 = _Vector([value_123], 1)
                local_t2p_l547_9596fa1b52_124 = _Cell(value_124)
                value_126 = local_t2p_l547_9596fa1b52_124
                value_127 = value_126
                value_128 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_120, value_127, True)
                raise _Thrown("_exception_e18b50ad06c684", value_128, True)
            else:
                pass
        else:
            pass
        value_129 = local_t2p_l540_bee0969299_51
        if value_129:
            value_130 = local_t2p_l535_ce7ac7303c_11
            value_131 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_130, True)
            value_132 = "then"
            value_133 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_132,))
            value_134 = unit_de618a50001c.fn_t2p_rt_core_ts_jsIn_399149____b5af548a2d(state, value_131, value_133, True)
            value_135 = value_134
            value_136 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_135,))
            value_137 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_136, True)
            if value_137:
                local_t2p_l540_bee0969299_51 = False
                value_138 = local_t2p_l535_ce7ac7303c_11
                value_139 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_138, True)
                local_t2p_l548_ea772ff224_139 = value_139
                value_141 = local_t2p_l548_ea772ff224_139
                value_142 = "then"
                value_143 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_142,))
                value_144 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_141, value_143, True)
                local_t2p_l549_ee579b0f4e_144 = value_144
                value_146 = local_t2p_l548_ea772ff224_139
                value_147 = local_t2p_l549_ee579b0f4e_144
                value_148 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_146, value_147, True)
                local_t2p_l550_f2642d36b1_148 = value_148
                value_150 = local_t2p_l550_f2642d36b1_148
                value_151 = local_t2p_l548_ea772ff224_139
                value_152 = local_t2p_l549_ee579b0f4e_144
                def value_153():
                    nonlocal local_t2p_l526_573d1a5220_0, local_t2p_l527_e0c5459c24_1, local_t2p_l528_c499f3437c_2, local_t2p_l529_e1ecbfe862_3, local_t2p_l533_ecda6dd5e5_7, local_t2p_l540_bee0969299_51
                    value_154 = local_t2p_l534_4bfc2a95c8_9
                    value_155 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_154, True)
                    value_156 = _Cell(value_155)
                    value_157 = _Vector([value_156], 1)
                    local_t2p_l551_4aa9d21e64_157 = _Cell(value_157)
                    value_159 = local_t2p_l551_4aa9d21e64_157
                    value_160 = value_159
                    return value_160
                value_161 = value_153()
                value_162 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_150, value_151, value_152, value_161, True)
                value_163 = value_162
                raise _Return(value_163)
            else:
                pass
        else:
            pass
        value_164 = local_t2p_l540_bee0969299_51
        if value_164:
            value_165 = local_t2p_l535_ce7ac7303c_11
            value_166 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_165, True)
            value_167 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Symbol", True, True)
            value_168 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_167, "iterator", True)
            value_169 = unit_de618a50001c.fn_t2p_rt_core_ts_jsIn_399149____b5af548a2d(state, value_166, value_168, True)
            value_170 = value_169
            value_171 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_170,))
            value_172 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_171, True)
            if value_172:
                local_t2p_l540_bee0969299_51 = False
                value_173 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "iter", False, True)
                local_t2p_l552_26016538c9_173 = value_173
                def value_175():
                    nonlocal local_t2p_l526_573d1a5220_0, local_t2p_l527_e0c5459c24_1, local_t2p_l528_c499f3437c_2, local_t2p_l529_e1ecbfe862_3, local_t2p_l533_ecda6dd5e5_7, local_t2p_l540_bee0969299_51
                    value_176 = local_t2p_l533_ecda6dd5e5_7
                    local_t2p_l553_2a47907632_176 = value_176
                    value_178 = "error"
                    value_179 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_178,))
                    local_t2p_l554_0f472eb6b2_179 = value_179
                    value_181 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Error", True, True)
                    value_182 = _Vector([], 0)
                    local_t2p_l555_dfdcbc3755_182 = _Cell(value_182)
                    value_184 = local_t2p_l555_dfdcbc3755_182
                    value_185 = value_184
                    value_186 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_181, value_185, True)
                    local_t2p_l556_15b400df29_186 = value_186
                    value_188 = local_t2p_l553_2a47907632_176
                    value_189 = local_t2p_l554_0f472eb6b2_179
                    value_190 = local_t2p_l556_15b400df29_186
                    value_191 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_188, value_189, value_190, True, True)
                    value_192 = local_t2p_l556_15b400df29_186
                    value_193 = value_192
                    value_194 = value_193
                    return value_194
                value_195 = value_175()
                value_196 = local_t2p_l552_26016538c9_173
                def value_197():
                    nonlocal local_t2p_l526_573d1a5220_0, local_t2p_l527_e0c5459c24_1, local_t2p_l528_c499f3437c_2, local_t2p_l529_e1ecbfe862_3, local_t2p_l533_ecda6dd5e5_7, local_t2p_l540_bee0969299_51
                    value_198 = local_t2p_l535_ce7ac7303c_11
                    value_199 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_198, True)
                    local_t2p_l557_e2803761bd_199 = value_199
                    value_201 = local_t2p_l557_e2803761bd_199
                    value_202 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Symbol", True, True)
                    value_203 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_202, "iterator", True)
                    value_204 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_201, value_203, True)
                    local_t2p_l558_a50ee4c0e6_204 = value_204
                    value_206 = local_t2p_l557_e2803761bd_199
                    value_207 = local_t2p_l558_a50ee4c0e6_204
                    value_208 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_206, value_207, True)
                    local_t2p_l559_2c535902bc_208 = value_208
                    value_210 = local_t2p_l559_2c535902bc_208
                    value_211 = local_t2p_l557_e2803761bd_199
                    value_212 = local_t2p_l558_a50ee4c0e6_204
                    value_213 = _Vector([], 0)
                    local_t2p_l560_5d6fc149fa_213 = _Cell(value_213)
                    value_215 = local_t2p_l560_5d6fc149fa_213
                    value_216 = value_215
                    value_217 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_210, value_211, value_212, value_216, True)
                    value_218 = value_217
                    return value_218
                value_219 = value_197()
                value_220 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_196, value_219, True)
                while True:
                    value_221 = True
                    value_222 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_221,))
                    value_223 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_222, True)
                    value_224 = value_223
                    if not value_224:
                        break
                    try:
                        def value_225():
                            nonlocal local_t2p_l526_573d1a5220_0, local_t2p_l527_e0c5459c24_1, local_t2p_l528_c499f3437c_2, local_t2p_l529_e1ecbfe862_3, local_t2p_l533_ecda6dd5e5_7, local_t2p_l540_bee0969299_51
                            value_226 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "result", False, True)
                            local_t2p_l561_b018810c9d_226 = value_226
                            value_228 = local_t2p_l561_b018810c9d_226
                            value_229 = local_t2p_l552_26016538c9_173
                            value_230 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_229, True)
                            local_t2p_l562_5ff29ab6b7_230 = value_230
                            value_232 = local_t2p_l562_5ff29ab6b7_230
                            value_233 = "next"
                            value_234 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_233,))
                            value_235 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_232, value_234, True)
                            local_t2p_l563_4270d02cdb_235 = value_235
                            value_237 = local_t2p_l562_5ff29ab6b7_230
                            value_238 = local_t2p_l563_4270d02cdb_235
                            value_239 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_237, value_238, True)
                            local_t2p_l564_efa1141083_239 = value_239
                            value_241 = local_t2p_l564_efa1141083_239
                            value_242 = local_t2p_l562_5ff29ab6b7_230
                            value_243 = local_t2p_l563_4270d02cdb_235
                            value_244 = _Vector([], 0)
                            local_t2p_l565_579a05e406_244 = _Cell(value_244)
                            value_246 = local_t2p_l565_579a05e406_244
                            value_247 = value_246
                            value_248 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_241, value_242, value_243, value_247, True)
                            value_249 = value_248
                            value_250 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_228, value_249, True)
                            value_251 = local_t2p_l534_4bfc2a95c8_9
                            value_252 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_251, True)
                            value_253 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            value_254 = local_t2p_l561_b018810c9d_226
                            value_255 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_254, True)
                            value_256 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_255, "value", True)
                            value_257 = _Cell(value_256)
                            value_258 = _Vector([value_257], 1)
                            local_t2p_l566_9f1d9cc683_258 = _Cell(value_258)
                            value_260 = local_t2p_l566_9f1d9cc683_258
                            value_261 = value_260
                            value_262 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_252, value_253, value_261, "safeCollect", True, True)
                            value_263 = local_t2p_l561_b018810c9d_226
                            value_264 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_263, True)
                            value_265 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_264, "done", True)
                            value_266 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_265, True)
                            if value_266:
                                value_267 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                raise _Return(value_267)
                            else:
                                pass
                        value_225()
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        pass
                    except _Continue:
                        continue
                    except _Break:
                        break
            else:
                pass
        else:
            pass
        value_268 = local_t2p_l540_bee0969299_51
        if value_268:
            value_269 = local_t2p_l535_ce7ac7303c_11
            value_270 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_269, True)
            value_271 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Symbol", True, True)
            value_272 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_271, "asyncIterator", True)
            value_273 = unit_de618a50001c.fn_t2p_rt_core_ts_jsIn_399149____b5af548a2d(state, value_270, value_272, True)
            value_274 = value_273
            value_275 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_274,))
            value_276 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_275, True)
            if value_276:
                local_t2p_l540_bee0969299_51 = False
                value_277 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "iter", False, True)
                local_t2p_l567_87123bd059_277 = value_277
                value_279 = local_t2p_l567_87123bd059_277
                def value_280():
                    nonlocal local_t2p_l526_573d1a5220_0, local_t2p_l527_e0c5459c24_1, local_t2p_l528_c499f3437c_2, local_t2p_l529_e1ecbfe862_3, local_t2p_l533_ecda6dd5e5_7, local_t2p_l540_bee0969299_51
                    value_281 = local_t2p_l535_ce7ac7303c_11
                    value_282 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_281, True)
                    local_t2p_l568_4d938ee070_282 = value_282
                    value_284 = local_t2p_l568_4d938ee070_282
                    value_285 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Symbol", True, True)
                    value_286 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_285, "asyncIterator", True)
                    value_287 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_284, value_286, True)
                    local_t2p_l569_e4066fede4_287 = value_287
                    value_289 = local_t2p_l568_4d938ee070_282
                    value_290 = local_t2p_l569_e4066fede4_287
                    value_291 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_289, value_290, True)
                    local_t2p_l570_031a6232cd_291 = value_291
                    value_293 = local_t2p_l570_031a6232cd_291
                    value_294 = local_t2p_l568_4d938ee070_282
                    value_295 = local_t2p_l569_e4066fede4_287
                    value_296 = _Vector([], 0)
                    local_t2p_l571_1d9b267f7c_296 = _Cell(value_296)
                    value_298 = local_t2p_l571_1d9b267f7c_296
                    value_299 = value_298
                    value_300 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_293, value_294, value_295, value_299, True)
                    value_301 = value_300
                    return value_301
                value_302 = value_280()
                value_303 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_279, value_302, True)
                value_304 = local_t2p_l528_c499f3437c_2
                value_305 = _Cell(value_304)
                value_306 = local_t2p_l529_e1ecbfe862_3
                value_307 = _Cell(value_306)
                value_308 = local_t2p_l533_ecda6dd5e5_7
                value_309 = _Cell(value_308)
                value_310 = local_t2p_l534_4bfc2a95c8_9
                value_311 = _Cell(value_310)
                value_312 = local_t2p_l567_87123bd059_277
                value_313 = _Cell(value_312)
                value_314 = local_t2p_l526_573d1a5220_0
                value_315 = _Cell(value_314)
                def value_316(capture0, capture1, capture2, capture3, capture4, capture5):
                    def invoke(argument6, argument7):
                        return unit_5af20307eeeb.fn_vendor_cordis_src_fiber_ts_t2p_async_arr_d5d00d5d65(state, capture0, capture1, capture2, capture3, capture4, capture5, _Cell(argument6), _Cell(argument7))
                    def clone():
                        value_317 = capture0._value if not capture0._state else capture0.get()
                        value_318 = _storage._copy_e18b50ad06c684(value_317, True)
                        value_319 = _Cell(value_318)
                        value_320 = capture1._value if not capture1._state else capture1.get()
                        value_321 = _Cell(value_320)
                        value_322 = capture2._value if not capture2._state else capture2.get()
                        value_323 = _storage._copy_e18b50ad06c684(value_322, True)
                        value_324 = _Cell(value_323)
                        value_325 = capture3._value if not capture3._state else capture3.get()
                        value_326 = _Cell(value_325)
                        value_327 = capture4._value if not capture4._state else capture4.get()
                        value_328 = _Cell(value_327)
                        value_329 = capture5._value if not capture5._state else capture5.get()
                        value_330 = _Cell(value_329)
                        return value_316(value_319, value_321, value_324, value_326, value_328, value_330)
                    return _Function(unit_5af20307eeeb.fn_vendor_cordis_src_fiber_ts_t2p_async_arr_d5d00d5d65, invoke, clone, state._function_code(unit_5af20307eeeb.fn_vendor_cordis_src_fiber_ts_t2p_async_arr_d5d00d5d65), (state, capture0, capture1, capture2, capture3, capture4, capture5,))
                value_331 = value_316(value_305, value_307, value_309, value_311, value_313, value_315)
                value_332 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsAsyncFunction_72852____aaff5219f2(state, "", 0.0, value_331, True)
                value_333 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                def value_334():
                    nonlocal local_t2p_l526_573d1a5220_0, local_t2p_l527_e0c5459c24_1, local_t2p_l528_c499f3437c_2, local_t2p_l529_e1ecbfe862_3, local_t2p_l533_ecda6dd5e5_7, local_t2p_l540_bee0969299_51
                    value_335 = _Vector([], 0)
                    local_t2p_l572_9c6a68fa26_335 = _Cell(value_335)
                    value_337 = local_t2p_l572_9c6a68fa26_335
                    value_338 = value_337
                    return value_338
                value_339 = value_334()
                value_340 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_332, value_333, value_339, "", False, True)
                raise _Return(value_340)
            else:
                pass
        else:
            pass
        value_341 = local_t2p_l540_bee0969299_51
        if value_341:
            value_342 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "TypeError", True, True)
            value_343 = "Invalid effect"
            value_344 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_343,))
            value_345 = _Cell(value_344)
            value_346 = _Vector([value_345], 1)
            local_t2p_l573_faea95a5e7_346 = _Cell(value_346)
            value_348 = local_t2p_l573_faea95a5e7_346
            value_349 = value_348
            value_350 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_342, value_349, True)
            raise _Thrown("_exception_e18b50ad06c684", value_350, True)
        else:
            pass
        value_351 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_351)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1487_1395651834 = False
def fn_vendor_cordis_src_fiber_ts_t2p_call_1487_1395651834(state, local_t2p_l574_0796ad2be3_0, local_t2p_l575_47f4bb310b_1, local_t2p_l576_40d0b7954d_2, local_t2p_l577_ad277bd12b_3, local_t2p_l578_3cf192e1e4_4, local_t2p_l579_5663c96628_5, local_t2p_l580_2e3b90f1e5_6, local_t2p_l581_a21ccbd132_7, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_call_1487_1395651834"
    if not _by_value:
        local_t2p_l574_0796ad2be3_0 = local_t2p_l574_0796ad2be3_0._value if not local_t2p_l574_0796ad2be3_0._state else local_t2p_l574_0796ad2be3_0.get()
        local_t2p_l575_47f4bb310b_1 = local_t2p_l575_47f4bb310b_1._value if not local_t2p_l575_47f4bb310b_1._state else local_t2p_l575_47f4bb310b_1.get()
        local_t2p_l576_40d0b7954d_2 = local_t2p_l576_40d0b7954d_2._value if not local_t2p_l576_40d0b7954d_2._state else local_t2p_l576_40d0b7954d_2.get()
        local_t2p_l577_ad277bd12b_3 = local_t2p_l577_ad277bd12b_3._value if not local_t2p_l577_ad277bd12b_3._state else local_t2p_l577_ad277bd12b_3.get()
        local_t2p_l578_3cf192e1e4_4 = local_t2p_l578_3cf192e1e4_4._value if not local_t2p_l578_3cf192e1e4_4._state else local_t2p_l578_3cf192e1e4_4.get()
        local_t2p_l579_5663c96628_5 = local_t2p_l579_5663c96628_5._value if not local_t2p_l579_5663c96628_5._state else local_t2p_l579_5663c96628_5.get()
        local_t2p_l581_a21ccbd132_7 = local_t2p_l581_a21ccbd132_7._value if not local_t2p_l581_a21ccbd132_7._state else local_t2p_l581_a21ccbd132_7.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1487_1395651834, unit_51fda80c043a
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1487_1395651834:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1487_1395651834 = True
    try:
        value_9 = local_t2p_l574_0796ad2be3_0
        value_10 = local_t2p_l575_47f4bb310b_1
        value_11 = local_t2p_l576_40d0b7954d_2
        value_12 = local_t2p_l577_ad277bd12b_3
        value_13 = local_t2p_l581_a21ccbd132_7
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l578_3cf192e1e4_4
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l579_5663c96628_5
        value_18 = _Cell(value_17)
        value_19 = local_t2p_l581_a21ccbd132_7
        value_20 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_19, 0.0, True)
        value_21 = fn_vendor_cordis_src_fiber_ts_t2p_fn_14876__7049b89b65(state, value_9, value_10, value_11, value_12, value_14, value_16, value_18, value_20, True)
        return value_21
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1805_34ecf90f4a = False
def fn_vendor_cordis_src_fiber_ts_t2p_call_1805_34ecf90f4a(state, local_t2p_l667_78a377b956_0, local_t2p_l668_105b601752_1, local_t2p_l669_b5eb9cb06d_2, local_t2p_l670_82db0306ec_3, local_t2p_l671_de96e09137_4, local_t2p_l672_cebd02ed0f_5, local_t2p_l673_c96414d41c_6, local_t2p_l674_d1ce2788bf_7, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_call_1805_34ecf90f4a"
    if not _by_value:
        local_t2p_l667_78a377b956_0 = local_t2p_l667_78a377b956_0._value if not local_t2p_l667_78a377b956_0._state else local_t2p_l667_78a377b956_0.get()
        local_t2p_l668_105b601752_1 = local_t2p_l668_105b601752_1._value if not local_t2p_l668_105b601752_1._state else local_t2p_l668_105b601752_1.get()
        local_t2p_l669_b5eb9cb06d_2 = local_t2p_l669_b5eb9cb06d_2._value if not local_t2p_l669_b5eb9cb06d_2._state else local_t2p_l669_b5eb9cb06d_2.get()
        local_t2p_l670_82db0306ec_3 = local_t2p_l670_82db0306ec_3._value if not local_t2p_l670_82db0306ec_3._state else local_t2p_l670_82db0306ec_3.get()
        local_t2p_l671_de96e09137_4 = local_t2p_l671_de96e09137_4._value if not local_t2p_l671_de96e09137_4._state else local_t2p_l671_de96e09137_4.get()
        local_t2p_l672_cebd02ed0f_5 = local_t2p_l672_cebd02ed0f_5._value if not local_t2p_l672_cebd02ed0f_5._state else local_t2p_l672_cebd02ed0f_5.get()
        local_t2p_l674_d1ce2788bf_7 = local_t2p_l674_d1ce2788bf_7._value if not local_t2p_l674_d1ce2788bf_7._state else local_t2p_l674_d1ce2788bf_7.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1805_34ecf90f4a, unit_065c0f55de4e, unit_51fda80c043a
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1805_34ecf90f4a:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_3 as unit_065c0f55de4e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1805_34ecf90f4a = True
    try:
        value_9 = local_t2p_l667_78a377b956_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l668_105b601752_1
        value_12 = local_t2p_l669_b5eb9cb06d_2
        value_13 = local_t2p_l670_82db0306ec_3
        value_14 = local_t2p_l674_d1ce2788bf_7
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l671_de96e09137_4
        value_17 = _Cell(value_16)
        value_18 = local_t2p_l672_cebd02ed0f_5
        value_19 = _Cell(value_18)
        value_20 = local_t2p_l674_d1ce2788bf_7
        value_21 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_20, 0.0, True)
        value_22 = unit_065c0f55de4e.fn_vendor_cordis_src_fiber_ts_t2p_fn_18057__f90eae88fc(state, value_10, value_11, value_12, value_13, value_15, value_17, value_19, value_21, True)
        return value_22
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1908_dae901bbba = False
def fn_vendor_cordis_src_fiber_ts_t2p_call_1908_dae901bbba(state, local_t2p_l824_24222d541b_0, local_t2p_l825_ee2860b1a6_1, local_t2p_l826_eb84f48600_2, local_t2p_l827_cb9fe9de61_3, local_t2p_l828_23cbb029ff_4, local_t2p_l829_99e41982d7_5, local_t2p_l830_503ec3ddf1_6, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_call_1908_dae901bbba"
    if not _by_value:
        local_t2p_l824_24222d541b_0 = local_t2p_l824_24222d541b_0._value if not local_t2p_l824_24222d541b_0._state else local_t2p_l824_24222d541b_0.get()
        local_t2p_l825_ee2860b1a6_1 = local_t2p_l825_ee2860b1a6_1._value if not local_t2p_l825_ee2860b1a6_1._state else local_t2p_l825_ee2860b1a6_1.get()
        local_t2p_l826_eb84f48600_2 = local_t2p_l826_eb84f48600_2._value if not local_t2p_l826_eb84f48600_2._state else local_t2p_l826_eb84f48600_2.get()
        local_t2p_l827_cb9fe9de61_3 = local_t2p_l827_cb9fe9de61_3._value if not local_t2p_l827_cb9fe9de61_3._state else local_t2p_l827_cb9fe9de61_3.get()
        local_t2p_l828_23cbb029ff_4 = local_t2p_l828_23cbb029ff_4._value if not local_t2p_l828_23cbb029ff_4._state else local_t2p_l828_23cbb029ff_4.get()
        local_t2p_l830_503ec3ddf1_6 = local_t2p_l830_503ec3ddf1_6._value if not local_t2p_l830_503ec3ddf1_6._state else local_t2p_l830_503ec3ddf1_6.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1908_dae901bbba, unit_51fda80c043a, unit_a0a667bbea49
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1908_dae901bbba:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_d as unit_a0a667bbea49
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1908_dae901bbba = True
    try:
        value_8 = local_t2p_l824_24222d541b_0
        value_9 = local_t2p_l825_ee2860b1a6_1
        value_10 = local_t2p_l826_eb84f48600_2
        value_11 = local_t2p_l830_503ec3ddf1_6
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l827_cb9fe9de61_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l828_23cbb029ff_4
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l830_503ec3ddf1_6
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 0.0, True)
        value_19 = unit_a0a667bbea49.fn_vendor_cordis_src_fiber_ts_t2p_fn_19082__467543d4fa(state, value_8, value_9, value_10, value_12, value_14, value_16, value_18, True)
        return value_19
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_214_61d26ce14b = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_214_61d26ce14b(state, local_t2p_l999_3cd42adecc_0, local_t2p_l1000_690feb8b54_1, local_t2p_l1001_6a48753693_2, local_t2p_l1002_a29de88e82_3, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_214_61d26ce14b"
    if not _by_value:
        local_t2p_l999_3cd42adecc_0 = local_t2p_l999_3cd42adecc_0._value if not local_t2p_l999_3cd42adecc_0._state else local_t2p_l999_3cd42adecc_0.get()
        local_t2p_l1000_690feb8b54_1 = local_t2p_l1000_690feb8b54_1._value if not local_t2p_l1000_690feb8b54_1._state else local_t2p_l1000_690feb8b54_1.get()
        local_t2p_l1001_6a48753693_2 = local_t2p_l1001_6a48753693_2._value if not local_t2p_l1001_6a48753693_2._state else local_t2p_l1001_6a48753693_2.get()
        local_t2p_l1002_a29de88e82_3 = local_t2p_l1002_a29de88e82_3._value if not local_t2p_l1002_a29de88e82_3._state else local_t2p_l1002_a29de88e82_3.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_214_61d26ce14b, unit_065c0f55de4e, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_214_61d26ce14b:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_3 as unit_065c0f55de4e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_214_61d26ce14b = True
    try:
        value_5 = local_t2p_l1002_a29de88e82_3
        value_6 = local_t2p_l999_3cd42adecc_0
        value_7 = _Cell(value_6)
        value_8 = local_t2p_l1000_690feb8b54_1
        value_9 = _Cell(value_8)
        value_10 = local_t2p_l1001_6a48753693_2
        value_11 = _Cell(value_10)
        def value_12(capture0, capture1, capture2):
            def invoke(argument3):
                return unit_065c0f55de4e.fn_vendor_cordis_src_fiber_ts_t2p_async_214_d19c00422e(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_13 = capture0._value if not capture0._state else capture0.get()
                value_14 = _Cell(value_13)
                value_15 = capture1._value if not capture1._state else capture1.get()
                value_16 = _Cell(value_15)
                value_17 = capture2._value if not capture2._state else capture2.get()
                value_18 = _Cell(value_17)
                return value_12(value_14, value_16, value_18)
            return _Function(unit_065c0f55de4e.fn_vendor_cordis_src_fiber_ts_t2p_async_214_d19c00422e, invoke, clone, state._function_code(unit_065c0f55de4e.fn_vendor_cordis_src_fiber_ts_t2p_async_214_d19c00422e), (state, capture0, capture1, capture2,))
        value_19 = value_12(value_7, value_9, value_11)
        value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_5, value_19, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2363_e5d8ac0be0 = False
def fn_vendor_cordis_src_fiber_ts_t2p_call_2363_e5d8ac0be0(state, local_t2p_l1280_d765974cf1_0, local_t2p_l1281_1d37910f04_1, local_t2p_l1282_a3c76ab328_2, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_call_2363_e5d8ac0be0"
    if not _by_value:
        local_t2p_l1280_d765974cf1_0 = local_t2p_l1280_d765974cf1_0._value if not local_t2p_l1280_d765974cf1_0._state else local_t2p_l1280_d765974cf1_0.get()
        local_t2p_l1281_1d37910f04_1 = local_t2p_l1281_1d37910f04_1._value if not local_t2p_l1281_1d37910f04_1._state else local_t2p_l1281_1d37910f04_1.get()
        local_t2p_l1282_a3c76ab328_2 = local_t2p_l1282_a3c76ab328_2._value if not local_t2p_l1282_a3c76ab328_2._state else local_t2p_l1282_a3c76ab328_2.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2363_e5d8ac0be0, unit_51fda80c043a, unit_60fbd6d9aa40
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2363_e5d8ac0be0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_4 as unit_60fbd6d9aa40
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2363_e5d8ac0be0 = True
    try:
        value_4 = local_t2p_l1280_d765974cf1_0
        value_5 = local_t2p_l1281_1d37910f04_1
        value_6 = local_t2p_l1282_a3c76ab328_2
        value_7 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_6, 0.0, True)
        value_8 = unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_method_23_016cc89be2(state, value_4, value_5, value_7, True)
        return value_8
        return None
    except _Return as returned:
        return returned.value

def fn_vendor_cordis_src_fiber_ts_t2p_fn_25563__1045146efa(state, local_t2p_l1306_3a991e7162_0, local_t2p_l1307_19d812566a_1, local_t2p_l1308_189a6aafe6_2, local_t2p_l1309_270e541cf8_3, local_t2p_l1310_3613d8cd44_4, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_fn_25563__1045146efa"
    if not _by_value:
        local_t2p_l1307_19d812566a_1 = local_t2p_l1307_19d812566a_1._value if not local_t2p_l1307_19d812566a_1._state else local_t2p_l1307_19d812566a_1.get()
    _leaf_result = None
    value_6 = local_t2p_l1307_19d812566a_1
    _leaf_result = value_6
    return _leaf_result

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_f66445f912 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_255_f66445f912(state, local_t2p_l1397_5bbd5d7212_0, local_t2p_l1398_3ea74f2555_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_255_f66445f912"
    if not _by_value:
        local_t2p_l1397_5bbd5d7212_0 = local_t2p_l1397_5bbd5d7212_0._value if not local_t2p_l1397_5bbd5d7212_0._state else local_t2p_l1397_5bbd5d7212_0.get()
        local_t2p_l1398_3ea74f2555_1 = local_t2p_l1398_3ea74f2555_1._value if not local_t2p_l1398_3ea74f2555_1._state else local_t2p_l1398_3ea74f2555_1.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_f66445f912, unit_2f3b6f3333d2, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_f66445f912:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_2 as unit_2f3b6f3333d2
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_f66445f912 = True
    try:
        value_3 = local_t2p_l1398_3ea74f2555_1
        value_4 = local_t2p_l1397_5bbd5d7212_0
        value_5 = _Cell(value_4)
        def value_6(capture0):
            def invoke(argument1):
                return unit_2f3b6f3333d2.fn_vendor_cordis_src_fiber_ts_t2p_async_255_890a4af314(state, capture0, _Cell(argument1))
            def clone():
                value_7 = capture0._value if not capture0._state else capture0.get()
                value_8 = _Cell(value_7)
                return value_6(value_8)
            return _Function(unit_2f3b6f3333d2.fn_vendor_cordis_src_fiber_ts_t2p_async_255_890a4af314, invoke, clone, state._function_code(unit_2f3b6f3333d2.fn_vendor_cordis_src_fiber_ts_t2p_async_255_890a4af314), (state, capture0,))
        value_9 = value_6(value_5)
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_3, value_9, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_401e5c8802 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_255_401e5c8802(state, local_t2p_l1417_99a0287a9e_0, local_t2p_l1418_902e7ed3e9_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_255_401e5c8802"
    if not _by_value:
        local_t2p_l1417_99a0287a9e_0 = local_t2p_l1417_99a0287a9e_0._value if not local_t2p_l1417_99a0287a9e_0._state else local_t2p_l1417_99a0287a9e_0.get()
        local_t2p_l1418_902e7ed3e9_1 = local_t2p_l1418_902e7ed3e9_1._value if not local_t2p_l1418_902e7ed3e9_1._state else local_t2p_l1418_902e7ed3e9_1.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_401e5c8802, unit_514c3ba0a3be, unit_a28d0c353178, unit_a3f5c78ce292
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_401e5c8802:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_8 as unit_514c3ba0a3be
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_401e5c8802 = True
    try:
        value_3 = local_t2p_l1418_902e7ed3e9_1
        value_4 = local_t2p_l1418_902e7ed3e9_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_4, True)
        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_5, "_runner", True)
        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_6, "epoch", True)
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_7, True)
        value_9 = local_t2p_l1418_902e7ed3e9_1
        value_10 = local_t2p_l1417_99a0287a9e_0
        value_11 = _Cell(value_10)
        def value_12(capture0):
            def invoke(argument1):
                return unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_async_255_0fb45b782d(state, capture0, _Cell(argument1))
            def clone():
                value_13 = capture0._value if not capture0._state else capture0.get()
                value_14 = _Cell(value_13)
                return value_12(value_14)
            return _Function(unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_async_255_0fb45b782d, invoke, clone, state._function_code(unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_async_255_0fb45b782d), (state, capture0,))
        value_15 = value_12(value_11)
        value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_9, value_15, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_28091__8fabe61044 = False
def fn_vendor_cordis_src_fiber_ts_t2p_fn_28091__8fabe61044(state, local_t2p_l1464_3128207296_0, local_t2p_l1465_f4a0fcda21_1, local_t2p_l1466_d158c475a8_2, local_t2p_l1467_43e691ddd3_3, local_t2p_l1468_99361554e0_4, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_fn_28091__8fabe61044"
    if not _by_value:
        local_t2p_l1465_f4a0fcda21_1 = local_t2p_l1465_f4a0fcda21_1._value if not local_t2p_l1465_f4a0fcda21_1._state else local_t2p_l1465_f4a0fcda21_1.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_28091__8fabe61044, unit_4d89f1d7a209, unit_51fda80c043a, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_adc6ddd27694, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_28091__8fabe61044:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from harness._translated.units.vendor.cordis.src import fiber_fb95c41cd4 as unit_adc6ddd27694
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_28091__8fabe61044 = True
    try:
        value_6 = local_t2p_l1465_f4a0fcda21_1
        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_6, "_runner", True)
        value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_7, "epoch", True)
        value_9 = state.global_vendor_cordis_src_fiber_ts_INACTIVE_6974_26baace0fb
        value_9 = value_9._value if not value_9._state else value_9.get()
        value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_9, "INACTIVE", True)
        value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_8, value_10, True)
        value_12 = value_11
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_12,))
        value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_13, True)
        if value_14:
            value_15 = local_t2p_l1465_f4a0fcda21_1
            local_t2p_l1469_c888454b4f_15 = value_15
            value_17 = "inertia"
            value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_17,))
            local_t2p_l1470_f9526dd42e_18 = value_18
            value_20 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "undefined", True, True)
            local_t2p_l1471_c1b24d0379_20 = value_20
            value_22 = local_t2p_l1469_c888454b4f_15
            value_23 = local_t2p_l1470_f9526dd42e_18
            value_24 = local_t2p_l1471_c1b24d0379_20
            value_25 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_22, value_23, value_24, True, True)
            value_26 = local_t2p_l1471_c1b24d0379_20
            value_27 = value_26
            value_28 = value_27
        else:
            value_29 = local_t2p_l1465_f4a0fcda21_1
            local_t2p_l1472_3e9a4efca9_29 = value_29
            value_31 = "inertia"
            value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_31,))
            local_t2p_l1473_33b15d7068_32 = value_32
            value_34 = local_t2p_l1465_f4a0fcda21_1
            local_t2p_l1474_7692a397d6_34 = value_34
            value_36 = local_t2p_l1474_7692a397d6_34
            value_37 = "_reload"
            value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_37,))
            value_39 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_36, value_38, True)
            local_t2p_l1475_3ec11760ae_39 = value_39
            value_41 = local_t2p_l1474_7692a397d6_34
            value_42 = local_t2p_l1475_3ec11760ae_39
            value_43 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_41, value_42, True)
            local_t2p_l1476_18da7eec56_43 = value_43
            value_45 = local_t2p_l1476_18da7eec56_43
            value_46 = local_t2p_l1474_7692a397d6_34
            value_47 = local_t2p_l1475_3ec11760ae_39
            value_48 = _Vector([], 0)
            local_t2p_l1477_e6f7eae089_48 = _Cell(value_48)
            value_50 = local_t2p_l1477_e6f7eae089_48
            value_51 = value_50
            value_52 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_45, value_46, value_47, value_51, True)
            value_53 = value_52
            local_t2p_l1478_9de4f182bf_53 = value_53
            value_55 = local_t2p_l1472_3e9a4efca9_29
            value_56 = local_t2p_l1473_33b15d7068_32
            value_57 = local_t2p_l1478_9de4f182bf_53
            value_58 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_55, value_56, value_57, True, True)
            value_59 = local_t2p_l1478_9de4f182bf_53
            value_60 = value_59
            value_61 = value_60
            value_62 = 1.0
            value_63 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_62,))
            return value_63
        value_64 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_64
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_90ff842c39 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_265_90ff842c39(state, local_t2p_l1512_9bdb08a4b7_0, local_t2p_l1513_dfad8940a9_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_265_90ff842c39"
    if not _by_value:
        local_t2p_l1512_9bdb08a4b7_0 = local_t2p_l1512_9bdb08a4b7_0._value if not local_t2p_l1512_9bdb08a4b7_0._state else local_t2p_l1512_9bdb08a4b7_0.get()
        local_t2p_l1513_dfad8940a9_1 = local_t2p_l1513_dfad8940a9_1._value if not local_t2p_l1513_dfad8940a9_1._state else local_t2p_l1513_dfad8940a9_1.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_90ff842c39, unit_51fda80c043a, unit_60fbd6d9aa40, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_90ff842c39:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_4 as unit_60fbd6d9aa40
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_90ff842c39 = True
    try:
        value_3 = local_t2p_l1513_dfad8940a9_1
        value_4 = local_t2p_l1513_dfad8940a9_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_4, "impl_27854", True)
        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_5, "dependents", True)
        local_t2p_l1514_fb6db232c5_6 = value_6
        value_8 = local_t2p_l1514_fb6db232c5_6
        value_9 = "delete"
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
        value_11 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_8, value_10, True)
        local_t2p_l1515_03dadc0f6a_11 = value_11
        value_13 = local_t2p_l1514_fb6db232c5_6
        value_14 = local_t2p_l1515_03dadc0f6a_11
        value_15 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_13, value_14, True)
        local_t2p_l1516_06f61a9aa2_15 = value_15
        value_17 = local_t2p_l1516_06f61a9aa2_15
        value_18 = local_t2p_l1514_fb6db232c5_6
        value_19 = local_t2p_l1515_03dadc0f6a_11
        value_20 = local_t2p_l1513_dfad8940a9_1
        value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_20, True)
        value_22 = _Cell(value_21)
        value_23 = _Vector([value_22], 1)
        local_t2p_l1517_e1e7112b94_23 = _Cell(value_23)
        value_25 = local_t2p_l1517_e1e7112b94_23
        value_26 = value_25
        value_27 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_17, value_18, value_19, value_26, True)
        value_28 = value_27
        value_29 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_28, True)
        value_30 = not (value_29)
        value_31 = value_30
        value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_31,))
        local_t2p_l1518_a18278d261_32 = value_32
        value_34 = local_t2p_l1518_a18278d261_32
        value_35 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_34, True)
        if value_35:
            value_37 = local_t2p_l1518_a18278d261_32
            value_36 = value_37
        else:
            value_38 = local_t2p_l1513_dfad8940a9_1
            value_39 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_38, "impl_27854", True)
            value_40 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_39, "dependents", True)
            value_41 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_40, "size", True)
            value_36 = value_41
        value_42 = value_36
        value_43 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_42, True)
        value_44 = local_t2p_l1513_dfad8940a9_1
        value_45 = local_t2p_l1512_9bdb08a4b7_0
        value_46 = _Cell(value_45)
        def value_47(capture0):
            def invoke(argument1):
                return unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_async_265_2b8b18b9c4(state, capture0, _Cell(argument1))
            def clone():
                value_48 = capture0._value if not capture0._state else capture0.get()
                value_49 = _Cell(value_48)
                return value_47(value_49)
            return _Function(unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_async_265_2b8b18b9c4, invoke, clone, state._function_code(unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_async_265_2b8b18b9c4), (state, capture0,))
        value_50 = value_47(value_46)
        value_51 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_44, value_50, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_275_fb96dd5eab = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_275_fb96dd5eab(state, local_t2p_l1569_796877d639_0, local_t2p_l1570_7c3e50e5c3_1, local_t2p_l1571_b53a56d587_2, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_275_fb96dd5eab"
    if not _by_value:
        local_t2p_l1569_796877d639_0 = local_t2p_l1569_796877d639_0._value if not local_t2p_l1569_796877d639_0._state else local_t2p_l1569_796877d639_0.get()
        local_t2p_l1570_7c3e50e5c3_1 = local_t2p_l1570_7c3e50e5c3_1._value if not local_t2p_l1570_7c3e50e5c3_1._state else local_t2p_l1570_7c3e50e5c3_1.get()
        local_t2p_l1571_b53a56d587_2 = local_t2p_l1571_b53a56d587_2._value if not local_t2p_l1571_b53a56d587_2._state else local_t2p_l1571_b53a56d587_2.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_275_fb96dd5eab, unit_a28d0c353178, unit_cb6cd422308a
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_275_fb96dd5eab:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_f as unit_cb6cd422308a
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_275_fb96dd5eab = True
    try:
        value_4 = local_t2p_l1571_b53a56d587_2
        value_5 = local_t2p_l1571_b53a56d587_2
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_5, True)
        value_7 = local_t2p_l1569_796877d639_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1570_7c3e50e5c3_1
        value_10 = _Cell(value_9)
        def value_11(capture0, capture1):
            def invoke(argument2):
                return unit_cb6cd422308a.fn_vendor_cordis_src_fiber_ts_t2p_async_275_470745c688(state, capture0, capture1, _Cell(argument2))
            def clone():
                value_12 = capture0._value if not capture0._state else capture0.get()
                value_13 = _Cell(value_12)
                value_14 = capture1._value if not capture1._state else capture1.get()
                value_15 = _Cell(value_14)
                return value_11(value_13, value_15)
            return _Function(unit_cb6cd422308a.fn_vendor_cordis_src_fiber_ts_t2p_async_275_470745c688, invoke, clone, state._function_code(unit_cb6cd422308a.fn_vendor_cordis_src_fiber_ts_t2p_async_275_470745c688), (state, capture0, capture1,))
        value_16 = value_11(value_8, value_10)
        value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_4, value_6, value_16, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_274_3b9dac6fe3 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_274_3b9dac6fe3(state, local_t2p_l1618_0b7ee226e5_0, local_t2p_l1619_815cffc3c1_1, local_t2p_l1620_77574b5ffb_2, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_274_3b9dac6fe3"
    if not _by_value:
        local_t2p_l1618_0b7ee226e5_0 = local_t2p_l1618_0b7ee226e5_0._value if not local_t2p_l1618_0b7ee226e5_0._state else local_t2p_l1618_0b7ee226e5_0.get()
        local_t2p_l1619_815cffc3c1_1 = local_t2p_l1619_815cffc3c1_1._value if not local_t2p_l1619_815cffc3c1_1._state else local_t2p_l1619_815cffc3c1_1.get()
        local_t2p_l1620_77574b5ffb_2 = local_t2p_l1620_77574b5ffb_2._value if not local_t2p_l1620_77574b5ffb_2._state else local_t2p_l1620_77574b5ffb_2.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_274_3b9dac6fe3, unit_a28d0c353178, unit_cb6cd422308a
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_274_3b9dac6fe3:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_f as unit_cb6cd422308a
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_274_3b9dac6fe3 = True
    try:
        value_4 = local_t2p_l1620_77574b5ffb_2
        value_5 = local_t2p_l1618_0b7ee226e5_0
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1619_815cffc3c1_1
        value_8 = _Cell(value_7)
        def value_9(capture0, capture1):
            def invoke(argument2):
                return unit_cb6cd422308a.fn_vendor_cordis_src_fiber_ts_t2p_async_274_924f33c988(state, capture0, capture1, _Cell(argument2))
            def clone():
                value_10 = capture0._value if not capture0._state else capture0.get()
                value_11 = _storage._copy_e18b50ad06c684(value_10, True)
                value_12 = _Cell(value_11)
                value_13 = capture1._value if not capture1._state else capture1.get()
                value_14 = _Cell(value_13)
                return value_9(value_12, value_14)
            return _Function(unit_cb6cd422308a.fn_vendor_cordis_src_fiber_ts_t2p_async_274_924f33c988, invoke, clone, state._function_code(unit_cb6cd422308a.fn_vendor_cordis_src_fiber_ts_t2p_async_274_924f33c988), (state, capture0, capture1,))
        value_15 = value_9(value_6, value_8)
        value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_4, value_15, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_arr_17aa01e534 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_arr_17aa01e534(state, local_t2p_l1627_840b758a66_0, local_t2p_l1628_92e2eb1007_1, local_t2p_l1629_225115dc4e_2, local_t2p_l1630_53c0918757_3, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_arr_17aa01e534"
    if not _by_value:
        local_t2p_l1627_840b758a66_0 = local_t2p_l1627_840b758a66_0._value if not local_t2p_l1627_840b758a66_0._state else local_t2p_l1627_840b758a66_0.get()
        local_t2p_l1628_92e2eb1007_1 = local_t2p_l1628_92e2eb1007_1._value if not local_t2p_l1628_92e2eb1007_1._state else local_t2p_l1628_92e2eb1007_1.get()
        local_t2p_l1630_53c0918757_3 = local_t2p_l1630_53c0918757_3._value if not local_t2p_l1630_53c0918757_3._state else local_t2p_l1630_53c0918757_3.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_arr_17aa01e534, unit_514c3ba0a3be, unit_51fda80c043a, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_arr_17aa01e534:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_8 as unit_514c3ba0a3be
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_arr_17aa01e534 = True
    try:
        value_5 = local_t2p_l1627_840b758a66_0
        value_6 = local_t2p_l1630_53c0918757_3
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCreateCall_4046___db38678a25(state, value_5, value_6, True)
        local_t2p_l1631_2c12d76c13_7 = value_7
        value_9 = None
        try:
            try:
                value_11 = local_t2p_l1631_2c12d76c13_7
                value_12 = local_t2p_l1630_53c0918757_3
                value_13 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_12, 0.0, True)
                value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, value_11, "@t2:async:27480:27487:parameterInput", value_13, True)
                value_15 = local_t2p_l1631_2c12d76c13_7
                value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_15, "dispose_27480", "dispose", True, True)
                value_17 = local_t2p_l1631_2c12d76c13_7
                value_18 = local_t2p_l1627_840b758a66_0
                value_19 = _Cell(value_18)
                value_20 = local_t2p_l1628_92e2eb1007_1
                value_21 = _Cell(value_20)
                def value_22(capture0, capture1):
                    def invoke(argument2):
                        return unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_async_274_f1dbeb2226(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_23 = capture0._value if not capture0._state else capture0.get()
                        value_24 = _storage._copy_e18b50ad06c684(value_23, True)
                        value_25 = _Cell(value_24)
                        value_26 = capture1._value if not capture1._state else capture1.get()
                        value_27 = _Cell(value_26)
                        return value_22(value_25, value_27)
                    return _Function(unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_async_274_f1dbeb2226, invoke, clone, state._function_code(unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_async_274_f1dbeb2226), (state, capture0, capture1,))
                value_28 = value_22(value_19, value_21)
                value_29 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncStart_22679____71b9adcd91(state, value_17, value_28, True)
                raise _Return(value_29)
            except _Thrown as value_10:
                if value_10.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l1632_02766829db_29 = _Cell(value_10.value)
                    value_31 = local_t2p_l1631_2c12d76c13_7
                    value_32 = local_t2p_l1632_02766829db_29._value if not local_t2p_l1632_02766829db_29._state else local_t2p_l1632_02766829db_29.get()
                    value_33 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67(state, value_31, value_32, True)
                    value_34 = local_t2p_l1631_2c12d76c13_7
                    value_35 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncResult_8779____c593356314(state, value_34, True)
                    raise _Return(value_35)
                else:
                    raise
        except BaseException as value_10:
            value_9 = value_10
        if not isinstance(value_9, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_9):
                    pass
            except BaseException as value_10:
                value_9 = value_10
        if value_9 is not None:
            raise value_9
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_6b103e952a = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_265_6b103e952a(state, local_t2p_l1657_176301b59b_0, local_t2p_l1658_8720df9d88_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_265_6b103e952a"
    if not _by_value:
        local_t2p_l1657_176301b59b_0 = local_t2p_l1657_176301b59b_0._value if not local_t2p_l1657_176301b59b_0._state else local_t2p_l1657_176301b59b_0.get()
        local_t2p_l1658_8720df9d88_1 = local_t2p_l1658_8720df9d88_1._value if not local_t2p_l1658_8720df9d88_1._state else local_t2p_l1658_8720df9d88_1.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_6b103e952a, unit_60fbd6d9aa40, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_6b103e952a:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_4 as unit_60fbd6d9aa40
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_6b103e952a = True
    try:
        value_3 = local_t2p_l1658_8720df9d88_1
        value_4 = local_t2p_l1658_8720df9d88_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_4, "execution_26746", True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_5, True)
        value_7 = local_t2p_l1658_8720df9d88_1
        value_8 = local_t2p_l1657_176301b59b_0
        value_9 = _Cell(value_8)
        def value_10(capture0):
            def invoke(argument1):
                return unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_async_265_9ce57895f8(state, capture0, _Cell(argument1))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _Cell(value_11)
                return value_10(value_12)
            return _Function(unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_async_265_9ce57895f8, invoke, clone, state._function_code(unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_async_265_9ce57895f8), (state, capture0,))
        value_13 = value_10(value_9)
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_13, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_285_1ae8a2bb27 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_285_1ae8a2bb27(state, local_t2p_l1747_13cc937230_0, local_t2p_l1748_bf64237973_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_285_1ae8a2bb27"
    if not _by_value:
        local_t2p_l1747_13cc937230_0 = local_t2p_l1747_13cc937230_0._value if not local_t2p_l1747_13cc937230_0._state else local_t2p_l1747_13cc937230_0.get()
        local_t2p_l1748_bf64237973_1 = local_t2p_l1748_bf64237973_1._value if not local_t2p_l1748_bf64237973_1._state else local_t2p_l1748_bf64237973_1.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_285_1ae8a2bb27, unit_a28d0c353178, unit_a3f5c78ce292, unit_dcd72f028c34
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_285_1ae8a2bb27:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_9 as unit_dcd72f028c34
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_285_1ae8a2bb27 = True
    try:
        value_3 = local_t2p_l1748_bf64237973_1
        value_4 = local_t2p_l1748_bf64237973_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_4, True)
        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_5, "inertia", True)
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_6, True)
        value_8 = local_t2p_l1748_bf64237973_1
        value_9 = local_t2p_l1747_13cc937230_0
        value_10 = _Cell(value_9)
        def value_11(capture0):
            def invoke(argument1):
                return unit_dcd72f028c34.fn_vendor_cordis_src_fiber_ts_t2p_async_285_25bf252729(state, capture0, _Cell(argument1))
            def clone():
                value_12 = capture0._value if not capture0._state else capture0.get()
                value_13 = _Cell(value_12)
                return value_11(value_13)
            return _Function(unit_dcd72f028c34.fn_vendor_cordis_src_fiber_ts_t2p_async_285_25bf252729, invoke, clone, state._function_code(unit_dcd72f028c34.fn_vendor_cordis_src_fiber_ts_t2p_async_285_25bf252729), (state, capture0,))
        value_14 = value_11(value_10)
        value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_8, value_14, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_285_ef4c1d447b = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_285_ef4c1d447b(state, local_t2p_l1757_1d9acc1885_0, local_t2p_l1758_fe53652931_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_285_ef4c1d447b"
    if not _by_value:
        local_t2p_l1757_1d9acc1885_0 = local_t2p_l1757_1d9acc1885_0._value if not local_t2p_l1757_1d9acc1885_0._state else local_t2p_l1757_1d9acc1885_0.get()
        local_t2p_l1758_fe53652931_1 = local_t2p_l1758_fe53652931_1._value if not local_t2p_l1758_fe53652931_1._state else local_t2p_l1758_fe53652931_1.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_285_ef4c1d447b, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_285_ef4c1d447b:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_285_ef4c1d447b = True
    try:
        value_3 = local_t2p_l1758_fe53652931_1
        value_4 = local_t2p_l1757_1d9acc1885_0
        value_5 = _Cell(value_4)
        def value_6(capture0):
            def invoke(argument1):
                return fn_vendor_cordis_src_fiber_ts_t2p_async_285_1ae8a2bb27(state, capture0, _Cell(argument1))
            def clone():
                value_7 = capture0._value if not capture0._state else capture0.get()
                value_8 = _Cell(value_7)
                return value_6(value_8)
            return _Function(fn_vendor_cordis_src_fiber_ts_t2p_async_285_1ae8a2bb27, invoke, clone, state._function_code(fn_vendor_cordis_src_fiber_ts_t2p_async_285_1ae8a2bb27), (state, capture0,))
        value_9 = value_6(value_5)
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_3, value_9, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_288_e5e57c4ff5 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_288_e5e57c4ff5(state, local_t2p_l1791_50f7ecbecc_0, local_t2p_l1792_aca0c38372_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_288_e5e57c4ff5"
    if not _by_value:
        local_t2p_l1791_50f7ecbecc_0 = local_t2p_l1791_50f7ecbecc_0._value if not local_t2p_l1791_50f7ecbecc_0._state else local_t2p_l1791_50f7ecbecc_0.get()
        local_t2p_l1792_aca0c38372_1 = local_t2p_l1792_aca0c38372_1._value if not local_t2p_l1792_aca0c38372_1._state else local_t2p_l1792_aca0c38372_1.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_288_e5e57c4ff5, unit_065c0f55de4e, unit_5af20307eeeb, unit_a28d0c353178, unit_a3f5c78ce292
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_288_e5e57c4ff5:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_3 as unit_065c0f55de4e
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_6 as unit_5af20307eeeb
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_288_e5e57c4ff5 = True
    try:
        value_3 = local_t2p_l1792_aca0c38372_1
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_3, True)
        value_5 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_4, True)
        if value_5:
            value_6 = local_t2p_l1792_aca0c38372_1
            value_7 = local_t2p_l1791_50f7ecbecc_0
            value_8 = _Cell(value_7)
            def value_9(capture0):
                def invoke(argument1):
                    return unit_5af20307eeeb.fn_vendor_cordis_src_fiber_ts_t2p_async_288_a3728f294d(state, capture0, _Cell(argument1))
                def clone():
                    value_10 = capture0._value if not capture0._state else capture0.get()
                    value_11 = _Cell(value_10)
                    return value_9(value_11)
                return _Function(unit_5af20307eeeb.fn_vendor_cordis_src_fiber_ts_t2p_async_288_a3728f294d, invoke, clone, state._function_code(unit_5af20307eeeb.fn_vendor_cordis_src_fiber_ts_t2p_async_288_a3728f294d), (state, capture0,))
            value_12 = value_9(value_8)
            value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_12, True)
        else:
            value_14 = local_t2p_l1792_aca0c38372_1
            value_15 = local_t2p_l1791_50f7ecbecc_0
            value_16 = _Cell(value_15)
            def value_17(capture0):
                def invoke(argument1):
                    return unit_065c0f55de4e.fn_vendor_cordis_src_fiber_ts_t2p_async_288_b363de78dc(state, capture0, _Cell(argument1))
                def clone():
                    value_18 = capture0._value if not capture0._state else capture0.get()
                    value_19 = _Cell(value_18)
                    return value_17(value_19)
                return _Function(unit_065c0f55de4e.fn_vendor_cordis_src_fiber_ts_t2p_async_288_b363de78dc, invoke, clone, state._function_code(unit_065c0f55de4e.fn_vendor_cordis_src_fiber_ts_t2p_async_288_b363de78dc), (state, capture0,))
            value_20 = value_17(value_16)
            value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_14, value_20, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_288_2d11dbbd63 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_288_2d11dbbd63(state, local_t2p_l1797_583abe6cce_0, local_t2p_l1798_f92d3c0738_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_288_2d11dbbd63"
    if not _by_value:
        local_t2p_l1797_583abe6cce_0 = local_t2p_l1797_583abe6cce_0._value if not local_t2p_l1797_583abe6cce_0._state else local_t2p_l1797_583abe6cce_0.get()
        local_t2p_l1798_f92d3c0738_1 = local_t2p_l1798_f92d3c0738_1._value if not local_t2p_l1798_f92d3c0738_1._state else local_t2p_l1798_f92d3c0738_1.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_288_2d11dbbd63, unit_60fbd6d9aa40, unit_a28d0c353178, unit_a3f5c78ce292
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_288_2d11dbbd63:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_4 as unit_60fbd6d9aa40
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_288_2d11dbbd63 = True
    try:
        value_3 = local_t2p_l1798_f92d3c0738_1
        value_4 = local_t2p_l1798_f92d3c0738_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_4, True)
        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_5, "ctx", True)
        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_6, "fiber", True)
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_7, True)
        value_9 = local_t2p_l1798_f92d3c0738_1
        value_10 = local_t2p_l1797_583abe6cce_0
        value_11 = _Cell(value_10)
        def value_12(capture0):
            def invoke(argument1):
                return unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_async_288_ef3299d741(state, capture0, _Cell(argument1))
            def clone():
                value_13 = capture0._value if not capture0._state else capture0.get()
                value_14 = _Cell(value_13)
                return value_12(value_14)
            return _Function(unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_async_288_ef3299d741, invoke, clone, state._function_code(unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_async_288_ef3299d741), (state, capture0,))
        value_15 = value_12(value_11)
        value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_9, value_15, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_103_9c3ee4b6d4 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_103_9c3ee4b6d4(state, local_t2p_l1985_5cf8a280ac_0, local_t2p_l1986_f10bbc911d_1, local_t2p_l1987_b6d538e9cc_2, local_t2p_l1988_484bf9175f_3, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_103_9c3ee4b6d4"
    if not _by_value:
        local_t2p_l1985_5cf8a280ac_0 = local_t2p_l1985_5cf8a280ac_0._value if not local_t2p_l1985_5cf8a280ac_0._state else local_t2p_l1985_5cf8a280ac_0.get()
        local_t2p_l1986_f10bbc911d_1 = local_t2p_l1986_f10bbc911d_1._value if not local_t2p_l1986_f10bbc911d_1._state else local_t2p_l1986_f10bbc911d_1.get()
        local_t2p_l1987_b6d538e9cc_2 = local_t2p_l1987_b6d538e9cc_2._value if not local_t2p_l1987_b6d538e9cc_2._state else local_t2p_l1987_b6d538e9cc_2.get()
        local_t2p_l1988_484bf9175f_3 = local_t2p_l1988_484bf9175f_3._value if not local_t2p_l1988_484bf9175f_3._state else local_t2p_l1988_484bf9175f_3.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_103_9c3ee4b6d4, unit_46d50e75275d, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f12dc68dab1e
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_103_9c3ee4b6d4:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_e as unit_46d50e75275d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_7 as unit_f12dc68dab1e
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_103_9c3ee4b6d4 = True
    try:
        value_5 = local_t2p_l1988_484bf9175f_3
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_5, True)
        local_t2p_l1989_b097d7e915_6 = value_6
        value_8 = local_t2p_l1989_b097d7e915_6
        value_9 = "_updateState"
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
        value_11 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_8, value_10, True)
        local_t2p_l1990_3d7817d003_11 = value_11
        value_13 = local_t2p_l1989_b097d7e915_6
        value_14 = local_t2p_l1990_3d7817d003_11
        value_15 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_13, value_14, True)
        local_t2p_l1991_c8a5228dd7_15 = value_15
        value_17 = local_t2p_l1991_c8a5228dd7_15
        value_18 = local_t2p_l1989_b097d7e915_6
        value_19 = local_t2p_l1990_3d7817d003_11
        value_20 = local_t2p_l1987_b6d538e9cc_2
        value_21 = _Cell(value_20)
        def value_22(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return unit_f12dc68dab1e.fn_vendor_cordis_src_fiber_ts_t2p_call_1109_0fa5e53929(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_23 = capture0._value if not capture0._state else capture0.get()
                value_24 = _Cell(value_23)
                return value_22(value_24)
            return _Function(unit_f12dc68dab1e.fn_vendor_cordis_src_fiber_ts_t2p_call_1109_0fa5e53929, invoke, clone, state._function_code(unit_f12dc68dab1e.fn_vendor_cordis_src_fiber_ts_t2p_call_1109_0fa5e53929), (state, capture0,))
        value_25 = value_22(value_21)
        value_26 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 0.0, "", False, True, value_25, True)
        value_27 = _Cell(value_26)
        value_28 = _Vector([value_27], 1)
        local_t2p_l1992_067d0656f1_28 = _Cell(value_28)
        value_30 = local_t2p_l1992_067d0656f1_28
        value_31 = value_30
        value_32 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_17, value_18, value_19, value_31, True)
        value_33 = value_32
        value_34 = local_t2p_l1988_484bf9175f_3
        value_35 = local_t2p_l1985_5cf8a280ac_0
        value_36 = _Cell(value_35)
        value_37 = local_t2p_l1986_f10bbc911d_1
        value_38 = _Cell(value_37)
        value_39 = local_t2p_l1987_b6d538e9cc_2
        value_40 = _Cell(value_39)
        def value_41(capture0, capture1, capture2):
            def invoke(argument3):
                return unit_46d50e75275d.fn_vendor_cordis_src_fiber_ts_t2p_async_103_412a22acdb(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_42 = capture0._value if not capture0._state else capture0.get()
                value_43 = _storage._copy_e18b50ad06c684(value_42, True)
                value_44 = _Cell(value_43)
                value_45 = capture1._value if not capture1._state else capture1.get()
                value_46 = _storage._copy_e18b50ad06c684(value_45, True)
                value_47 = _Cell(value_46)
                value_48 = capture2._value if not capture2._state else capture2.get()
                value_49 = _Cell(value_48)
                return value_41(value_44, value_47, value_49)
            return _Function(unit_46d50e75275d.fn_vendor_cordis_src_fiber_ts_t2p_async_103_412a22acdb, invoke, clone, state._function_code(unit_46d50e75275d.fn_vendor_cordis_src_fiber_ts_t2p_async_103_412a22acdb), (state, capture0, capture1, capture2,))
        value_50 = value_41(value_36, value_38, value_40)
        value_51 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_34, value_50, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_construct_40bf2526d8 = False
def fn_vendor_cordis_src_fiber_ts_t2p_construct_40bf2526d8(state, local_t2p_l2246_14a87b5388_0, local_t2p_l2247_5465214602_1, local_t2p_l2248_74cce6a289_2, local_t2p_l2249_a7ee77522f_3, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_construct_40bf2526d8"
    if not _by_value:
        local_t2p_l2246_14a87b5388_0 = local_t2p_l2246_14a87b5388_0._value if not local_t2p_l2246_14a87b5388_0._state else local_t2p_l2246_14a87b5388_0.get()
        local_t2p_l2247_5465214602_1 = local_t2p_l2247_5465214602_1._value if not local_t2p_l2247_5465214602_1._state else local_t2p_l2247_5465214602_1.get()
        local_t2p_l2248_74cce6a289_2 = local_t2p_l2248_74cce6a289_2._value if not local_t2p_l2248_74cce6a289_2._state else local_t2p_l2248_74cce6a289_2.get()
        local_t2p_l2249_a7ee77522f_3 = local_t2p_l2249_a7ee77522f_3._value if not local_t2p_l2249_a7ee77522f_3._state else local_t2p_l2249_a7ee77522f_3.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_construct_40bf2526d8, unit_51fda80c043a, unit_60fbd6d9aa40
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_construct_40bf2526d8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_4 as unit_60fbd6d9aa40
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_construct_40bf2526d8 = True
    try:
        value_5 = local_t2p_l2246_14a87b5388_0
        value_6 = local_t2p_l2247_5465214602_1
        value_7 = local_t2p_l2248_74cce6a289_2
        value_8 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_7, 0.0, True)
        value_9 = local_t2p_l2248_74cce6a289_2
        value_10 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_9, 1.0, True)
        value_11 = local_t2p_l2248_74cce6a289_2
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 2.0, True)
        value_13 = local_t2p_l2248_74cce6a289_2
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 3.0, True)
        value_15 = local_t2p_l2248_74cce6a289_2
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 4.0, True)
        value_17 = local_t2p_l2249_a7ee77522f_3
        value_18 = _Cell(value_17)
        value_19 = unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_ctor_7210_ab59a3994b(state, value_5, value_6, value_8, value_10, value_12, value_14, value_16, value_18, True)
        return value_19
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_module_re_d6f08744b8 = False
def fn_vendor_cordis_src_fiber_ts_t2p_module_re_d6f08744b8(state):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_module_re_d6f08744b8"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_module_re_d6f08744b8, unit_adc6ddd27694
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_module_re_d6f08744b8:
        from harness._translated.units.vendor.cordis.src import fiber_fb95c41cd4 as unit_adc6ddd27694
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_module_re_d6f08744b8 = True
    _leaf_result = None
    value_1 = state.global_vendor_cordis_src_fiber_ts_t2p_module_re_f7771feba9
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn_vendor_cordis_src_fiber_ts_t2p_export_ve_207dc07704 = False
def fn_vendor_cordis_src_fiber_ts_t2p_export_ve_207dc07704(state):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_export_ve_207dc07704"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_export_ve_207dc07704, unit_adc6ddd27694
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_export_ve_207dc07704:
        from harness._translated.units.vendor.cordis.src import fiber_fb95c41cd4 as unit_adc6ddd27694
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_export_ve_207dc07704 = True
    _leaf_result = None
    value_1 = state.global_vendor_cordis_src_fiber_ts_Fiber_7216____ba61acbb0e
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn_vendor_cordis_src_fiber_ts__initializati_6cd9713512 = False
def fn_vendor_cordis_src_fiber_ts__initializati_6cd9713512(state) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts__initializati_6cd9713512"
    global _linked_fn_vendor_cordis_src_fiber_ts__initializati_6cd9713512, unit_46d50e75275d, unit_5f1acd6a945c, unit_adc6ddd27694, unit_cb6cd422308a, unit_d8d0bbb06088, unit_f12dc68dab1e, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_fiber_ts__initializati_6cd9713512:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_e as unit_46d50e75275d
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.vendor.cordis.src import fiber_fb95c41cd4 as unit_adc6ddd27694
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_f as unit_cb6cd422308a
        from pcc_node_runtime.runtime.units.runtime_source import node_module_location_1bca433dce as unit_d8d0bbb06088
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_7 as unit_f12dc68dab1e
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_fiber_ts__initializati_6cd9713512 = True
    try:
        value_1 = state.global_vendor_cordis_src_fiber_ts_t2p_module_re_f7771feba9
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke():
                return unit_f12dc68dab1e.fn_vendor_cordis_src_fiber_ts_t2p_module_de_0353123032(state)
            def clone():
                return value_2()
            return _Function(unit_f12dc68dab1e.fn_vendor_cordis_src_fiber_ts_t2p_module_de_0353123032, invoke, clone, state._function_code(unit_f12dc68dab1e.fn_vendor_cordis_src_fiber_ts_t2p_module_de_0353123032), (state, ))
        value_3 = value_2()
        def value_4():
            def invoke():
                return unit_cb6cd422308a.fn_vendor_cordis_src_fiber_ts_t2p_module_bo_61e4ddda1b(state)
            def clone():
                return value_4()
            return _Function(unit_cb6cd422308a.fn_vendor_cordis_src_fiber_ts_t2p_module_bo_61e4ddda1b, invoke, clone, state._function_code(unit_cb6cd422308a.fn_vendor_cordis_src_fiber_ts_t2p_module_bo_61e4ddda1b), (state, ))
        value_5 = value_4()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleConfigure_4875__aba4a9a57c(state, value_1, value_3, value_5, True)
        value_7 = state.global_vendor_cordis_src_fiber_ts_t2p_module_re_f7771feba9
        value_7 = value_7._value if not value_7._state else value_7.get()
        def value_8():
            def invoke():
                return unit_46d50e75275d.fn_vendor_cordis_src_fiber_ts_t2p_module_ex_b7a8ae46dd(state)
            def clone():
                return value_8()
            return _Function(unit_46d50e75275d.fn_vendor_cordis_src_fiber_ts_t2p_module_ex_b7a8ae46dd, invoke, clone, state._function_code(unit_46d50e75275d.fn_vendor_cordis_src_fiber_ts_t2p_module_ex_b7a8ae46dd), (state, ))
        value_9 = value_8()
        def value_10():
            def invoke():
                return unit_f12dc68dab1e.fn_vendor_cordis_src_fiber_ts_t2p_module_im_39851cb6bb(state)
            def clone():
                return value_10()
            return _Function(unit_f12dc68dab1e.fn_vendor_cordis_src_fiber_ts_t2p_module_im_39851cb6bb, invoke, clone, state._function_code(unit_f12dc68dab1e.fn_vendor_cordis_src_fiber_ts_t2p_module_im_39851cb6bb), (state, ))
        value_11 = value_10()
        value_12 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleExports_e8b085077c(state, value_7, value_9, value_11, True)
        value_13 = state.global_vendor_cordis_src_fiber_ts_t2p_module_re_f7771feba9
        value_13 = value_13._value if not value_13._state else value_13.get()
        value_14 = unit_d8d0bbb06088.fn_t2p_rt_node_module_location_ts_jsNodeReg_73546d8dfd(state, value_13, "vendor/cordis/src/fiber.ts", True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_effectInertia_4172864687 = False
def fn_vendor_cordis_src_fiber_ts_effectInertia_4172864687(state):
    "Generated function: fn_vendor_cordis_src_fiber_ts_effectInertia_4172864687"
    global _linked_fn_vendor_cordis_src_fiber_ts_effectInertia_4172864687, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_fiber_ts_effectInertia_4172864687:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_fiber_ts_effectInertia_4172864687 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "effectInertia", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_module_re_5282be3b31 = False
def fn_vendor_cordis_src_fiber_ts_t2p_module_re_5282be3b31(state):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_module_re_5282be3b31"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_module_re_5282be3b31, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_module_re_5282be3b31:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_module_re_5282be3b31 = True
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
