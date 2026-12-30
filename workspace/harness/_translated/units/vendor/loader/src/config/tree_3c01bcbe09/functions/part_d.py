# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_loader_src_config_tree_ts_t2p_cto_545d8c10fa = False
def fn_vendor_loader_src_config_tree_ts_t2p_cto_545d8c10fa(state, local_t2p_l75_8904cfc5f1_0, local_t2p_l76_7abea40ec6_1, local_t2p_l77_93acd82ba8_2, local_t2p_l78_74f2c69a00_3, local_t2p_l79_e582939d8a_4, local_t2p_l80_57d75c6e32_5, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_cto_545d8c10fa"
    if not _by_value:
        local_t2p_l76_7abea40ec6_1 = local_t2p_l76_7abea40ec6_1._value if not local_t2p_l76_7abea40ec6_1._state else local_t2p_l76_7abea40ec6_1.get()
        local_t2p_l77_93acd82ba8_2 = local_t2p_l77_93acd82ba8_2._value if not local_t2p_l77_93acd82ba8_2._state else local_t2p_l77_93acd82ba8_2.get()
        local_t2p_l78_74f2c69a00_3 = local_t2p_l78_74f2c69a00_3._value if not local_t2p_l78_74f2c69a00_3._state else local_t2p_l78_74f2c69a00_3.get()
        local_t2p_l79_e582939d8a_4 = local_t2p_l79_e582939d8a_4._value if not local_t2p_l79_e582939d8a_4._state else local_t2p_l79_e582939d8a_4.get()
        local_t2p_l80_57d75c6e32_5 = local_t2p_l80_57d75c6e32_5._value if not local_t2p_l80_57d75c6e32_5._state else local_t2p_l80_57d75c6e32_5.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_cto_545d8c10fa, unit_3d0c4d3b503e, unit_978244ecfe9e, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_cto_545d8c10fa:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_cto_545d8c10fa = True
    try:
        value_7 = local_t2p_l77_93acd82ba8_2
        value_8 = local_t2p_l76_7abea40ec6_1
        value_9 = local_t2p_l79_e582939d8a_4
        value_10 = _Cell(value_9)
        value_11 = _Vector([value_10], 1)
        local_t2p_l81_ac80d6242e_11 = _Cell(value_11)
        value_13 = local_t2p_l81_ac80d6242e_11
        value_14 = value_13
        value_15 = local_t2p_l80_57d75c6e32_5
        value_16 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSuperConstructAt_97217__7f39e07d0e(state, value_7, value_8, value_14, value_15, True)
        value_17 = local_t2p_l76_7abea40ec6_1
        value_18 = local_t2p_l78_74f2c69a00_3
        value_19 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSet_44749____416c63e2ff(state, value_17, "specifier", value_18, True)
        value_20 = local_t2p_l76_7abea40ec6_1
        value_21 = "ModuleNotFoundError"
        value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_21,))
        value_23 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsDefineClassField_36923__14090ffac0(state, value_20, "name", value_22, True)
        value_24 = local_t2p_l76_7abea40ec6_1
        value_25 = "ERR_MODULE_NOT_FOUND"
        value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_25,))
        value_27 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsDefineClassField_36923__14090ffac0(state, value_24, "code", value_26, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_met_11ac52bc16 = False
def fn_vendor_loader_src_config_tree_ts_t2p_met_11ac52bc16(state, local_t2p_l91_73f9084c56_0, local_t2p_l92_887e886a3b_1, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_met_11ac52bc16"
    if not _by_value:
        local_t2p_l92_887e886a3b_1 = local_t2p_l92_887e886a3b_1._value if not local_t2p_l92_887e886a3b_1._state else local_t2p_l92_887e886a3b_1.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_met_11ac52bc16, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_met_11ac52bc16:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_met_11ac52bc16 = True
    try:
        value_3 = local_t2p_l92_887e886a3b_1
        value_4 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_3, "ctx", True)
        return value_4
        value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_5
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_gen_22d62ed4da = False
def fn_vendor_loader_src_config_tree_ts_t2p_gen_22d62ed4da(state, local_t2p_l106_ce297db04e_0, local_t2p_l107_4e12ac27c8_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_gen_22d62ed4da"
    if not _by_value:
        local_t2p_l106_ce297db04e_0 = local_t2p_l106_ce297db04e_0._value if not local_t2p_l106_ce297db04e_0._state else local_t2p_l106_ce297db04e_0.get()
        local_t2p_l107_4e12ac27c8_1 = local_t2p_l107_4e12ac27c8_1._value if not local_t2p_l107_4e12ac27c8_1._state else local_t2p_l107_4e12ac27c8_1.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_gen_22d62ed4da, unit_015e0cf98f5c, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_gen_22d62ed4da:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_a as unit_015e0cf98f5c
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_gen_22d62ed4da = True
    try:
        value_3 = local_t2p_l107_4e12ac27c8_1
        value_4 = local_t2p_l106_ce297db04e_0
        value_5 = _Cell(value_4)
        def value_6(capture0):
            def invoke(argument1):
                return unit_015e0cf98f5c.fn_vendor_loader_src_config_tree_ts_t2p_gen_59d36b4888(state, capture0, _Cell(argument1))
            def clone():
                value_7 = capture0._value if not capture0._state else capture0.get()
                value_8 = _Cell(value_7)
                return value_6(value_8)
            return _Function(unit_015e0cf98f5c.fn_vendor_loader_src_config_tree_ts_t2p_gen_59d36b4888, invoke, clone, state._function_code(unit_015e0cf98f5c.fn_vendor_loader_src_config_tree_ts_t2p_gen_59d36b4888), (state, capture0,))
        value_9 = value_6(value_5)
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncLeave_14039____2c311d4235(state, value_3, value_9, 1.0, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_0e21a94c93 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_0e21a94c93(state, local_t2p_l205_1523613f66_0, local_t2p_l206_5d7f623191_1, local_t2p_l207_f203ca8f52_2, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_0e21a94c93"
    if not _by_value:
        local_t2p_l205_1523613f66_0 = local_t2p_l205_1523613f66_0._value if not local_t2p_l205_1523613f66_0._state else local_t2p_l205_1523613f66_0.get()
        local_t2p_l206_5d7f623191_1 = local_t2p_l206_5d7f623191_1._value if not local_t2p_l206_5d7f623191_1._state else local_t2p_l206_5d7f623191_1.get()
        local_t2p_l207_f203ca8f52_2 = local_t2p_l207_f203ca8f52_2._value if not local_t2p_l207_f203ca8f52_2._state else local_t2p_l207_f203ca8f52_2.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_0e21a94c93, unit_a28d0c353178, unit_e7e08a2a10f5
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_0e21a94c93:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_f as unit_e7e08a2a10f5
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_0e21a94c93 = True
    try:
        value_4 = local_t2p_l206_5d7f623191_1
        value_5 = local_t2p_l207_f203ca8f52_2
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCreateCall_4046___db38678a25(state, value_4, value_5, True)
        local_t2p_l208_22c452a454_6 = value_6
        value_8 = None
        try:
            try:
                value_10 = local_t2p_l208_22c452a454_6
                value_11 = local_t2p_l205_1523613f66_0
                value_12 = _Cell(value_11)
                def value_13(capture0):
                    def invoke(argument1):
                        return unit_e7e08a2a10f5.fn_vendor_loader_src_config_tree_ts_t2p_asy_42c28a725c(state, capture0, _Cell(argument1))
                    def clone():
                        value_14 = capture0._value if not capture0._state else capture0.get()
                        value_15 = _Cell(value_14)
                        return value_13(value_15)
                    return _Function(unit_e7e08a2a10f5.fn_vendor_loader_src_config_tree_ts_t2p_asy_42c28a725c, invoke, clone, state._function_code(unit_e7e08a2a10f5.fn_vendor_loader_src_config_tree_ts_t2p_asy_42c28a725c), (state, capture0,))
                value_16 = value_13(value_12)
                value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncStart_22679____71b9adcd91(state, value_10, value_16, True)
                raise _Return(value_17)
            except _Thrown as value_9:
                if value_9.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l209_724b6680cc_17 = _Cell(value_9.value)
                    value_19 = local_t2p_l208_22c452a454_6
                    value_20 = local_t2p_l209_724b6680cc_17._value if not local_t2p_l209_724b6680cc_17._state else local_t2p_l209_724b6680cc_17.get()
                    value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67(state, value_19, value_20, True)
                    value_22 = local_t2p_l208_22c452a454_6
                    value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncResult_8779____c593356314(state, value_22, True)
                    raise _Return(value_23)
                else:
                    raise
        except BaseException as value_9:
            value_8 = value_9
        if not isinstance(value_8, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_8):
                    pass
            except BaseException as value_9:
                value_8 = value_9
        if value_8 is not None:
            raise value_8
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_met_931dc6cdef = False
def fn_vendor_loader_src_config_tree_ts_t2p_met_931dc6cdef(state, local_t2p_l232_30d45adcf1_0, local_t2p_l233_e0ea624ee3_1, local_t2p_l234_99f8724dff_2, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_met_931dc6cdef"
    if not _by_value:
        local_t2p_l232_30d45adcf1_0 = local_t2p_l232_30d45adcf1_0._value if not local_t2p_l232_30d45adcf1_0._state else local_t2p_l232_30d45adcf1_0.get()
        local_t2p_l233_e0ea624ee3_1 = local_t2p_l233_e0ea624ee3_1._value if not local_t2p_l233_e0ea624ee3_1._state else local_t2p_l233_e0ea624ee3_1.get()
        local_t2p_l234_99f8724dff_2 = local_t2p_l234_99f8724dff_2._value if not local_t2p_l234_99f8724dff_2._state else local_t2p_l234_99f8724dff_2.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_met_931dc6cdef, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_met_931dc6cdef:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_met_931dc6cdef = True
    try:
        value_4 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "parts", False, True)
        local_t2p_l235_26c22d455c_4 = value_4
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "tree", True, True)
        local_t2p_l236_fe30b3e5b5_6 = value_6
        value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "final", False, True)
        local_t2p_l237_c486ecb3d7_8 = value_8
        value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "entry", False, True)
        local_t2p_l238_82cc8a8f4f_10 = value_10
        value_12 = local_t2p_l235_26c22d455c_4
        value_13 = local_t2p_l234_99f8724dff_2
        local_t2p_l239_4a1fc9c484_13 = value_13
        value_15 = local_t2p_l239_4a1fc9c484_13
        value_16 = "split"
        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_16,))
        value_18 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_15, value_17, True)
        local_t2p_l240_b2de68daa3_18 = value_18
        value_20 = local_t2p_l239_4a1fc9c484_13
        value_21 = local_t2p_l240_b2de68daa3_18
        value_22 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_20, value_21, True)
        local_t2p_l241_ea025e53d8_22 = value_22
        value_24 = local_t2p_l241_ea025e53d8_22
        value_25 = local_t2p_l239_4a1fc9c484_13
        value_26 = local_t2p_l240_b2de68daa3_18
        value_27 = local_t2p_l232_30d45adcf1_0
        value_28 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_27, "EntryTree", True)
        value_29 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_28, "sep", True)
        value_30 = _Cell(value_29)
        value_31 = _Vector([value_30], 1)
        local_t2p_l242_b6edf2537f_31 = _Cell(value_31)
        value_33 = local_t2p_l242_b6edf2537f_31
        value_34 = value_33
        value_35 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_24, value_25, value_26, value_34, True)
        value_36 = value_35
        value_37 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_12, value_36, True)
        value_38 = local_t2p_l236_fe30b3e5b5_6
        value_39 = local_t2p_l233_e0ea624ee3_1
        value_40 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_38, value_39, True)
        value_41 = local_t2p_l237_c486ecb3d7_8
        value_42 = local_t2p_l235_26c22d455c_4
        value_43 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_42, True)
        local_t2p_l243_ca8ea9adc4_43 = value_43
        value_45 = local_t2p_l243_ca8ea9adc4_43
        value_46 = "pop"
        value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_46,))
        value_48 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_45, value_47, True)
        local_t2p_l244_a1c0e986e2_48 = value_48
        value_50 = local_t2p_l243_ca8ea9adc4_43
        value_51 = local_t2p_l244_a1c0e986e2_48
        value_52 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_50, value_51, True)
        local_t2p_l245_2dbae27358_52 = value_52
        value_54 = local_t2p_l245_2dbae27358_52
        value_55 = local_t2p_l243_ca8ea9adc4_43
        value_56 = local_t2p_l244_a1c0e986e2_48
        value_57 = _Vector([], 0)
        local_t2p_l246_0cb76d6b74_57 = _Cell(value_57)
        value_59 = local_t2p_l246_0cb76d6b74_57
        value_60 = value_59
        value_61 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_54, value_55, value_56, value_60, True)
        value_62 = value_61
        value_63 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_41, value_62, True)
        value_64 = local_t2p_l235_26c22d455c_4
        value_65 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_64, True)
        value_66 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_284206____aeeee07127(state, value_65, True)
        local_t2p_l247_8ba40fafca_66 = value_66
        value_68 = local_t2p_l247_8ba40fafca_66
        value_69 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_68, 0.0, True)
        local_t2p_l248_babe08786a_69 = value_69
        value_71 = None
        try:
            try:
                while True:
                    value_73 = local_t2p_l248_babe08786a_69
                    value_74 = value_73 >= 0.0
                    value_75 = value_74
                    if not value_75:
                        break
                    try:
                        def value_76():
                            nonlocal local_t2p_l232_30d45adcf1_0, local_t2p_l233_e0ea624ee3_1, local_t2p_l234_99f8724dff_2, local_t2p_l248_babe08786a_69
                            value_77 = local_t2p_l247_8ba40fafca_66
                            value_78 = local_t2p_l248_babe08786a_69
                            value_79 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da(state, value_77, value_78, True)
                            value_80 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsToStringChecked_134157__1e1f6b0e9d(state, value_79, True)
                            local_t2p_l249_fdaedc4341_80 = value_80
                            value_82 = local_t2p_l236_fe30b3e5b5_6
                            value_83 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_82, True)
                            value_84 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_83, "store", True)
                            value_85 = local_t2p_l249_fdaedc4341_80
                            value_86 = value_85
                            value_87 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_86,))
                            value_88 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_84, value_87, True)
                            local_t2p_l250_56655f14ae_88 = value_88
                            value_90 = local_t2p_l250_56655f14ae_88
                            value_91 = value_90.tag
                            value_92 = value_91 == 0
                            value_93 = value_92
                            if not value_92:
                                value_94 = local_t2p_l250_56655f14ae_88
                                value_95 = value_94.tag
                                value_96 = value_95 == 1
                                value_93 = value_96
                            if value_93:
                                value_98 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                value_97 = value_98
                            else:
                                value_99 = local_t2p_l250_56655f14ae_88
                                value_100 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_99, "subtree", True)
                                value_97 = value_100
                            value_101 = value_97
                            local_t2p_l251_ee109d0e5e_101 = value_101
                            value_103 = local_t2p_l236_fe30b3e5b5_6
                            value_104 = local_t2p_l251_ee109d0e5e_101
                            value_105 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_103, value_104, True)
                            value_106 = local_t2p_l251_ee109d0e5e_101
                            value_107 = value_106
                            value_108 = value_107
                            value_109 = local_t2p_l236_fe30b3e5b5_6
                            value_110 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_109, True)
                            value_111 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_110, True)
                            value_112 = not (value_111)
                            value_113 = value_112
                            value_114 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_113,))
                            value_115 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_114, True)
                            if value_115:
                                value_116 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Error", True, True)
                                value_117 = "cannot resolve entry "
                                value_118 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_117,))
                                value_119 = local_t2p_l234_99f8724dff_2
                                value_120 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_119, True)
                                value_121 = ""
                                value_122 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_121,))
                                value_123 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_120, value_122, True)
                                value_124 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_118, value_123, True)
                                value_125 = _Cell(value_124)
                                value_126 = _Vector([value_125], 1)
                                local_t2p_l252_8ef0626be3_126 = _Cell(value_126)
                                value_128 = local_t2p_l252_8ef0626be3_126
                                value_129 = value_128
                                value_130 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_116, value_129, True)
                                raise _Thrown("_exception_e18b50ad06c684", value_130, True)
                            else:
                                pass
                        value_76()
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        def value_131():
                            nonlocal local_t2p_l232_30d45adcf1_0, local_t2p_l233_e0ea624ee3_1, local_t2p_l234_99f8724dff_2, local_t2p_l248_babe08786a_69
                            value_132 = local_t2p_l247_8ba40fafca_66
                            value_133 = local_t2p_l248_babe08786a_69
                            value_134 = value_133 + 1.0
                            value_135 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_132, value_134, True)
                            local_t2p_l248_babe08786a_69 = value_135
                        value_131()
                    except _Continue:
                        continue
                    except _Break:
                        break
            except _Thrown as value_72:
                if value_72.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l253_976a7ba71d_135 = _Cell(value_72.value)
                    value_137 = None
                    try:
                        try:
                            def value_139():
                                nonlocal local_t2p_l232_30d45adcf1_0, local_t2p_l233_e0ea624ee3_1, local_t2p_l234_99f8724dff_2, local_t2p_l248_babe08786a_69
                                value_140 = local_t2p_l247_8ba40fafca_66
                                value_141 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_140, True)
                            value_139()
                        except _Thrown as value_138:
                            if value_138.type_key == "_exception_e18b50ad06c684":
                                local_t2p_l254_9eb1c5a67d_141 = _Cell(value_138.value)
                            else:
                                raise
                    except BaseException as value_138:
                        value_137 = value_138
                    if not isinstance(value_137, (_Exit, _Abort)):
                        try:
                            with _Unwinding(state, value_137):
                                pass
                        except BaseException as value_138:
                            value_137 = value_138
                    if value_137 is not None:
                        raise value_137
                    value_143 = local_t2p_l253_976a7ba71d_135._value if not local_t2p_l253_976a7ba71d_135._state else local_t2p_l253_976a7ba71d_135.get()
                    raise _Thrown("_exception_e18b50ad06c684", value_143, True)
                else:
                    raise
        except BaseException as value_72:
            value_71 = value_72
        if not isinstance(value_71, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_71):
                    value_144 = local_t2p_l247_8ba40fafca_66
                    value_145 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_144, True)
            except BaseException as value_72:
                value_71 = value_72
        if value_71 is not None:
            raise value_71
        value_146 = local_t2p_l238_82cc8a8f4f_10
        value_147 = local_t2p_l236_fe30b3e5b5_6
        value_148 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_147, True)
        value_149 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_148, "store", True)
        value_150 = local_t2p_l237_c486ecb3d7_8
        value_151 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_150, True)
        value_152 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_149, value_151, True)
        value_153 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_146, value_152, True)
        value_154 = local_t2p_l238_82cc8a8f4f_10
        value_155 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_154, True)
        value_156 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_155, True)
        value_157 = not (value_156)
        value_158 = value_157
        value_159 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_158,))
        value_160 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_159, True)
        if value_160:
            value_161 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Error", True, True)
            value_162 = "cannot resolve entry "
            value_163 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_162,))
            value_164 = local_t2p_l234_99f8724dff_2
            value_165 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_164, True)
            value_166 = ""
            value_167 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_166,))
            value_168 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_165, value_167, True)
            value_169 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_163, value_168, True)
            value_170 = _Cell(value_169)
            value_171 = _Vector([value_170], 1)
            local_t2p_l255_f3b5395029_171 = _Cell(value_171)
            value_173 = local_t2p_l255_f3b5395029_171
            value_174 = value_173
            value_175 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_161, value_174, True)
            raise _Thrown("_exception_e18b50ad06c684", value_175, True)
        else:
            pass
        value_176 = local_t2p_l238_82cc8a8f4f_10
        value_177 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_176, True)
        raise _Return(value_177)
        value_178 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_178)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_738e5470c2 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_738e5470c2(state, local_t2p_l474_1c07885d0b_0, local_t2p_l475_7e914a0058_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_738e5470c2"
    if not _by_value:
        local_t2p_l474_1c07885d0b_0 = local_t2p_l474_1c07885d0b_0._value if not local_t2p_l474_1c07885d0b_0._state else local_t2p_l474_1c07885d0b_0.get()
        local_t2p_l475_7e914a0058_1 = local_t2p_l475_7e914a0058_1._value if not local_t2p_l475_7e914a0058_1._state else local_t2p_l475_7e914a0058_1.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_738e5470c2, unit_11f35dc89608, unit_76d469c7caf5, unit_a28d0c353178, unit_a3f5c78ce292
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_738e5470c2:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_3 as unit_11f35dc89608
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_2 as unit_76d469c7caf5
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_738e5470c2 = True
    try:
        value_3 = local_t2p_l475_7e914a0058_1
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_3, True)
        value_5 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_4, True)
        if value_5:
            value_6 = local_t2p_l475_7e914a0058_1
            value_7 = local_t2p_l474_1c07885d0b_0
            value_8 = _Cell(value_7)
            def value_9(capture0):
                def invoke(argument1):
                    return unit_11f35dc89608.fn_vendor_loader_src_config_tree_ts_t2p_asy_35224948ba(state, capture0, _Cell(argument1))
                def clone():
                    value_10 = capture0._value if not capture0._state else capture0.get()
                    value_11 = _Cell(value_10)
                    return value_9(value_11)
                return _Function(unit_11f35dc89608.fn_vendor_loader_src_config_tree_ts_t2p_asy_35224948ba, invoke, clone, state._function_code(unit_11f35dc89608.fn_vendor_loader_src_config_tree_ts_t2p_asy_35224948ba), (state, capture0,))
            value_12 = value_9(value_8)
            value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_12, True)
        else:
            value_14 = local_t2p_l475_7e914a0058_1
            value_15 = local_t2p_l474_1c07885d0b_0
            value_16 = _Cell(value_15)
            def value_17(capture0):
                def invoke(argument1):
                    return unit_76d469c7caf5.fn_vendor_loader_src_config_tree_ts_t2p_asy_abea4ed5fc(state, capture0, _Cell(argument1))
                def clone():
                    value_18 = capture0._value if not capture0._state else capture0.get()
                    value_19 = _Cell(value_18)
                    return value_17(value_19)
                return _Function(unit_76d469c7caf5.fn_vendor_loader_src_config_tree_ts_t2p_asy_abea4ed5fc, invoke, clone, state._function_code(unit_76d469c7caf5.fn_vendor_loader_src_config_tree_ts_t2p_asy_abea4ed5fc), (state, capture0,))
            value_20 = value_17(value_16)
            value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_14, value_20, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_f2d47349cf = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_f2d47349cf(state, local_t2p_l519_8cffd8b1b1_0, local_t2p_l520_24a0ed1c81_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_f2d47349cf"
    if not _by_value:
        local_t2p_l519_8cffd8b1b1_0 = local_t2p_l519_8cffd8b1b1_0._value if not local_t2p_l519_8cffd8b1b1_0._state else local_t2p_l519_8cffd8b1b1_0.get()
        local_t2p_l520_24a0ed1c81_1 = local_t2p_l520_24a0ed1c81_1._value if not local_t2p_l520_24a0ed1c81_1._state else local_t2p_l520_24a0ed1c81_1.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_f2d47349cf, unit_285ef597c7ac, unit_940be905919c, unit_a28d0c353178, unit_a3f5c78ce292
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_f2d47349cf:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_8 as unit_285ef597c7ac
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_6 as unit_940be905919c
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_f2d47349cf = True
    try:
        value_3 = local_t2p_l520_24a0ed1c81_1
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_3, True)
        value_5 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_4, True)
        if value_5:
            value_6 = local_t2p_l520_24a0ed1c81_1
            value_7 = local_t2p_l519_8cffd8b1b1_0
            value_8 = _Cell(value_7)
            def value_9(capture0):
                def invoke(argument1):
                    return unit_940be905919c.fn_vendor_loader_src_config_tree_ts_t2p_asy_5816169728(state, capture0, _Cell(argument1))
                def clone():
                    value_10 = capture0._value if not capture0._state else capture0.get()
                    value_11 = _Cell(value_10)
                    return value_9(value_11)
                return _Function(unit_940be905919c.fn_vendor_loader_src_config_tree_ts_t2p_asy_5816169728, invoke, clone, state._function_code(unit_940be905919c.fn_vendor_loader_src_config_tree_ts_t2p_asy_5816169728), (state, capture0,))
            value_12 = value_9(value_8)
            value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_12, True)
        else:
            value_14 = local_t2p_l520_24a0ed1c81_1
            value_15 = local_t2p_l519_8cffd8b1b1_0
            value_16 = _Cell(value_15)
            def value_17(capture0):
                def invoke(argument1):
                    return unit_285ef597c7ac.fn_vendor_loader_src_config_tree_ts_t2p_asy_33f097d57c(state, capture0, _Cell(argument1))
                def clone():
                    value_18 = capture0._value if not capture0._state else capture0.get()
                    value_19 = _Cell(value_18)
                    return value_17(value_19)
                return _Function(unit_285ef597c7ac.fn_vendor_loader_src_config_tree_ts_t2p_asy_33f097d57c, invoke, clone, state._function_code(unit_285ef597c7ac.fn_vendor_loader_src_config_tree_ts_t2p_asy_33f097d57c), (state, capture0,))
            value_20 = value_17(value_16)
            value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_14, value_20, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_b0f0d1891e = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_b0f0d1891e(state, local_t2p_l521_fb7dbd9e24_0, local_t2p_l522_60f1e343f3_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_b0f0d1891e"
    if not _by_value:
        local_t2p_l521_fb7dbd9e24_0 = local_t2p_l521_fb7dbd9e24_0._value if not local_t2p_l521_fb7dbd9e24_0._state else local_t2p_l521_fb7dbd9e24_0.get()
        local_t2p_l522_60f1e343f3_1 = local_t2p_l522_60f1e343f3_1._value if not local_t2p_l522_60f1e343f3_1._state else local_t2p_l522_60f1e343f3_1.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_b0f0d1891e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_b0f0d1891e:
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_b0f0d1891e = True
    try:
        value_3 = local_t2p_l522_60f1e343f3_1
        value_4 = local_t2p_l522_60f1e343f3_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_4, "parent_6342", True)
        value_6 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "undefined", True, True)
        value_7 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_5, value_6, True)
        value_8 = not (value_7)
        value_9 = value_8
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_9,))
        value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_10, True)
        value_12 = local_t2p_l522_60f1e343f3_1
        value_13 = local_t2p_l521_fb7dbd9e24_0
        value_14 = _Cell(value_13)
        def value_15(capture0):
            def invoke(argument1):
                return fn_vendor_loader_src_config_tree_ts_t2p_asy_f2d47349cf(state, capture0, _Cell(argument1))
            def clone():
                value_16 = capture0._value if not capture0._state else capture0.get()
                value_17 = _Cell(value_16)
                return value_15(value_17)
            return _Function(fn_vendor_loader_src_config_tree_ts_t2p_asy_f2d47349cf, invoke, clone, state._function_code(fn_vendor_loader_src_config_tree_ts_t2p_asy_f2d47349cf), (state, capture0,))
        value_18 = value_15(value_14)
        value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_12, value_18, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_0ace2cd396 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_0ace2cd396(state, local_t2p_l547_9596fa1b52_0, local_t2p_l548_ea772ff224_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_0ace2cd396"
    if not _by_value:
        local_t2p_l547_9596fa1b52_0 = local_t2p_l547_9596fa1b52_0._value if not local_t2p_l547_9596fa1b52_0._state else local_t2p_l547_9596fa1b52_0.get()
        local_t2p_l548_ea772ff224_1 = local_t2p_l548_ea772ff224_1._value if not local_t2p_l548_ea772ff224_1._state else local_t2p_l548_ea772ff224_1.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_0ace2cd396, unit_3e7029cebb62, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_0ace2cd396:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_0 as unit_3e7029cebb62
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_0ace2cd396 = True
    try:
        value_3 = local_t2p_l548_ea772ff224_1
        value_4 = local_t2p_l548_ea772ff224_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_3, "source_6432", value_5, True)
        value_7 = local_t2p_l548_ea772ff224_1
        value_8 = local_t2p_l547_9596fa1b52_0
        value_9 = _Cell(value_8)
        def value_10(capture0):
            def invoke(argument1):
                return unit_3e7029cebb62.fn_vendor_loader_src_config_tree_ts_t2p_asy_5165b64000(state, capture0, _Cell(argument1))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _Cell(value_11)
                return value_10(value_12)
            return _Function(unit_3e7029cebb62.fn_vendor_loader_src_config_tree_ts_t2p_asy_5165b64000, invoke, clone, state._function_code(unit_3e7029cebb62.fn_vendor_loader_src_config_tree_ts_t2p_asy_5165b64000), (state, capture0,))
        value_13 = value_10(value_9)
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_13, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_ef4b6a92b1 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_ef4b6a92b1(state, local_t2p_l553_2a47907632_0, local_t2p_l554_0f472eb6b2_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_ef4b6a92b1"
    if not _by_value:
        local_t2p_l553_2a47907632_0 = local_t2p_l553_2a47907632_0._value if not local_t2p_l553_2a47907632_0._state else local_t2p_l553_2a47907632_0.get()
        local_t2p_l554_0f472eb6b2_1 = local_t2p_l554_0f472eb6b2_1._value if not local_t2p_l554_0f472eb6b2_1._state else local_t2p_l554_0f472eb6b2_1.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_ef4b6a92b1, unit_1aaeea0ca1e1, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_ef4b6a92b1:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_e as unit_1aaeea0ca1e1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_ef4b6a92b1 = True
    try:
        value_3 = local_t2p_l554_0f472eb6b2_1
        value_4 = local_t2p_l554_0f472eb6b2_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_4, True)
        local_t2p_l555_dfdcbc3755_5 = value_5
        value_7 = local_t2p_l555_dfdcbc3755_5
        value_8 = "resolve"
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_8,))
        value_10 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_7, value_9, True)
        local_t2p_l556_15b400df29_10 = value_10
        value_12 = local_t2p_l555_dfdcbc3755_5
        value_13 = local_t2p_l556_15b400df29_10
        value_14 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_12, value_13, True)
        local_t2p_l557_e2803761bd_14 = value_14
        value_16 = local_t2p_l557_e2803761bd_14
        value_17 = local_t2p_l555_dfdcbc3755_5
        value_18 = local_t2p_l556_15b400df29_10
        value_19 = local_t2p_l554_0f472eb6b2_1
        value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_19, "id_6286", True)
        value_21 = _Cell(value_20)
        value_22 = _Vector([value_21], 1)
        local_t2p_l558_a50ee4c0e6_22 = _Cell(value_22)
        value_24 = local_t2p_l558_a50ee4c0e6_22
        value_25 = value_24
        value_26 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_16, value_17, value_18, value_25, True)
        value_27 = value_26
        value_28 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_27, True)
        value_29 = local_t2p_l554_0f472eb6b2_1
        value_30 = local_t2p_l553_2a47907632_0
        value_31 = _Cell(value_30)
        def value_32(capture0):
            def invoke(argument1):
                return unit_1aaeea0ca1e1.fn_vendor_loader_src_config_tree_ts_t2p_asy_3631211a6c(state, capture0, _Cell(argument1))
            def clone():
                value_33 = capture0._value if not capture0._state else capture0.get()
                value_34 = _Cell(value_33)
                return value_32(value_34)
            return _Function(unit_1aaeea0ca1e1.fn_vendor_loader_src_config_tree_ts_t2p_asy_3631211a6c, invoke, clone, state._function_code(unit_1aaeea0ca1e1.fn_vendor_loader_src_config_tree_ts_t2p_asy_3631211a6c), (state, capture0,))
        value_35 = value_32(value_31)
        value_36 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_29, value_35, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_b871d4fecb = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_b871d4fecb(state, local_t2p_l565_579a05e406_0, local_t2p_l566_9f1d9cc683_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_b871d4fecb"
    if not _by_value:
        local_t2p_l565_579a05e406_0 = local_t2p_l565_579a05e406_0._value if not local_t2p_l565_579a05e406_0._state else local_t2p_l565_579a05e406_0.get()
        local_t2p_l566_9f1d9cc683_1 = local_t2p_l566_9f1d9cc683_1._value if not local_t2p_l566_9f1d9cc683_1._state else local_t2p_l566_9f1d9cc683_1.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_b871d4fecb, unit_3839177a7474, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_b871d4fecb:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_b as unit_3839177a7474
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_b871d4fecb = True
    try:
        value_3 = local_t2p_l566_9f1d9cc683_1
        value_4 = local_t2p_l566_9f1d9cc683_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_3, "parent_6342", value_5, True)
        value_7 = local_t2p_l566_9f1d9cc683_1
        value_8 = local_t2p_l565_579a05e406_0
        value_9 = _Cell(value_8)
        def value_10(capture0):
            def invoke(argument1):
                return unit_3839177a7474.fn_vendor_loader_src_config_tree_ts_t2p_asy_7709d420e3(state, capture0, _Cell(argument1))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _Cell(value_11)
                return value_10(value_12)
            return _Function(unit_3839177a7474.fn_vendor_loader_src_config_tree_ts_t2p_asy_7709d420e3, invoke, clone, state._function_code(unit_3839177a7474.fn_vendor_loader_src_config_tree_ts_t2p_asy_7709d420e3), (state, capture0,))
        value_13 = value_10(value_9)
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_13, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_4921248531 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_4921248531(state, local_t2p_l624_a8286437f2_0, local_t2p_l625_0c37b66775_1, local_t2p_l626_61cc1c48af_2, local_t2p_l627_ec02110cf1_3, local_t2p_l628_7e537a3793_4, local_t2p_l629_84820646ce_5, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_4921248531"
    if not _by_value:
        local_t2p_l629_84820646ce_5 = local_t2p_l629_84820646ce_5._value if not local_t2p_l629_84820646ce_5._state else local_t2p_l629_84820646ce_5.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_4921248531, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_4921248531:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_4921248531 = True
    try:
        value_7 = local_t2p_l629_84820646ce_5
        value_8 = local_t2p_l629_84820646ce_5
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_8, True)
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_7, value_9, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_abd387b793 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_abd387b793(state, local_t2p_l685_bed57af6b0_0, local_t2p_l686_92366ffb5a_1, local_t2p_l687_bc56bf406b_2, local_t2p_l688_493fa9e565_3, local_t2p_l689_b1b645e8d3_4, local_t2p_l690_e5fb00f723_5, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_abd387b793"
    if not _by_value:
        local_t2p_l685_bed57af6b0_0 = local_t2p_l685_bed57af6b0_0._value if not local_t2p_l685_bed57af6b0_0._state else local_t2p_l685_bed57af6b0_0.get()
        local_t2p_l686_92366ffb5a_1 = local_t2p_l686_92366ffb5a_1._value if not local_t2p_l686_92366ffb5a_1._state else local_t2p_l686_92366ffb5a_1.get()
        local_t2p_l687_bc56bf406b_2 = local_t2p_l687_bc56bf406b_2._value if not local_t2p_l687_bc56bf406b_2._state else local_t2p_l687_bc56bf406b_2.get()
        local_t2p_l688_493fa9e565_3 = local_t2p_l688_493fa9e565_3._value if not local_t2p_l688_493fa9e565_3._state else local_t2p_l688_493fa9e565_3.get()
        local_t2p_l689_b1b645e8d3_4 = local_t2p_l689_b1b645e8d3_4._value if not local_t2p_l689_b1b645e8d3_4._state else local_t2p_l689_b1b645e8d3_4.get()
        local_t2p_l690_e5fb00f723_5 = local_t2p_l690_e5fb00f723_5._value if not local_t2p_l690_e5fb00f723_5._state else local_t2p_l690_e5fb00f723_5.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_abd387b793, unit_940be905919c, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_abd387b793:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_6 as unit_940be905919c
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_abd387b793 = True
    try:
        value_7 = local_t2p_l690_e5fb00f723_5
        value_8 = local_t2p_l685_bed57af6b0_0
        value_9 = _Cell(value_8)
        value_10 = local_t2p_l686_92366ffb5a_1
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l687_bc56bf406b_2
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l688_493fa9e565_3
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l689_b1b645e8d3_4
        value_17 = _Cell(value_16)
        def value_18(capture0, capture1, capture2, capture3, capture4):
            def invoke(argument5):
                return unit_940be905919c.fn_vendor_loader_src_config_tree_ts_t2p_asy_36b102864d(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5))
            def clone():
                value_19 = capture0._value if not capture0._state else capture0.get()
                value_20 = _storage._copy_e18b50ad06c684(value_19, True)
                value_21 = _Cell(value_20)
                value_22 = capture1._value if not capture1._state else capture1.get()
                value_23 = _Cell(value_22)
                value_24 = capture2._value if not capture2._state else capture2.get()
                value_25 = _Cell(value_24)
                value_26 = capture3._value if not capture3._state else capture3.get()
                value_27 = _Cell(value_26)
                value_28 = capture4._value if not capture4._state else capture4.get()
                value_29 = _Cell(value_28)
                return value_18(value_21, value_23, value_25, value_27, value_29)
            return _Function(unit_940be905919c.fn_vendor_loader_src_config_tree_ts_t2p_asy_36b102864d, invoke, clone, state._function_code(unit_940be905919c.fn_vendor_loader_src_config_tree_ts_t2p_asy_36b102864d), (state, capture0, capture1, capture2, capture3, capture4,))
        value_30 = value_18(value_9, value_11, value_13, value_15, value_17)
        value_31 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncLeave_14039____2c311d4235(state, value_7, value_30, 0.0, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_11ed065d1c = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_11ed065d1c(state, local_t2p_l716_627dc18c6e_0, local_t2p_l717_52e2ccf3b4_1, local_t2p_l718_7619bdef54_2, local_t2p_l719_923b901014_3, local_t2p_l720_5eb1284116_4, local_t2p_l721_7cc20d5e03_5, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_11ed065d1c"
    if not _by_value:
        local_t2p_l716_627dc18c6e_0 = local_t2p_l716_627dc18c6e_0._value if not local_t2p_l716_627dc18c6e_0._state else local_t2p_l716_627dc18c6e_0.get()
        local_t2p_l717_52e2ccf3b4_1 = local_t2p_l717_52e2ccf3b4_1._value if not local_t2p_l717_52e2ccf3b4_1._state else local_t2p_l717_52e2ccf3b4_1.get()
        local_t2p_l718_7619bdef54_2 = local_t2p_l718_7619bdef54_2._value if not local_t2p_l718_7619bdef54_2._state else local_t2p_l718_7619bdef54_2.get()
        local_t2p_l719_923b901014_3 = local_t2p_l719_923b901014_3._value if not local_t2p_l719_923b901014_3._state else local_t2p_l719_923b901014_3.get()
        local_t2p_l720_5eb1284116_4 = local_t2p_l720_5eb1284116_4._value if not local_t2p_l720_5eb1284116_4._state else local_t2p_l720_5eb1284116_4.get()
        local_t2p_l721_7cc20d5e03_5 = local_t2p_l721_7cc20d5e03_5._value if not local_t2p_l721_7cc20d5e03_5._state else local_t2p_l721_7cc20d5e03_5.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_11ed065d1c, unit_3839177a7474, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_11ed065d1c:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_b as unit_3839177a7474
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_11ed065d1c = True
    try:
        value_7 = local_t2p_l721_7cc20d5e03_5
        value_8 = local_t2p_l721_7cc20d5e03_5
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_8, True)
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_7, "error_9637", value_9, True)
        value_11 = local_t2p_l721_7cc20d5e03_5
        value_12 = local_t2p_l716_627dc18c6e_0
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l717_52e2ccf3b4_1
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l718_7619bdef54_2
        value_17 = _Cell(value_16)
        value_18 = local_t2p_l719_923b901014_3
        value_19 = _Cell(value_18)
        value_20 = local_t2p_l720_5eb1284116_4
        value_21 = _Cell(value_20)
        def value_22(capture0, capture1, capture2, capture3, capture4):
            def invoke(argument5):
                return unit_3839177a7474.fn_vendor_loader_src_config_tree_ts_t2p_asy_27a9638ffe(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5))
            def clone():
                value_23 = capture0._value if not capture0._state else capture0.get()
                value_24 = _storage._copy_e18b50ad06c684(value_23, True)
                value_25 = _Cell(value_24)
                value_26 = capture1._value if not capture1._state else capture1.get()
                value_27 = _Cell(value_26)
                value_28 = capture2._value if not capture2._state else capture2.get()
                value_29 = _Cell(value_28)
                value_30 = capture3._value if not capture3._state else capture3.get()
                value_31 = _Cell(value_30)
                value_32 = capture4._value if not capture4._state else capture4.get()
                value_33 = _Cell(value_32)
                return value_22(value_25, value_27, value_29, value_31, value_33)
            return _Function(unit_3839177a7474.fn_vendor_loader_src_config_tree_ts_t2p_asy_27a9638ffe, invoke, clone, state._function_code(unit_3839177a7474.fn_vendor_loader_src_config_tree_ts_t2p_asy_27a9638ffe), (state, capture0, capture1, capture2, capture3, capture4,))
        value_34 = value_22(value_13, value_15, value_17, value_19, value_21)
        value_35 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_11, value_34, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_fn__a0fbe23494 = False
