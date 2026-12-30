# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cordis_src_reflect_ts_enhanceAcce_174cd348e0 = False
def fn_vendor_cordis_src_reflect_ts_enhanceAcce_174cd348e0(state, local_t2p_l1_135d58562b_0, local_t2p_l2_2f5406a576_1, local_t2p_l3_4724bf89c3_2, local_t2p_l4_683efe3e44_3, _by_value=False):
    "Generated function: fn_vendor_cordis_src_reflect_ts_enhanceAcce_174cd348e0"
    if not _by_value:
        local_t2p_l4_683efe3e44_3 = local_t2p_l4_683efe3e44_3._value if not local_t2p_l4_683efe3e44_3._state else local_t2p_l4_683efe3e44_3.get()
    global _linked_fn_vendor_cordis_src_reflect_ts_enhanceAcce_174cd348e0, unit_4d89f1d7a209, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_reflect_ts_enhanceAcce_174cd348e0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_reflect_ts_enhanceAcce_174cd348e0 = True
    try:
        value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "error", False, True)
        local_t2p_l5_b0cb50bf84_5 = value_5
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "lines", False, True)
        local_t2p_l6_67104717c4_7 = value_7
        value_9 = local_t2p_l5_b0cb50bf84_5
        value_10 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Error", True, True)
        value_11 = local_t2p_l4_683efe3e44_3
        value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_11, "message", True)
        value_13 = _Cell(value_12)
        value_14 = _Vector([value_13], 1)
        local_t2p_l7_cf2c831fd4_14 = _Cell(value_14)
        value_16 = local_t2p_l7_cf2c831fd4_14
        value_17 = value_16
        value_18 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_10, value_17, True)
        value_19 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_9, value_18, True)
        value_20 = local_t2p_l6_67104717c4_7
        value_21 = local_t2p_l5_b0cb50bf84_5
        value_22 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_21, True)
        value_23 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_22, "stack", True)
        local_t2p_l8_73d7c64049_23 = value_23
        value_25 = local_t2p_l8_73d7c64049_23
        value_26 = "split"
        value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_26,))
        value_28 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_25, value_27, True)
        local_t2p_l9_48b1474cb7_28 = value_28
        value_30 = local_t2p_l8_73d7c64049_23
        value_31 = local_t2p_l9_48b1474cb7_28
        value_32 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_30, value_31, True)
        local_t2p_l10_bfb1783f2d_32 = value_32
        value_34 = local_t2p_l10_bfb1783f2d_32
        value_35 = local_t2p_l8_73d7c64049_23
        value_36 = local_t2p_l9_48b1474cb7_28
        value_37 = "\n"
        value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_37,))
        value_39 = _Cell(value_38)
        value_40 = _Vector([value_39], 1)
        local_t2p_l11_3de17e38ad_40 = _Cell(value_40)
        value_42 = local_t2p_l11_3de17e38ad_40
        value_43 = value_42
        value_44 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_34, value_35, value_36, value_43, True)
        value_45 = value_44
        value_46 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_20, value_45, True)
        value_47 = local_t2p_l6_67104717c4_7
        value_48 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_47, True)
        local_t2p_l12_ce5cecb714_48 = value_48
        value_50 = local_t2p_l12_ce5cecb714_48
        value_51 = "splice"
        value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_51,))
        value_53 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_50, value_52, True)
        local_t2p_l13_7c5e0b83ce_53 = value_53
        value_55 = local_t2p_l12_ce5cecb714_48
        value_56 = local_t2p_l13_7c5e0b83ce_53
        value_57 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_55, value_56, True)
        local_t2p_l14_1e0578a88a_57 = value_57
        value_59 = local_t2p_l14_1e0578a88a_57
        value_60 = local_t2p_l12_ce5cecb714_48
        value_61 = local_t2p_l13_7c5e0b83ce_53
        value_62 = 0.0
        value_63 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_62,))
        value_64 = _Cell(value_63)
        value_65 = 3.0
        value_66 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_65,))
        value_67 = _Cell(value_66)
        value_68 = "Error: "
        value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_68,))
        value_70 = local_t2p_l5_b0cb50bf84_5
        value_71 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_70, True)
        value_72 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_71, "message", True)
        value_73 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_72, True)
        value_74 = ""
        value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_74,))
        value_76 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_73, value_75, True)
        value_77 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_69, value_76, True)
        value_78 = _Cell(value_77)
        value_79 = _Vector([value_64, value_67, value_78], 3)
        local_t2p_l15_c11a0aeb31_79 = _Cell(value_79)
        value_81 = local_t2p_l15_c11a0aeb31_79
        value_82 = value_81
        value_83 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_59, value_60, value_61, value_82, True)
        value_84 = value_83
        value_85 = local_t2p_l5_b0cb50bf84_5
        value_86 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_85, True)
        local_t2p_l16_0ee134e0ea_86 = value_86
        value_88 = "stack"
        value_89 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_88,))
        local_t2p_l17_abcbcd630c_89 = value_89
        value_91 = local_t2p_l6_67104717c4_7
        value_92 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_91, True)
        local_t2p_l18_8601e4b9fd_92 = value_92
        value_94 = local_t2p_l18_8601e4b9fd_92
        value_95 = "join"
        value_96 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_95,))
        value_97 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_94, value_96, True)
        local_t2p_l19_4c1a73dcb3_97 = value_97
        value_99 = local_t2p_l18_8601e4b9fd_92
        value_100 = local_t2p_l19_4c1a73dcb3_97
        value_101 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_99, value_100, True)
        local_t2p_l20_414de710bd_101 = value_101
        value_103 = local_t2p_l20_414de710bd_101
        value_104 = local_t2p_l18_8601e4b9fd_92
        value_105 = local_t2p_l19_4c1a73dcb3_97
        value_106 = "\n"
        value_107 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_106,))
        value_108 = _Cell(value_107)
        value_109 = _Vector([value_108], 1)
        local_t2p_l21_5df930dc86_109 = _Cell(value_109)
        value_111 = local_t2p_l21_5df930dc86_109
        value_112 = value_111
        value_113 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_103, value_104, value_105, value_112, True)
        value_114 = value_113
        local_t2p_l22_ac72df1520_114 = value_114
        value_116 = local_t2p_l16_0ee134e0ea_86
        value_117 = local_t2p_l17_abcbcd630c_89
        value_118 = local_t2p_l22_ac72df1520_114
        value_119 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_116, value_117, value_118, True, True)
        value_120 = local_t2p_l22_ac72df1520_114
        value_121 = value_120
        value_122 = value_121
        value_123 = local_t2p_l5_b0cb50bf84_5
        value_124 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_123, True)
        return value_124
        value_125 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_125
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_reflect_ts_t2p_module__24185388a6 = False
def fn_vendor_cordis_src_reflect_ts_t2p_module__24185388a6(state):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_module__24185388a6"
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_module__24185388a6, unit_5b13a77dc822
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_module__24185388a6:
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_module__24185388a6 = True
    _leaf_result = None
    value_1 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn_vendor_cordis_src_reflect_ts_t2p_call_94_ca33891774 = False