def fn_vendor_loader_src_config_tree_ts_t2p_fn__a0fbe23494(state, local_t2p_l876_47a0f54ff9_0, local_t2p_l877_419d30831f_1, local_t2p_l878_8a378dbd45_2, local_t2p_l879_00509f165a_3, local_t2p_l880_52670afae0_4, local_t2p_l881_b4a7eb71be_5, local_t2p_l882_9d551eadc5_6, local_t2p_l883_04753322ef_7, local_t2p_l884_c044311f5f_8, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_fn__a0fbe23494"
    if not _by_value:
        local_t2p_l877_419d30831f_1 = local_t2p_l877_419d30831f_1._value if not local_t2p_l877_419d30831f_1._state else local_t2p_l877_419d30831f_1.get()
        local_t2p_l878_8a378dbd45_2 = local_t2p_l878_8a378dbd45_2._value if not local_t2p_l878_8a378dbd45_2._state else local_t2p_l878_8a378dbd45_2.get()
        local_t2p_l879_00509f165a_3 = local_t2p_l879_00509f165a_3._value if not local_t2p_l879_00509f165a_3._state else local_t2p_l879_00509f165a_3.get()
        local_t2p_l880_52670afae0_4 = local_t2p_l880_52670afae0_4._value if not local_t2p_l880_52670afae0_4._state else local_t2p_l880_52670afae0_4.get()
        local_t2p_l884_c044311f5f_8 = local_t2p_l884_c044311f5f_8._value if not local_t2p_l884_c044311f5f_8._state else local_t2p_l884_c044311f5f_8.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_fn__a0fbe23494, unit_015e0cf98f5c, unit_02e8c38ac988, unit_4389df72674e, unit_4d89f1d7a209, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_fn__a0fbe23494:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_a as unit_015e0cf98f5c
        from harness._translated.units.vendor.loader.src.config import tree_3c01bcbe09 as unit_02e8c38ac988
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_c as unit_4389df72674e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_fn__a0fbe23494 = True
    try:
        value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "notFound", False, True)
        local_t2p_l885_4a798794b6_10 = value_10
        value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "result", False, True)
        local_t2p_l886_1e2d09f06c_12 = value_12
        value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "frames", False, True)
        local_t2p_l887_cde8f3ad78_14 = value_14
        value_16 = local_t2p_l885_4a798794b6_10
        def value_17():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_4389df72674e.fn_vendor_loader_src_config_tree_ts_t2p_cal_d6fd03fdda(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_17()
            return _Function(unit_4389df72674e.fn_vendor_loader_src_config_tree_ts_t2p_cal_d6fd03fdda, invoke, clone, state._function_code(unit_4389df72674e.fn_vendor_loader_src_config_tree_ts_t2p_cal_d6fd03fdda), (state, ))
        value_18 = value_17()
        value_19 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "vendor_loader_src_config_tree_ts:623", "parseNotFound", 1.0, "", True, True, value_18, True)
        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_21 = local_t2p_l884_c044311f5f_8
        value_22 = _Cell(value_21)
        value_23 = _Vector([value_22], 1)
        local_t2p_l888_2e85d73c00_23 = _Cell(value_23)
        value_25 = local_t2p_l888_2e85d73c00_23
        value_26 = value_25
        value_27 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_19, value_20, value_26, "parseNotFound", True, True)
        value_28 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_16, value_27, True)
        value_29 = local_t2p_l885_4a798794b6_10
        value_30 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_29, True)
        value_31 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_30, True)
        value_32 = not (value_31)
        value_33 = value_32
        value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_33,))
        value_35 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_34, True)
        if value_35:
            value_36 = local_t2p_l884_c044311f5f_8
            raise _Thrown("_exception_e18b50ad06c684", value_36, True)
        else:
            pass
        value_37 = local_t2p_l884_c044311f5f_8
        value_38 = local_t2p_l880_52670afae0_4
        value_39 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_38, True)
        value_40 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_37, value_39, True)
        value_41 = not (value_40)
        value_42 = value_41
        value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_42,))
        local_t2p_l889_49782b2e23_43 = value_43
        value_45 = local_t2p_l889_49782b2e23_43
        value_46 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_45, True)
        if value_46:
            value_48 = local_t2p_l879_00509f165a_3
            value_49 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_48, True)
            value_50 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_49, True)
            value_51 = not (value_50)
            value_52 = value_51
            value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_52,))
            local_t2p_l890_81eec5714b_53 = value_53
            value_55 = local_t2p_l890_81eec5714b_53
            value_56 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_55, True)
            if value_56:
                value_58 = local_t2p_l890_81eec5714b_53
                value_57 = value_58
            else:
                value_59 = local_t2p_l885_4a798794b6_10
                value_60 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_59, True)
                value_61 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_60, "parent", True)
                def value_62():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_015e0cf98f5c.fn_vendor_loader_src_config_tree_ts_t2p_cal_b76d053c33(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_62()
                    return _Function(unit_015e0cf98f5c.fn_vendor_loader_src_config_tree_ts_t2p_cal_b76d053c33, invoke, clone, state._function_code(unit_015e0cf98f5c.fn_vendor_loader_src_config_tree_ts_t2p_cal_b76d053c33), (state, ))
                value_63 = value_62()
                value_64 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "vendor_loader_src_config_tree_ts:1043", "toPath", 1.0, "", True, True, value_63, True)
                value_65 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                value_66 = local_t2p_l879_00509f165a_3
                value_67 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_66, True)
                value_68 = _Cell(value_67)
                value_69 = _Vector([value_68], 1)
                local_t2p_l891_d1382abcb2_69 = _Cell(value_69)
                value_71 = local_t2p_l891_d1382abcb2_69
                value_72 = value_71
                value_73 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_64, value_65, value_72, "toPath", True, True)
                value_74 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_61, value_73, True)
                value_75 = not (value_74)
                value_76 = value_75
                value_77 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_76,))
                value_57 = value_77
            value_78 = value_57
            value_47 = value_78
        else:
            value_79 = local_t2p_l889_49782b2e23_43
            value_47 = value_79
        value_80 = value_47
        value_81 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_80, True)
        if value_81:
            value_82 = local_t2p_l884_c044311f5f_8
            raise _Thrown("_exception_e18b50ad06c684", value_82, True)
        else:
            pass
        value_83 = local_t2p_l886_1e2d09f06c_12
        value_84 = state.global_vendor_loader_src_config_tree_ts_ModuleN_e331663224
        value_84 = value_84._value if not value_84._state else value_84.get()
        value_85 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_84, "ModuleNotFoundError", True)
        value_86 = local_t2p_l877_419d30831f_1
        if value_86 is None:
            raise PortableFault(1, None)
        value_87 = value_86._value if not value_86._state else value_86.get()
        value_88 = _Cell(value_87)
        value_89 = _Vector([], 0)
        local_t2p_l892_9fa616feda_89 = _Cell(value_89)
        value_91 = local_t2p_l892_9fa616feda_89._value if not local_t2p_l892_9fa616feda_89._state else local_t2p_l892_9fa616feda_89.get()
        value_92 = local_t2p_l885_4a798794b6_10
        value_93 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_92, True)
        value_94 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_93, "description", True)
        value_95 = value_91.capacity
        try:
            value_91.cells.append(_Cell(value_94))
            value_96 = len(value_91.cells)
            value_91.capacity = value_95 if value_96 <= value_95 else max(value_96, max(1, value_95 * 2))
            if value_91.capacity != value_95:
                value_91.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        value_97 = local_t2p_l892_9fa616feda_89
        value_98 = local_t2p_l885_4a798794b6_10
        value_99 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_98, True)
        value_100 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_99, "hints", True)
        value_101 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsSpreadInto_290131____204991c9a2(state, value_97, value_100, True)
        value_102 = local_t2p_l892_9fa616feda_89
        value_103 = value_102
        value_104 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_103, True)
        local_t2p_l893_e4f1de5e53_104 = value_104
        value_106 = local_t2p_l893_e4f1de5e53_104
        value_107 = "join"
        value_108 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_107,))
        value_109 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_106, value_108, True)
        local_t2p_l894_2801a66eb1_109 = value_109
        value_111 = local_t2p_l893_e4f1de5e53_104
        value_112 = local_t2p_l894_2801a66eb1_109
        value_113 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_111, value_112, True)
        local_t2p_l895_a5e669fba9_113 = value_113
        value_115 = local_t2p_l895_a5e669fba9_113
        value_116 = local_t2p_l893_e4f1de5e53_104
        value_117 = local_t2p_l894_2801a66eb1_109
        value_118 = "\n"
        value_119 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_118,))
        value_120 = _Cell(value_119)
        value_121 = _Vector([value_120], 1)
        local_t2p_l896_cb333022e9_121 = _Cell(value_121)
        value_123 = local_t2p_l896_cb333022e9_121
        value_124 = value_123
        value_125 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_115, value_116, value_117, value_124, True)
        value_126 = value_125
        value_127 = _Cell(value_126)
        value_128 = _Vector([value_88, value_127], 2)
        local_t2p_l897_3dd52b6d85_128 = _Cell(value_128)
        value_130 = local_t2p_l897_3dd52b6d85_128
        value_131 = value_130
        value_132 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_85, value_131, True)
        value_133 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_83, value_132, True)
        value_134 = local_t2p_l887_cde8f3ad78_14
        value_135 = local_t2p_l878_8a378dbd45_2
        local_t2p_l898_3a443874b5_135 = value_135
        value_137 = local_t2p_l898_3a443874b5_135
        value_138 = value_137.tag
        value_139 = value_138 == 0
        value_140 = value_139
        if not value_139:
            value_141 = local_t2p_l898_3a443874b5_135
            value_142 = value_141.tag
            value_143 = value_142 == 1
            value_140 = value_143
        if value_140:
            value_145 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_144 = value_145
        else:
            value_146 = local_t2p_l898_3a443874b5_135
            value_147 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_148 = _Vector([], 0)
            local_t2p_l899_4fde799f57_148 = _Cell(value_148)
            value_150 = local_t2p_l899_4fde799f57_148
            value_151 = value_150
            value_152 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_146, value_147, value_151, "getOuterStack", True, True)
            value_144 = value_152
        value_153 = value_144
        local_t2p_l900_89fe1ccc52_153 = value_153
        value_155 = local_t2p_l900_89fe1ccc52_153
        value_156 = value_155.tag
        value_157 = value_156 == 0
        value_158 = value_157
        if not value_157:
            value_159 = local_t2p_l900_89fe1ccc52_153
            value_160 = value_159.tag
            value_161 = value_160 == 1
            value_158 = value_161
        if value_158:
            value_163 = _Vector([], 0)
            local_t2p_l901_5009d65922_163 = _Cell(value_163)
            value_165 = local_t2p_l901_5009d65922_163
            value_166 = value_165
            value_167 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_166, True)
            value_162 = value_167
        else:
            value_168 = local_t2p_l900_89fe1ccc52_153
            value_162 = value_168
        value_169 = value_162
        value_170 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_134, value_169, True)
        value_171 = local_t2p_l887_cde8f3ad78_14
        value_172 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_171, True)
        value_173 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_172, "length", True)
        value_174 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_173, True)
        if value_174:
            value_175 = local_t2p_l886_1e2d09f06c_12
            value_176 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_175, True)
            local_t2p_l902_a41dcfb6d4_176 = value_176
            value_178 = "stack"
            value_179 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_178,))
            local_t2p_l903_d57d2019b6_179 = value_179
            def value_181():
                nonlocal local_t2p_l877_419d30831f_1, local_t2p_l878_8a378dbd45_2, local_t2p_l879_00509f165a_3, local_t2p_l880_52670afae0_4, local_t2p_l884_c044311f5f_8
                value_182 = _Vector([], 0)
                local_t2p_l904_e7b9d7ae21_182 = _Cell(value_182)
                value_184 = local_t2p_l904_e7b9d7ae21_182._value if not local_t2p_l904_e7b9d7ae21_182._state else local_t2p_l904_e7b9d7ae21_182.get()
                value_185 = ""
                value_186 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_185,))
                value_187 = local_t2p_l886_1e2d09f06c_12
                value_188 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_187, True)
                value_189 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_188, "name", True)
                value_190 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_189, True)
                value_191 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_186, value_190, True)
                value_192 = ": "
                value_193 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_192,))
                value_194 = local_t2p_l886_1e2d09f06c_12
                value_195 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_194, True)
                value_196 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_195, "message", True)
                value_197 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_196, True)
                value_198 = ""
                value_199 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_198,))
                value_200 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_197, value_199, True)
                value_201 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_193, value_200, True)
                value_202 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_191, value_201, True)
                value_203 = value_184.capacity
                try:
                    value_184.cells.append(_Cell(value_202))
                    value_204 = len(value_184.cells)
                    value_184.capacity = value_203 if value_204 <= value_203 else max(value_204, max(1, value_203 * 2))
                    if value_184.capacity != value_203:
                        value_184.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
                value_205 = local_t2p_l904_e7b9d7ae21_182
                value_206 = local_t2p_l887_cde8f3ad78_14
                value_207 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_206, True)
                value_208 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsSpreadInto_290131____204991c9a2(state, value_205, value_207, True)
                value_209 = local_t2p_l904_e7b9d7ae21_182
                value_210 = value_209
                return value_210
            value_211 = value_181()
            value_212 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_211, True)
            local_t2p_l905_9650a0a178_212 = value_212
            value_214 = local_t2p_l905_9650a0a178_212
            value_215 = "join"
            value_216 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_215,))
            value_217 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_214, value_216, True)
            local_t2p_l906_90092b2cc7_217 = value_217
            value_219 = local_t2p_l905_9650a0a178_212
            value_220 = local_t2p_l906_90092b2cc7_217
            value_221 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_219, value_220, True)
            local_t2p_l907_a3437a993c_221 = value_221
            value_223 = local_t2p_l907_a3437a993c_221
            value_224 = local_t2p_l905_9650a0a178_212
            value_225 = local_t2p_l906_90092b2cc7_217
            def value_226():
                nonlocal local_t2p_l877_419d30831f_1, local_t2p_l878_8a378dbd45_2, local_t2p_l879_00509f165a_3, local_t2p_l880_52670afae0_4, local_t2p_l884_c044311f5f_8
                value_227 = "\n"
                value_228 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_227,))
                value_229 = _Cell(value_228)
                value_230 = _Vector([value_229], 1)
                local_t2p_l908_7db36b2428_230 = _Cell(value_230)
                value_232 = local_t2p_l908_7db36b2428_230
                value_233 = value_232
                return value_233
            value_234 = value_226()
            value_235 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_223, value_224, value_225, value_234, True)
            value_236 = value_235
            local_t2p_l909_909fbe256a_236 = value_236
            value_238 = local_t2p_l902_a41dcfb6d4_176
            value_239 = local_t2p_l903_d57d2019b6_179
            value_240 = local_t2p_l909_909fbe256a_236
            value_241 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_238, value_239, value_240, True, True)
            value_242 = local_t2p_l909_909fbe256a_236
            value_243 = value_242
            value_244 = value_243
        else:
            pass
        value_245 = local_t2p_l886_1e2d09f06c_12
        value_246 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_245, True)
        raise _Thrown("_exception_e18b50ad06c684", value_246, True)
        value_247 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_247)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_cal_4ddc3269f3 = False