def fn_vendor_cordis_src_reflect_ts_t2p_call_94_ca33891774(state, local_t2p_l181_d33c509333_0, local_t2p_l182_cadb927072_1, local_t2p_l183_c8ce4b4dfb_2, local_t2p_l184_b59a86a168_3, local_t2p_l185_cf50a3ed13_4, local_t2p_l186_9ff616a9ae_5, local_t2p_l187_a8ac76b31e_6, local_t2p_l188_42f5e9db0d_7, local_t2p_l189_8a5c294126_8, _by_value=False):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_call_94_ca33891774"
    if not _by_value:
        local_t2p_l181_d33c509333_0 = local_t2p_l181_d33c509333_0._value if not local_t2p_l181_d33c509333_0._state else local_t2p_l181_d33c509333_0.get()
        local_t2p_l182_cadb927072_1 = local_t2p_l182_cadb927072_1._value if not local_t2p_l182_cadb927072_1._state else local_t2p_l182_cadb927072_1.get()
        local_t2p_l183_c8ce4b4dfb_2 = local_t2p_l183_c8ce4b4dfb_2._value if not local_t2p_l183_c8ce4b4dfb_2._state else local_t2p_l183_c8ce4b4dfb_2.get()
        local_t2p_l184_b59a86a168_3 = local_t2p_l184_b59a86a168_3._value if not local_t2p_l184_b59a86a168_3._state else local_t2p_l184_b59a86a168_3.get()
        local_t2p_l185_cf50a3ed13_4 = local_t2p_l185_cf50a3ed13_4._value if not local_t2p_l185_cf50a3ed13_4._state else local_t2p_l185_cf50a3ed13_4.get()
        local_t2p_l186_9ff616a9ae_5 = local_t2p_l186_9ff616a9ae_5._value if not local_t2p_l186_9ff616a9ae_5._state else local_t2p_l186_9ff616a9ae_5.get()
        local_t2p_l187_a8ac76b31e_6 = local_t2p_l187_a8ac76b31e_6._value if not local_t2p_l187_a8ac76b31e_6._state else local_t2p_l187_a8ac76b31e_6.get()
        local_t2p_l189_8a5c294126_8 = local_t2p_l189_8a5c294126_8._value if not local_t2p_l189_8a5c294126_8._state else local_t2p_l189_8a5c294126_8.get()
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_94_ca33891774, unit_e52c2eb7c37a
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_94_ca33891774:
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_3 as unit_e52c2eb7c37a
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_94_ca33891774 = True
    try:
        value_10 = local_t2p_l181_d33c509333_0
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l182_cadb927072_1
        value_13 = local_t2p_l183_c8ce4b4dfb_2
        value_14 = local_t2p_l184_b59a86a168_3
        value_15 = local_t2p_l185_cf50a3ed13_4
        value_16 = local_t2p_l189_8a5c294126_8
        value_17 = _Cell(value_16)
        value_18 = local_t2p_l186_9ff616a9ae_5
        value_19 = _Cell(value_18)
        value_20 = local_t2p_l187_a8ac76b31e_6
        value_21 = _Cell(value_20)
        value_22 = unit_e52c2eb7c37a.fn_vendor_cordis_src_reflect_ts_t2p_fn_9499_696cd539f5(state, value_11, value_12, value_13, value_14, value_15, value_17, value_19, value_21, True)
        return value_22
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_reflect_ts_t2p_call_12_994a13fe22 = False
def fn_vendor_cordis_src_reflect_ts_t2p_call_12_994a13fe22(state, local_t2p_l366_a68c10f84e_0, local_t2p_l367_14d9630820_1, local_t2p_l368_362cc58a57_2, _by_value=False):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_call_12_994a13fe22"
    if not _by_value:
        local_t2p_l366_a68c10f84e_0 = local_t2p_l366_a68c10f84e_0._value if not local_t2p_l366_a68c10f84e_0._state else local_t2p_l366_a68c10f84e_0.get()
        local_t2p_l367_14d9630820_1 = local_t2p_l367_14d9630820_1._value if not local_t2p_l367_14d9630820_1._state else local_t2p_l367_14d9630820_1.get()
        local_t2p_l368_362cc58a57_2 = local_t2p_l368_362cc58a57_2._value if not local_t2p_l368_362cc58a57_2._state else local_t2p_l368_362cc58a57_2.get()
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_12_994a13fe22, unit_51fda80c043a, unit_621a3ceec29a
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_12_994a13fe22:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_0 as unit_621a3ceec29a
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_12_994a13fe22 = True
    try:
        value_4 = local_t2p_l366_a68c10f84e_0
        value_5 = _Cell(value_4)
        value_6 = local_t2p_l367_14d9630820_1
        value_7 = local_t2p_l368_362cc58a57_2
        value_8 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_7, 0.0, True)
        value_9 = _Cell(value_8)
        value_10 = local_t2p_l368_362cc58a57_2
        value_11 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_10, 1.0, True)
        value_12 = local_t2p_l368_362cc58a57_2
        value_13 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_12, 2.0, True)
        value_14 = _Cell(value_13)
        value_15 = unit_621a3ceec29a.fn_vendor_cordis_src_reflect_ts_t2p_method__a8b82587e4(state, value_5, value_6, value_9, value_11, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_1362_04548a0c8d = False
def fn_vendor_cordis_src_reflect_ts_t2p_fn_1362_04548a0c8d(state, local_t2p_l460_9b507ad7c4_0, local_t2p_l461_2459c399db_1, local_t2p_l462_8dbc4a143e_2, local_t2p_l463_04970c883d_3, local_t2p_l464_06b95a23fa_4, local_t2p_l465_674f3ec0aa_5, local_t2p_l466_b2a921a891_6, local_t2p_l467_77efe3b9a4_7, _by_value=False):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_fn_1362_04548a0c8d"
    if not _by_value:
        local_t2p_l460_9b507ad7c4_0 = local_t2p_l460_9b507ad7c4_0._value if not local_t2p_l460_9b507ad7c4_0._state else local_t2p_l460_9b507ad7c4_0.get()
        local_t2p_l461_2459c399db_1 = local_t2p_l461_2459c399db_1._value if not local_t2p_l461_2459c399db_1._state else local_t2p_l461_2459c399db_1.get()
        local_t2p_l462_8dbc4a143e_2 = local_t2p_l462_8dbc4a143e_2._value if not local_t2p_l462_8dbc4a143e_2._state else local_t2p_l462_8dbc4a143e_2.get()
        local_t2p_l463_04970c883d_3 = local_t2p_l463_04970c883d_3._value if not local_t2p_l463_04970c883d_3._state else local_t2p_l463_04970c883d_3.get()
        local_t2p_l464_06b95a23fa_4 = local_t2p_l464_06b95a23fa_4._value if not local_t2p_l464_06b95a23fa_4._state else local_t2p_l464_06b95a23fa_4.get()
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_1362_04548a0c8d, unit_232313f05355, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_5b13a77dc822, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_af5f5a333bcf, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_1362_04548a0c8d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_c as unit_af5f5a333bcf
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_1362_04548a0c8d = True
    try:
        value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "key", False, True)
        local_t2p_l468_2160f67ed6_9 = value_9
        value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "impl", False, True)
        local_t2p_l469_aa49a37ac2_11 = value_11
        value_13 = local_t2p_l461_2459c399db_1
        value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_13, "props", True)
        value_15 = local_t2p_l462_8dbc4a143e_2
        if value_15 is None:
            raise PortableFault(1, None)
        value_16 = value_15._value if not value_15._state else value_15.get()
        value_17 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_14, value_16, True)
        value_18 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_17, True)
        value_19 = not (value_18)
        value_20 = value_19
        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_20,))
        value_22 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_21, True)
        if value_22:
            value_23 = local_t2p_l461_2459c399db_1
            value_24 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_23, "props", True)
            local_t2p_l470_0dc2b312c2_24 = value_24
            value_26 = local_t2p_l462_8dbc4a143e_2
            if value_26 is None:
                raise PortableFault(1, None)
            value_27 = value_26._value if not value_26._state else value_26.get()
            local_t2p_l471_c83676c4ec_27 = value_27
            value_29 = local_t2p_l470_0dc2b312c2_24
            value_30 = local_t2p_l471_c83676c4ec_27
            value_31 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_29, value_30, True)
            local_t2p_l472_0e053d156a_31 = value_31
            value_33 = local_t2p_l472_0e053d156a_31
            value_34 = value_33.tag
            value_35 = value_34 == 0
            value_36 = value_35
            if not value_35:
                value_37 = local_t2p_l472_0e053d156a_31
                value_38 = value_37.tag
                value_39 = value_38 == 1
                value_36 = value_39
            if value_36:
                def value_41():
                    nonlocal local_t2p_l460_9b507ad7c4_0, local_t2p_l461_2459c399db_1, local_t2p_l462_8dbc4a143e_2, local_t2p_l463_04970c883d_3, local_t2p_l464_06b95a23fa_4
                    value_42 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                    local_t2p_l473_c953517ffb_42 = value_42
                    value_44 = local_t2p_l473_c953517ffb_42
                    value_45 = "service"
                    value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_45,))
                    value_47 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_44, "type", value_46, True)
                    value_48 = local_t2p_l473_c953517ffb_42
                    value_49 = value_48
                    return value_49
                value_50 = value_41()
                local_t2p_l474_1c07885d0b_50 = value_50
                value_52 = local_t2p_l470_0dc2b312c2_24
                value_53 = local_t2p_l471_c83676c4ec_27
                value_54 = local_t2p_l474_1c07885d0b_50
                value_55 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_52, value_53, value_54, True, True)
                value_56 = local_t2p_l474_1c07885d0b_50
                value_57 = value_56
                value_40 = value_57
            else:
                value_58 = local_t2p_l472_0e053d156a_31
                value_40 = value_58
            value_59 = value_40
            value_60 = value_59
        else:
            value_61 = local_t2p_l461_2459c399db_1
            value_62 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_61, "props", True)
            value_63 = local_t2p_l462_8dbc4a143e_2
            if value_63 is None:
                raise PortableFault(1, None)
            value_64 = value_63._value if not value_63._state else value_63.get()
            value_65 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_62, value_64, True)
            value_66 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_65, "type", True)
            value_67 = "service"
            value_68 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_67,))
            value_69 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_66, value_68, True)
            value_70 = not (value_69)
            value_71 = value_70
            value_72 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_71,))
            value_73 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_72, True)
            if value_73:
                value_74 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Error", True, True)
                value_75 = "property \""
                value_76 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_75,))
                value_77 = local_t2p_l462_8dbc4a143e_2
                if value_77 is None:
                    raise PortableFault(1, None)
                value_78 = value_77._value if not value_77._state else value_77.get()
                value_79 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_78, True)
                value_80 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_76, value_79, True)
                value_81 = "\" is already declared as "
                value_82 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_81,))
                value_83 = local_t2p_l461_2459c399db_1
                value_84 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_83, "props", True)
                value_85 = local_t2p_l462_8dbc4a143e_2
                if value_85 is None:
                    raise PortableFault(1, None)
                value_86 = value_85._value if not value_85._state else value_85.get()
                value_87 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_84, value_86, True)
                value_88 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_87, "type", True)
                value_89 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_88, True)
                value_90 = ""
                value_91 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_90,))
                value_92 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_89, value_91, True)
                value_93 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_82, value_92, True)
                value_94 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_80, value_93, True)
                value_95 = _Cell(value_94)
                value_96 = _Vector([value_95], 1)
                local_t2p_l475_7e914a0058_96 = _Cell(value_96)
                value_98 = local_t2p_l475_7e914a0058_96
                value_99 = value_98
                value_100 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_74, value_99, True)
                raise _Thrown("_exception_e18b50ad06c684", value_100, True)
            else:
                pass
        value_101 = local_t2p_l461_2459c399db_1
        value_102 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_101, "props", True)
        local_t2p_l476_ffeb3cef7b_102 = value_102
        value_104 = local_t2p_l462_8dbc4a143e_2
        if value_104 is None:
            raise PortableFault(1, None)
        value_105 = value_104._value if not value_104._state else value_104.get()
        local_t2p_l477_c38470c0d3_105 = value_105
        value_107 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l478_ae37251f97_107 = value_107
        value_109 = local_t2p_l478_ae37251f97_107
        value_110 = "service"
        value_111 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_110,))
        value_112 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_109, "type", value_111, True)
        value_113 = local_t2p_l478_ae37251f97_107
        value_114 = value_113
        local_t2p_l479_05409d6a8c_114 = value_114
        value_116 = local_t2p_l476_ffeb3cef7b_102
        value_117 = local_t2p_l477_c38470c0d3_105
        value_118 = local_t2p_l479_05409d6a8c_114
        value_119 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_116, value_117, value_118, True, True)
        value_120 = local_t2p_l479_05409d6a8c_114
        value_121 = value_120
        value_122 = value_121
        value_123 = local_t2p_l461_2459c399db_1
        value_124 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_123, "ctx", True)
        value_125 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
        value_125 = value_125._value if not value_125._state else value_125.get()
        value_126 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_125, "symbols", "symbols", True)
        value_127 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_126, "root", True)
        value_128 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_124, value_127, True)
        value_129 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
        value_129 = value_129._value if not value_129._state else value_129.get()
        value_130 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_129, "symbols", "symbols", True)
        value_131 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_130, "isolate", True)
        value_132 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_128, value_131, True)
        local_t2p_l480_3616a0eccc_132 = value_132
        value_134 = local_t2p_l462_8dbc4a143e_2
        if value_134 is None:
            raise PortableFault(1, None)
        value_135 = value_134._value if not value_134._state else value_134.get()
        local_t2p_l481_b96326ab50_135 = value_135
        value_137 = local_t2p_l480_3616a0eccc_132
        value_138 = local_t2p_l481_b96326ab50_135
        value_139 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_137, value_138, True)
        local_t2p_l482_951451dd01_139 = value_139
        value_141 = local_t2p_l482_951451dd01_139
        value_142 = value_141.tag
        value_143 = value_142 == 0
        value_144 = value_143
        if not value_143:
            value_145 = local_t2p_l482_951451dd01_139
            value_146 = value_145.tag
            value_147 = value_146 == 1
            value_144 = value_147
        if value_144:
            value_149 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Symbol", True, True)
            value_150 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_151 = local_t2p_l462_8dbc4a143e_2
            if value_151 is None:
                raise PortableFault(1, None)
            value_152 = value_151._value if not value_151._state else value_151.get()
            value_153 = _Cell(value_152)
            value_154 = _Vector([value_153], 1)
            local_t2p_l483_22f2ebc3d5_154 = _Cell(value_154)
            value_156 = local_t2p_l483_22f2ebc3d5_154
            value_157 = value_156
            value_158 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_149, value_150, value_157, "Symbol", True, True)
            local_t2p_l484_6f79ce13b2_158 = value_158
            value_160 = local_t2p_l480_3616a0eccc_132
            value_161 = local_t2p_l481_b96326ab50_135
            value_162 = local_t2p_l484_6f79ce13b2_158
            value_163 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_160, value_161, value_162, True, True)
            value_164 = local_t2p_l484_6f79ce13b2_158
            value_165 = value_164
            value_148 = value_165
        else:
            value_166 = local_t2p_l482_951451dd01_139
            value_148 = value_166
        value_167 = value_148
        value_168 = value_167
        value_169 = local_t2p_l468_2160f67ed6_9
        value_170 = local_t2p_l461_2459c399db_1
        value_171 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_170, "ctx", True)
        value_172 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
        value_172 = value_172._value if not value_172._state else value_172.get()
        value_173 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_172, "symbols", "symbols", True)
        value_174 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_173, "isolate", True)
        value_175 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_171, value_174, True)
        value_176 = local_t2p_l462_8dbc4a143e_2
        if value_176 is None:
            raise PortableFault(1, None)
        value_177 = value_176._value if not value_176._state else value_176.get()
        value_178 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_175, value_177, True)
        value_179 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_169, value_178, True)
        value_180 = local_t2p_l469_aa49a37ac2_11
        value_181 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l485_5c45851d91_181 = value_181
        value_183 = local_t2p_l485_5c45851d91_181
        value_184 = local_t2p_l461_2459c399db_1
        local_t2p_l486_cac44bebe9_184 = value_184
        value_186 = "_implCounter"
        value_187 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_186,))
        local_t2p_l487_b0a398fc1c_187 = value_187
        value_189 = local_t2p_l486_cac44bebe9_184
        value_190 = local_t2p_l487_b0a398fc1c_187
        value_191 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_189, value_190, True)
        value_192 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsToNumeric_156369____e775d3e885(state, value_191, True)
        local_t2p_l488_78b76163f2_192 = value_192
        value_194 = local_t2p_l488_78b76163f2_192
        value_195 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumericStep_157564____6ce8b6abcb(state, value_194, 1.0, True)
        local_t2p_l489_42336b02b8_195 = value_195
        value_197 = local_t2p_l486_cac44bebe9_184
        value_198 = local_t2p_l487_b0a398fc1c_187
        value_199 = local_t2p_l489_42336b02b8_195
        value_200 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_197, value_198, value_199, True, True)
        value_201 = local_t2p_l489_42336b02b8_195
        value_202 = value_201
        value_203 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_183, "uid", value_202, True)
        value_204 = local_t2p_l485_5c45851d91_181
        value_205 = local_t2p_l462_8dbc4a143e_2
        if value_205 is None:
            raise PortableFault(1, None)
        value_206 = value_205._value if not value_205._state else value_205.get()
        value_207 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_204, "name", value_206, True)
        value_208 = local_t2p_l485_5c45851d91_181
        value_209 = local_t2p_l463_04970c883d_3
        value_210 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_208, "value", value_209, True)
        value_211 = local_t2p_l485_5c45851d91_181
        value_212 = local_t2p_l461_2459c399db_1
        value_213 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_212, "ctx", True)
        value_214 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_211, "ctx", value_213, True)
        value_215 = local_t2p_l485_5c45851d91_181
        value_216 = local_t2p_l464_06b95a23fa_4
        value_217 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_215, "check", value_216, True)
        value_218 = local_t2p_l485_5c45851d91_181
        value_219 = local_t2p_l468_2160f67ed6_9
        value_220 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_219, True)
        value_221 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_218, "isolate", value_220, True)
        value_222 = local_t2p_l485_5c45851d91_181
        value_223 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Set", True, True)
        value_224 = _Vector([], 0)
        local_t2p_l490_58e23165ad_224 = _Cell(value_224)
        value_226 = local_t2p_l490_58e23165ad_224
        value_227 = value_226
        value_228 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_223, value_227, True)
        value_229 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_222, "dependents", value_228, True)
        value_230 = local_t2p_l485_5c45851d91_181
        value_231 = value_230
        value_232 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_180, value_231, True)
        value_233 = local_t2p_l461_2459c399db_1
        value_234 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_233, "store", True)
        value_235 = local_t2p_l468_2160f67ed6_9
        value_236 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_235, True)
        value_237 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_234, value_236, True)
        value_238 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_237, True)
        if value_238:
            value_239 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Error", True, True)
            value_240 = "service \""
            value_241 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_240,))
            value_242 = local_t2p_l462_8dbc4a143e_2
            if value_242 is None:
                raise PortableFault(1, None)
            value_243 = value_242._value if not value_242._state else value_242.get()
            value_244 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_243, True)
            value_245 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_241, value_244, True)
            value_246 = "\" has been registered at <"
            value_247 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_246,))
            value_248 = local_t2p_l461_2459c399db_1
            value_249 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_248, "store", True)
            value_250 = local_t2p_l468_2160f67ed6_9
            value_251 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_250, True)
            value_252 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_249, value_251, True)
            value_253 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_252, "ctx", True)
            value_254 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_253, "fiber", True)
            value_255 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_254, "name", True)
            value_256 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_255, True)
            value_257 = ">"
            value_258 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_257,))
            value_259 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_256, value_258, True)
            value_260 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_247, value_259, True)
            value_261 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_245, value_260, True)
            value_262 = _Cell(value_261)
            value_263 = _Vector([value_262], 1)
            local_t2p_l491_126243e8fb_263 = _Cell(value_263)
            value_265 = local_t2p_l491_126243e8fb_263
            value_266 = value_265
            value_267 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_239, value_266, True)
            raise _Thrown("_exception_e18b50ad06c684", value_267, True)
        else:
            pass
        value_268 = local_t2p_l461_2459c399db_1
        value_269 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_268, "store", True)
        local_t2p_l492_e3178678e3_269 = value_269
        value_271 = local_t2p_l468_2160f67ed6_9
        value_272 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_271, True)
        local_t2p_l493_fa8f39ed4f_272 = value_272
        value_274 = local_t2p_l469_aa49a37ac2_11
        value_275 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_274, True)
        local_t2p_l494_ab787e6efb_275 = value_275
        value_277 = local_t2p_l492_e3178678e3_269
        value_278 = local_t2p_l493_fa8f39ed4f_272
        value_279 = local_t2p_l494_ab787e6efb_275
        value_280 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_277, value_278, value_279, True, True)
        value_281 = local_t2p_l494_ab787e6efb_275
        value_282 = value_281
        value_283 = value_282
        value_284 = local_t2p_l461_2459c399db_1
        value_285 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_284, "ctx", True)
        value_286 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_285, "fiber", True)
        value_287 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_286, "provisions", True)
        local_t2p_l495_67f356c5ec_287 = value_287
        value_289 = local_t2p_l495_67f356c5ec_287
        value_290 = "add"
        value_291 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_290,))
        value_292 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_289, value_291, True)
        local_t2p_l496_5b2a6fdfe1_292 = value_292
        value_294 = local_t2p_l495_67f356c5ec_287
        value_295 = local_t2p_l496_5b2a6fdfe1_292
        value_296 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_294, value_295, True)
        local_t2p_l497_ae6655a79d_296 = value_296
        value_298 = local_t2p_l497_ae6655a79d_296
        value_299 = local_t2p_l495_67f356c5ec_287
        value_300 = local_t2p_l496_5b2a6fdfe1_292
        value_301 = local_t2p_l469_aa49a37ac2_11
        value_302 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_301, True)
        value_303 = _Cell(value_302)
        value_304 = _Vector([value_303], 1)
        local_t2p_l498_469f77a78e_304 = _Cell(value_304)
        value_306 = local_t2p_l498_469f77a78e_304
        value_307 = value_306
        value_308 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_298, value_299, value_300, value_307, True)
        value_309 = value_308
        value_310 = local_t2p_l461_2459c399db_1
        value_311 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_310, "ctx", True)
        value_312 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_311, "fiber", True)
        value_313 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_312, "isReady", True)
        value_314 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_313, True)
        if value_314:
            value_315 = local_t2p_l461_2459c399db_1
            local_t2p_l499_e1383f4d52_315 = value_315
            value_317 = local_t2p_l499_e1383f4d52_315
            value_318 = "notify"
            value_319 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_318,))
            value_320 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_317, value_319, True)
            local_t2p_l500_93817ce5d7_320 = value_320
            value_322 = local_t2p_l499_e1383f4d52_315
            value_323 = local_t2p_l500_93817ce5d7_320
            value_324 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_322, value_323, True)
            local_t2p_l501_1fb8749e80_324 = value_324
            value_326 = local_t2p_l501_1fb8749e80_324
            value_327 = local_t2p_l499_e1383f4d52_315
            value_328 = local_t2p_l500_93817ce5d7_320
            value_329 = local_t2p_l462_8dbc4a143e_2
            if value_329 is None:
                raise PortableFault(1, None)
            value_330 = value_329._value if not value_329._state else value_329.get()
            value_331 = _Cell(value_330)
            value_332 = _Vector([value_331], 1)
            local_t2p_l502_99e128b1e4_332 = _Cell(value_332)
            value_334 = local_t2p_l502_99e128b1e4_332
            value_335 = value_334
            value_336 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_335, True)
            value_337 = _Cell(value_336)
            value_338 = _Vector([value_337], 1)
            local_t2p_l503_ed16e6bea3_338 = _Cell(value_338)
            value_340 = local_t2p_l503_ed16e6bea3_338
            value_341 = value_340
            value_342 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_326, value_327, value_328, value_341, True)
            value_343 = value_342
        else:
            pass
        value_344 = local_t2p_l461_2459c399db_1
        value_345 = _Cell(value_344)
        value_346 = local_t2p_l462_8dbc4a143e_2
        value_347 = _Cell(value_346)
        value_348 = local_t2p_l469_aa49a37ac2_11
        value_349 = _Cell(value_348)
        value_350 = local_t2p_l460_9b507ad7c4_0
        value_351 = _Cell(value_350)
        def value_352(capture0, capture1, capture2, capture3):
            def invoke(argument4, argument5):
                return unit_af5f5a333bcf.fn_vendor_cordis_src_reflect_ts_t2p_async_a_09d7f5f81f(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5))
            def clone():
                value_353 = capture0._value if not capture0._state else capture0.get()
                value_354 = _storage._copy_e18b50ad06c684(value_353, True)
                value_355 = _Cell(value_354)
                value_356 = capture1._value if not capture1._state else capture1.get()
                value_357 = _Cell(value_356)
                value_358 = capture2._value if not capture2._state else capture2.get()
                value_359 = _Cell(value_358)
                value_360 = capture3._value if not capture3._state else capture3.get()
                value_361 = _Cell(value_360)
                return value_352(value_355, value_357, value_359, value_361)
            return _Function(unit_af5f5a333bcf.fn_vendor_cordis_src_reflect_ts_t2p_async_a_09d7f5f81f, invoke, clone, state._function_code(unit_af5f5a333bcf.fn_vendor_cordis_src_reflect_ts_t2p_async_a_09d7f5f81f), (state, capture0, capture1, capture2, capture3,))
        value_362 = value_352(value_345, value_347, value_349, value_351)
        value_363 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsAsyncFunction_72852____aaff5219f2(state, "", 0.0, value_362, True)
        raise _Return(value_363)
        value_364 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_364)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_reflect_ts_t2p_call_16_4f06ed4069 = False
def fn_vendor_cordis_src_reflect_ts_t2p_call_16_4f06ed4069(state, local_t2p_l650_18d74559bc_0, local_t2p_l651_34cfb1359f_1, local_t2p_l652_5894f26a25_2, local_t2p_l653_07b27e793e_3, local_t2p_l654_678a640f03_4, local_t2p_l655_353af15445_5, local_t2p_l656_cd98ff9fb5_6, local_t2p_l657_7d4f4a1a81_7, _by_value=False):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_call_16_4f06ed4069"
    if not _by_value:
        local_t2p_l650_18d74559bc_0 = local_t2p_l650_18d74559bc_0._value if not local_t2p_l650_18d74559bc_0._state else local_t2p_l650_18d74559bc_0.get()
        local_t2p_l651_34cfb1359f_1 = local_t2p_l651_34cfb1359f_1._value if not local_t2p_l651_34cfb1359f_1._state else local_t2p_l651_34cfb1359f_1.get()
        local_t2p_l652_5894f26a25_2 = local_t2p_l652_5894f26a25_2._value if not local_t2p_l652_5894f26a25_2._state else local_t2p_l652_5894f26a25_2.get()
        local_t2p_l653_07b27e793e_3 = local_t2p_l653_07b27e793e_3._value if not local_t2p_l653_07b27e793e_3._state else local_t2p_l653_07b27e793e_3.get()
        local_t2p_l654_678a640f03_4 = local_t2p_l654_678a640f03_4._value if not local_t2p_l654_678a640f03_4._state else local_t2p_l654_678a640f03_4.get()
        local_t2p_l655_353af15445_5 = local_t2p_l655_353af15445_5._value if not local_t2p_l655_353af15445_5._state else local_t2p_l655_353af15445_5.get()
        local_t2p_l657_7d4f4a1a81_7 = local_t2p_l657_7d4f4a1a81_7._value if not local_t2p_l657_7d4f4a1a81_7._state else local_t2p_l657_7d4f4a1a81_7.get()
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_16_4f06ed4069, unit_238e0cd6cc14
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_16_4f06ed4069:
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_e as unit_238e0cd6cc14
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_16_4f06ed4069 = True
    try:
        value_9 = local_t2p_l650_18d74559bc_0
        value_10 = local_t2p_l651_34cfb1359f_1
        value_11 = local_t2p_l652_5894f26a25_2
        value_12 = local_t2p_l653_07b27e793e_3
        value_13 = local_t2p_l657_7d4f4a1a81_7
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l654_678a640f03_4
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l655_353af15445_5
        value_18 = _Cell(value_17)
        value_19 = unit_238e0cd6cc14.fn_vendor_cordis_src_reflect_ts_t2p_fn_1670_4b9a596e15(state, value_9, value_10, value_11, value_12, value_14, value_16, value_18, True)
        return value_19
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_2b22911fe2 = False
def fn_vendor_cordis_src_reflect_ts_t2p_generat_2b22911fe2(state, local_t2p_l823_f61a35aebc_0, local_t2p_l824_24222d541b_1, local_t2p_l825_ee2860b1a6_2, local_t2p_l826_eb84f48600_3, local_t2p_l827_cb9fe9de61_4, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_generat_2b22911fe2"
    if not _by_value:
        local_t2p_l823_f61a35aebc_0 = local_t2p_l823_f61a35aebc_0._value if not local_t2p_l823_f61a35aebc_0._state else local_t2p_l823_f61a35aebc_0.get()
        local_t2p_l824_24222d541b_1 = local_t2p_l824_24222d541b_1._value if not local_t2p_l824_24222d541b_1._state else local_t2p_l824_24222d541b_1.get()
        local_t2p_l825_ee2860b1a6_2 = local_t2p_l825_ee2860b1a6_2._value if not local_t2p_l825_ee2860b1a6_2._state else local_t2p_l825_ee2860b1a6_2.get()
        local_t2p_l826_eb84f48600_3 = local_t2p_l826_eb84f48600_3._value if not local_t2p_l826_eb84f48600_3._state else local_t2p_l826_eb84f48600_3.get()
        local_t2p_l827_cb9fe9de61_4 = local_t2p_l827_cb9fe9de61_4._value if not local_t2p_l827_cb9fe9de61_4._state else local_t2p_l827_cb9fe9de61_4.get()
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_2b22911fe2, unit_0318d9b8e7b9, unit_a28d0c353178, unit_abed5a0c2429, unit_de618a50001c
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_2b22911fe2:
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_1 as unit_0318d9b8e7b9
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_5 as unit_abed5a0c2429
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_2b22911fe2 = True
    try:
        value_6 = local_t2p_l827_cb9fe9de61_4
        value_7 = local_t2p_l827_cb9fe9de61_4
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_7, True)
        value_9 = unit_de618a50001c.fn_t2p_rt_core_ts_jsArrayOf_401150____0f13aff472(state, value_8, True)
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, value_6, "@t2:async:18151:18163:arrayPattern", value_9, True)
        value_11 = local_t2p_l827_cb9fe9de61_4
        value_12 = local_t2p_l823_f61a35aebc_0
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l824_24222d541b_1
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l825_ee2860b1a6_2
        value_17 = _Cell(value_16)
        value_18 = local_t2p_l826_eb84f48600_3
        value_19 = _Cell(value_18)
        def value_20(capture0, capture1, capture2, capture3):
            def invoke(argument4):
                return unit_0318d9b8e7b9.fn_vendor_cordis_src_reflect_ts_t2p_generat_f9aa8e680d(state, capture0, capture1, capture2, capture3, _Cell(argument4))
            def clone():
                value_21 = capture0._value if not capture0._state else capture0.get()
                value_22 = _storage._copy_e18b50ad06c684(value_21, True)
                value_23 = _Cell(value_22)
                value_24 = capture1._value if not capture1._state else capture1.get()
                value_25 = _storage._copy_e18b50ad06c684(value_24, True)
                value_26 = _Cell(value_25)
                value_27 = capture2._value if not capture2._state else capture2.get()
                value_28 = _Cell(value_27)
                value_29 = capture3._value if not capture3._state else capture3.get()
                value_30 = _Cell(value_29)
                return value_20(value_23, value_26, value_28, value_30)
            return _Function(unit_0318d9b8e7b9.fn_vendor_cordis_src_reflect_ts_t2p_generat_f9aa8e680d, invoke, clone, state._function_code(unit_0318d9b8e7b9.fn_vendor_cordis_src_reflect_ts_t2p_generat_f9aa8e680d), (state, capture0, capture1, capture2, capture3,))
        value_31 = value_20(value_13, value_15, value_17, value_19)
        value_32 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncPushFinally_20355_6e2fc1502b(state, value_11, value_31, True)
        value_33 = local_t2p_l827_cb9fe9de61_4
        value_34 = local_t2p_l823_f61a35aebc_0
        value_35 = _Cell(value_34)
        value_36 = local_t2p_l824_24222d541b_1
        value_37 = _Cell(value_36)
        value_38 = local_t2p_l825_ee2860b1a6_2
        value_39 = _Cell(value_38)
        value_40 = local_t2p_l826_eb84f48600_3
        value_41 = _Cell(value_40)
        def value_42(capture0, capture1, capture2, capture3):
            def invoke(argument4):
                return unit_abed5a0c2429.fn_vendor_cordis_src_reflect_ts_t2p_generat_58e145eb4f(state, capture0, capture1, capture2, capture3, _Cell(argument4))
            def clone():
                value_43 = capture0._value if not capture0._state else capture0.get()
                value_44 = _storage._copy_e18b50ad06c684(value_43, True)
                value_45 = _Cell(value_44)
                value_46 = capture1._value if not capture1._state else capture1.get()
                value_47 = _storage._copy_e18b50ad06c684(value_46, True)
                value_48 = _Cell(value_47)
                value_49 = capture2._value if not capture2._state else capture2.get()
                value_50 = _Cell(value_49)
                value_51 = capture3._value if not capture3._state else capture3.get()
                value_52 = _Cell(value_51)
                return value_42(value_45, value_48, value_50, value_52)
            return _Function(unit_abed5a0c2429.fn_vendor_cordis_src_reflect_ts_t2p_generat_58e145eb4f, invoke, clone, state._function_code(unit_abed5a0c2429.fn_vendor_cordis_src_reflect_ts_t2p_generat_58e145eb4f), (state, capture0, capture1, capture2, capture3,))
        value_53 = value_42(value_35, value_37, value_39, value_41)
        value_54 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_33, value_53, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_reflect_ts_t2p_call_19_144c5e24f6 = False