def fn_vendor_loader_src_config_tree_ts_t2p_cal_4ddc3269f3(state, local_t2p_l910_a5cac83124_0, local_t2p_l911_219720eed0_1, local_t2p_l912_0f23a44815_2, local_t2p_l913_fad8ad5d81_3, local_t2p_l914_cc39e8f058_4, local_t2p_l915_8f4ac80bf9_5, local_t2p_l916_39a91f0ae6_6, local_t2p_l917_2f1829726b_7, local_t2p_l918_0317907e44_8, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_cal_4ddc3269f3"
    if not _by_value:
        local_t2p_l910_a5cac83124_0 = local_t2p_l910_a5cac83124_0._value if not local_t2p_l910_a5cac83124_0._state else local_t2p_l910_a5cac83124_0.get()
        local_t2p_l911_219720eed0_1 = local_t2p_l911_219720eed0_1._value if not local_t2p_l911_219720eed0_1._state else local_t2p_l911_219720eed0_1.get()
        local_t2p_l912_0f23a44815_2 = local_t2p_l912_0f23a44815_2._value if not local_t2p_l912_0f23a44815_2._state else local_t2p_l912_0f23a44815_2.get()
        local_t2p_l913_fad8ad5d81_3 = local_t2p_l913_fad8ad5d81_3._value if not local_t2p_l913_fad8ad5d81_3._state else local_t2p_l913_fad8ad5d81_3.get()
        local_t2p_l914_cc39e8f058_4 = local_t2p_l914_cc39e8f058_4._value if not local_t2p_l914_cc39e8f058_4._state else local_t2p_l914_cc39e8f058_4.get()
        local_t2p_l915_8f4ac80bf9_5 = local_t2p_l915_8f4ac80bf9_5._value if not local_t2p_l915_8f4ac80bf9_5._state else local_t2p_l915_8f4ac80bf9_5.get()
        local_t2p_l916_39a91f0ae6_6 = local_t2p_l916_39a91f0ae6_6._value if not local_t2p_l916_39a91f0ae6_6._state else local_t2p_l916_39a91f0ae6_6.get()
        local_t2p_l918_0317907e44_8 = local_t2p_l918_0317907e44_8._value if not local_t2p_l918_0317907e44_8._state else local_t2p_l918_0317907e44_8.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_cal_4ddc3269f3, unit_51fda80c043a
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_cal_4ddc3269f3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_cal_4ddc3269f3 = True
    try:
        value_10 = local_t2p_l910_a5cac83124_0
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l911_219720eed0_1
        value_13 = local_t2p_l912_0f23a44815_2
        value_14 = local_t2p_l913_fad8ad5d81_3
        value_15 = local_t2p_l914_cc39e8f058_4
        value_16 = local_t2p_l918_0317907e44_8
        value_17 = _Cell(value_16)
        value_18 = local_t2p_l915_8f4ac80bf9_5
        value_19 = _Cell(value_18)
        value_20 = local_t2p_l916_39a91f0ae6_6
        value_21 = _Cell(value_20)
        value_22 = local_t2p_l918_0317907e44_8
        value_23 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_22, 0.0, True)
        value_24 = fn_vendor_loader_src_config_tree_ts_t2p_fn__a0fbe23494(state, value_11, value_12, value_13, value_14, value_15, value_17, value_19, value_21, value_23, True)
        return value_24
        return None
    except _Return as returned:
        return returned.value