def fn_vendor_cordis_src_reflect_ts_t2p_call_19_144c5e24f6(state, local_t2p_l941_c4eb588b19_0, local_t2p_l942_ac09700e8a_1, local_t2p_l943_4bfd2f2df0_2, _by_value=False):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_call_19_144c5e24f6"
    if not _by_value:
        local_t2p_l941_c4eb588b19_0 = local_t2p_l941_c4eb588b19_0._value if not local_t2p_l941_c4eb588b19_0._state else local_t2p_l941_c4eb588b19_0.get()
        local_t2p_l942_ac09700e8a_1 = local_t2p_l942_ac09700e8a_1._value if not local_t2p_l942_ac09700e8a_1._state else local_t2p_l942_ac09700e8a_1.get()
        local_t2p_l943_4bfd2f2df0_2 = local_t2p_l943_4bfd2f2df0_2._value if not local_t2p_l943_4bfd2f2df0_2._state else local_t2p_l943_4bfd2f2df0_2.get()
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_19_144c5e24f6, unit_51fda80c043a, unit_eadacdd80e84
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_19_144c5e24f6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_a as unit_eadacdd80e84
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_19_144c5e24f6 = True
    try:
        value_4 = local_t2p_l941_c4eb588b19_0
        value_5 = _Cell(value_4)
        value_6 = local_t2p_l942_ac09700e8a_1
        value_7 = local_t2p_l943_4bfd2f2df0_2
        value_8 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_7, 0.0, True)
        value_9 = unit_eadacdd80e84.fn_vendor_cordis_src_reflect_ts_t2p_method__5b21090190(state, value_5, value_6, value_8, True)
        return value_9
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_reflect_ts_t2p_call_19_eb16243a5c = False
def fn_vendor_cordis_src_reflect_ts_t2p_call_19_eb16243a5c(state, local_t2p_l954_f29885f9c6_0, local_t2p_l955_ed4038ec66_1, local_t2p_l956_b36f784e82_2, local_t2p_l957_c869e195b8_3, local_t2p_l958_98f1915cd5_4, local_t2p_l959_2bb5b029e5_5, _by_value=False):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_call_19_eb16243a5c"
    if not _by_value:
        local_t2p_l954_f29885f9c6_0 = local_t2p_l954_f29885f9c6_0._value if not local_t2p_l954_f29885f9c6_0._state else local_t2p_l954_f29885f9c6_0.get()
        local_t2p_l955_ed4038ec66_1 = local_t2p_l955_ed4038ec66_1._value if not local_t2p_l955_ed4038ec66_1._state else local_t2p_l955_ed4038ec66_1.get()
        local_t2p_l956_b36f784e82_2 = local_t2p_l956_b36f784e82_2._value if not local_t2p_l956_b36f784e82_2._state else local_t2p_l956_b36f784e82_2.get()
        local_t2p_l957_c869e195b8_3 = local_t2p_l957_c869e195b8_3._value if not local_t2p_l957_c869e195b8_3._state else local_t2p_l957_c869e195b8_3.get()
        local_t2p_l959_2bb5b029e5_5 = local_t2p_l959_2bb5b029e5_5._value if not local_t2p_l959_2bb5b029e5_5._state else local_t2p_l959_2bb5b029e5_5.get()
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_19_eb16243a5c, unit_51fda80c043a, unit_af5f5a333bcf
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_19_eb16243a5c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_c as unit_af5f5a333bcf
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_19_eb16243a5c = True
    try:
        value_7 = local_t2p_l954_f29885f9c6_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l955_ed4038ec66_1
        value_10 = local_t2p_l959_2bb5b029e5_5
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l956_b36f784e82_2
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l957_c869e195b8_3
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l959_2bb5b029e5_5
        value_17 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_16, 0.0, True)
        value_18 = unit_af5f5a333bcf.fn_vendor_cordis_src_reflect_ts_t2p_fn_1956_ffe4eacd2c(state, value_8, value_9, value_11, value_13, value_15, value_17, True)
        return value_18
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_reflect_ts_RESERVED_WO_4e5d3f34dc = False
def fn_vendor_cordis_src_reflect_ts_RESERVED_WO_4e5d3f34dc(state):
    "Generated function: fn_vendor_cordis_src_reflect_ts_RESERVED_WO_4e5d3f34dc"
    global _linked_fn_vendor_cordis_src_reflect_ts_RESERVED_WO_4e5d3f34dc, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_reflect_ts_RESERVED_WO_4e5d3f34dc:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_reflect_ts_RESERVED_WO_4e5d3f34dc = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "RESERVED_WORDS", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value
