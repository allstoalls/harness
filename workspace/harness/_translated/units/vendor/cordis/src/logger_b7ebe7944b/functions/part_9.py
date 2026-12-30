# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cordis_src_logger_ts_t2p_call_255_41af99281d = False
def fn_vendor_cordis_src_logger_ts_t2p_call_255_41af99281d(state, local_t2p_l135_096085a258_0, local_t2p_l136_ae846fa7aa_1, local_t2p_l137_81d478ef98_2, _by_value=False):
    "Generated function: fn_vendor_cordis_src_logger_ts_t2p_call_255_41af99281d"
    if not _by_value:
        local_t2p_l135_096085a258_0 = local_t2p_l135_096085a258_0._value if not local_t2p_l135_096085a258_0._state else local_t2p_l135_096085a258_0.get()
        local_t2p_l136_ae846fa7aa_1 = local_t2p_l136_ae846fa7aa_1._value if not local_t2p_l136_ae846fa7aa_1._state else local_t2p_l136_ae846fa7aa_1.get()
        local_t2p_l137_81d478ef98_2 = local_t2p_l137_81d478ef98_2._value if not local_t2p_l137_81d478ef98_2._state else local_t2p_l137_81d478ef98_2.get()
    global _linked_fn_vendor_cordis_src_logger_ts_t2p_call_255_41af99281d, unit_51fda80c043a, unit_cf188636877f
    if not _linked_fn_vendor_cordis_src_logger_ts_t2p_call_255_41af99281d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src.logger_b7ebe7944b.functions import part_8 as unit_cf188636877f
        _linked_fn_vendor_cordis_src_logger_ts_t2p_call_255_41af99281d = True
    try:
        value_4 = local_t2p_l135_096085a258_0
        value_5 = _Cell(value_4)
        value_6 = local_t2p_l136_ae846fa7aa_1
        value_7 = _Cell(value_6)
        value_8 = local_t2p_l137_81d478ef98_2
        value_9 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_8, 0.0, True)
        value_10 = local_t2p_l137_81d478ef98_2
        value_11 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_10, 1.0, True)
        value_12 = local_t2p_l137_81d478ef98_2
        value_13 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_12, 2.0, True)
        value_14 = local_t2p_l137_81d478ef98_2
        value_15 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_14, 3.0, True)
        value_16 = unit_cf188636877f.fn_vendor_cordis_src_logger_ts_t2p_method_2_db6b592797(state, value_5, value_7, value_9, value_11, value_13, value_15, True)
        return value_16
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_logger_ts_t2p_method_2_07182a9908 = False
def fn_vendor_cordis_src_logger_ts_t2p_method_2_07182a9908(state, local_t2p_l138_ca7e7b6362_0, local_t2p_l139_5521bc3a57_1, local_t2p_l140_e536a2cffc_2, local_t2p_l141_870182163f_3, _by_value=False):
    "Generated function: fn_vendor_cordis_src_logger_ts_t2p_method_2_07182a9908"
    if not _by_value:
        local_t2p_l140_e536a2cffc_2 = local_t2p_l140_e536a2cffc_2._value if not local_t2p_l140_e536a2cffc_2._state else local_t2p_l140_e536a2cffc_2.get()
        local_t2p_l141_870182163f_3 = local_t2p_l141_870182163f_3._value if not local_t2p_l141_870182163f_3._state else local_t2p_l141_870182163f_3.get()
    global _linked_fn_vendor_cordis_src_logger_ts_t2p_method_2_07182a9908, unit_276400ce220d, unit_3d0c4d3b503e, unit_51fda80c043a, unit_58f9b655bc45, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_logger_ts_t2p_method_2_07182a9908:
        from harness._translated.units.vendor.cordis.src import logger_b7ebe7944b as unit_276400ce220d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import bitwise_5023304fae as unit_58f9b655bc45
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_logger_ts_t2p_method_2_07182a9908 = True
    try:
        value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "hash", True, True)
        local_t2p_l142_7614050236_5 = value_5
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "colors", False, True)
        local_t2p_l143_6d81c35155_7 = value_7
        value_9 = local_t2p_l142_7614050236_5
        value_10 = 0.0
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_10,))
        value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_9, value_11, True)
        value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "i", True, True)
        local_t2p_l144_afba9a0f90_13 = _Cell(value_13)
        value_15 = local_t2p_l144_afba9a0f90_13._value if not local_t2p_l144_afba9a0f90_13._state else local_t2p_l144_afba9a0f90_13.get()
        value_16 = 0.0
        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_16,))
        value_18 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_15, value_17, True)
        value_19 = local_t2p_l144_afba9a0f90_13._value if not local_t2p_l144_afba9a0f90_13._state else local_t2p_l144_afba9a0f90_13.get()
        value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNextIterationCell_f1a781de00(state, value_19, True)
        local_t2p_l144_afba9a0f90_13._value = value_20
        local_t2p_l144_afba9a0f90_13._state = 0
        while True:
            value_21 = local_t2p_l144_afba9a0f90_13._value if not local_t2p_l144_afba9a0f90_13._state else local_t2p_l144_afba9a0f90_13.get()
            value_22 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_21, True)
            value_23 = local_t2p_l140_e536a2cffc_2
            value_24 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_23, "length", True)
            value_25 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_22, value_24, "Lt", True)
            value_26 = value_25
            value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_26,))
            value_28 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_27, True)
            value_29 = value_28
            if not value_29:
                break
            try:
                value_30 = local_t2p_l142_7614050236_5
                value_31 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_30, True)
                value_32 = 3.0
                value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_32,))
                value_34 = unit_58f9b655bc45.fn_t2p_rt_bitwise_ts_jsShiftLeft_2432____ae271a41d1(state, value_31, value_33, True)
                value_35 = local_t2p_l142_7614050236_5
                value_36 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_35, True)
                value_37 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSubtract_370274____164f16eac9(state, value_34, value_36, True)
                value_38 = local_t2p_l140_e536a2cffc_2
                local_t2p_l145_0cd52f4c23_38 = value_38
                value_40 = local_t2p_l145_0cd52f4c23_38
                value_41 = "charCodeAt"
                value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_41,))
                value_43 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_40, value_42, True)
                local_t2p_l146_e0c98ecf34_43 = value_43
                value_45 = local_t2p_l145_0cd52f4c23_38
                value_46 = local_t2p_l146_e0c98ecf34_43
                value_47 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_45, value_46, True)
                local_t2p_l147_f90dc91665_47 = value_47
                value_49 = local_t2p_l147_f90dc91665_47
                value_50 = local_t2p_l145_0cd52f4c23_38
                value_51 = local_t2p_l146_e0c98ecf34_43
                value_52 = local_t2p_l144_afba9a0f90_13._value if not local_t2p_l144_afba9a0f90_13._state else local_t2p_l144_afba9a0f90_13.get()
                value_53 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_52, True)
                value_54 = _Cell(value_53)
                value_55 = _Vector([value_54], 1)
                local_t2p_l148_6d4368a803_55 = _Cell(value_55)
                value_57 = local_t2p_l148_6d4368a803_55
                value_58 = value_57
                value_59 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_49, value_50, value_51, value_58, True)
                value_60 = value_59
                value_61 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_37, value_60, True)
                value_62 = 13.0
                value_63 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_62,))
                value_64 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_61, value_63, True)
                local_t2p_l149_a3697c3e83_64 = value_64
                value_66 = local_t2p_l142_7614050236_5
                value_67 = local_t2p_l149_a3697c3e83_64
                value_68 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_66, value_67, True)
                value_69 = local_t2p_l149_a3697c3e83_64
                value_70 = value_69
                value_71 = value_70
                value_72 = local_t2p_l142_7614050236_5
                value_73 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_72, "hash", True)
                local_t2p_l150_e87f8ce08f_73 = value_73
                value_75 = local_t2p_l150_e87f8ce08f_73
                value_76 = 0.0
                value_77 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_76,))
                value_78 = unit_58f9b655bc45.fn_t2p_rt_bitwise_ts_jsBitOr_1703____205d549434(state, value_75, value_77, True)
                local_t2p_l151_9fc4f6207a_78 = value_78
                value_80 = local_t2p_l142_7614050236_5
                value_81 = local_t2p_l151_9fc4f6207a_78
                value_82 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_80, value_81, True)
                value_83 = local_t2p_l151_9fc4f6207a_78
                value_84 = value_83
                value_85 = value_84
                value_86 = value_85
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_87 = local_t2p_l144_afba9a0f90_13._value if not local_t2p_l144_afba9a0f90_13._state else local_t2p_l144_afba9a0f90_13.get()
                value_88 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNextIterationCell_f1a781de00(state, value_87, True)
                local_t2p_l144_afba9a0f90_13._value = value_88
                local_t2p_l144_afba9a0f90_13._state = 0
                value_89 = local_t2p_l144_afba9a0f90_13._value if not local_t2p_l144_afba9a0f90_13._state else local_t2p_l144_afba9a0f90_13.get()
                value_90 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_89, "i", True)
                value_91 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsToNumeric_156369____e775d3e885(state, value_90, True)
                local_t2p_l152_3241db987f_91 = value_91
                value_93 = local_t2p_l152_3241db987f_91
                value_94 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumericStep_157564____6ce8b6abcb(state, value_93, 1.0, True)
                local_t2p_l153_32630c5be0_94 = value_94
                value_96 = local_t2p_l144_afba9a0f90_13._value if not local_t2p_l144_afba9a0f90_13._state else local_t2p_l144_afba9a0f90_13.get()
                value_97 = local_t2p_l153_32630c5be0_94
                value_98 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_96, value_97, True)
                value_99 = local_t2p_l152_3241db987f_91
                value_100 = value_99
            except _Continue:
                continue
            except _Break:
                break
        value_101 = local_t2p_l143_6d81c35155_7
        value_102 = local_t2p_l141_870182163f_3
        value_103 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_102, True)
        value_104 = not (value_103)
        value_105 = value_104
        value_106 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_105,))
        value_107 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_106, True)
        if value_107:
            value_109 = _Vector([], 0)
            local_t2p_l154_d6377fcd0c_109 = _Cell(value_109)
            value_111 = local_t2p_l154_d6377fcd0c_109
            value_112 = value_111
            value_113 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_112, True)
            value_108 = value_113
        else:
            value_114 = local_t2p_l141_870182163f_3
            value_115 = 2.0
            value_116 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_115,))
            value_117 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_114, value_116, "Ge", True)
            value_118 = value_117
            value_119 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_118,))
            value_120 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_119, True)
            if value_120:
                value_122 = state.global_vendor_cordis_src_logger_ts_c256_5679____35e8d341b7
                value_122 = value_122._value if not value_122._state else value_122.get()
                value_123 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_122, "c256", True)
                value_121 = value_123
            else:
                value_124 = state.global_vendor_cordis_src_logger_ts_c16_5572____7a17683b34
                value_124 = value_124._value if not value_124._state else value_124.get()
                value_125 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_124, "c16", True)
                value_121 = value_125
            value_108 = value_121
        value_126 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_101, value_108, True)
        value_127 = local_t2p_l143_6d81c35155_7
        value_128 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_127, True)
        value_129 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Math", True, True)
        local_t2p_l155_a896252f35_129 = value_129
        value_131 = local_t2p_l155_a896252f35_129
        value_132 = "abs"
        value_133 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_132,))
        value_134 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_131, value_133, True)
        local_t2p_l156_cfe87aebb9_134 = value_134
        value_136 = local_t2p_l155_a896252f35_129
        value_137 = local_t2p_l156_cfe87aebb9_134
        value_138 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_136, value_137, True)
        local_t2p_l157_50fb04dc1b_138 = value_138
        value_140 = local_t2p_l157_50fb04dc1b_138
        value_141 = local_t2p_l155_a896252f35_129
        value_142 = local_t2p_l156_cfe87aebb9_134
        value_143 = local_t2p_l142_7614050236_5
        value_144 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_143, True)
        value_145 = _Cell(value_144)
        value_146 = _Vector([value_145], 1)
        local_t2p_l158_d72a5b5a82_146 = _Cell(value_146)
        value_148 = local_t2p_l158_d72a5b5a82_146
        value_149 = value_148
        value_150 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_140, value_141, value_142, value_149, True)
        value_151 = value_150
        value_152 = local_t2p_l143_6d81c35155_7
        value_153 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_152, True)
        value_154 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_153, "length", True)
        value_155 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsRemainder_370981____7ca9cbac00(state, value_151, value_154, True)
        value_156 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_128, value_155, True)
        return value_156
        value_157 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_157
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_logger_ts_t2p_method_7_256ec20b59 = False
def fn_vendor_cordis_src_logger_ts_t2p_method_7_256ec20b59(state, local_t2p_l431_a3c7a6ae7b_0, local_t2p_l432_a407c87dff_1, local_t2p_l433_9754cc4ce1_2, _by_value=False):
    "Generated function: fn_vendor_cordis_src_logger_ts_t2p_method_7_256ec20b59"
    if not _by_value:
        local_t2p_l431_a3c7a6ae7b_0 = local_t2p_l431_a3c7a6ae7b_0._value if not local_t2p_l431_a3c7a6ae7b_0._state else local_t2p_l431_a3c7a6ae7b_0.get()
        local_t2p_l432_a407c87dff_1 = local_t2p_l432_a407c87dff_1._value if not local_t2p_l432_a407c87dff_1._state else local_t2p_l432_a407c87dff_1.get()
        local_t2p_l433_9754cc4ce1_2 = local_t2p_l433_9754cc4ce1_2._value if not local_t2p_l433_9754cc4ce1_2._state else local_t2p_l433_9754cc4ce1_2.get()
    global _linked_fn_vendor_cordis_src_logger_ts_t2p_method_7_256ec20b59, unit_51fda80c043a, unit_7b3fe7ddb961, unit_8072cb8ae5db, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_logger_ts_t2p_method_7_256ec20b59:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from harness._translated.units.vendor.cordis.src.logger_b7ebe7944b.functions import part_7 as unit_8072cb8ae5db
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_logger_ts_t2p_method_7_256ec20b59 = True
    try:
        value_4 = local_t2p_l432_a407c87dff_1
        value_5 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_4, "ctx", True)
        local_t2p_l434_82ee72bd7a_5 = value_5
        value_7 = local_t2p_l434_82ee72bd7a_5
        value_8 = "effect"
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_8,))
        value_10 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_7, value_9, True)
        local_t2p_l435_db9aa165d2_10 = value_10
        value_12 = local_t2p_l434_82ee72bd7a_5
        value_13 = local_t2p_l435_db9aa165d2_10
        value_14 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_12, value_13, True)
        local_t2p_l436_f9299e6a57_14 = value_14
        value_16 = local_t2p_l436_f9299e6a57_14
        value_17 = local_t2p_l434_82ee72bd7a_5
        value_18 = local_t2p_l435_db9aa165d2_10
        value_19 = local_t2p_l431_a3c7a6ae7b_0
        value_20 = _Cell(value_19)
        value_21 = local_t2p_l432_a407c87dff_1
        value_22 = _Cell(value_21)
        value_23 = local_t2p_l433_9754cc4ce1_2
        value_24 = _Cell(value_23)
        def value_25(capture0, capture1, capture2):
            def invoke(argument3, argument4, argument5, argument6):
                return unit_8072cb8ae5db.fn_vendor_cordis_src_logger_ts_t2p_call_776_d8cadfe54b(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
            def clone():
                value_26 = capture0._value if not capture0._state else capture0.get()
                value_27 = _Cell(value_26)
                value_28 = capture1._value if not capture1._state else capture1.get()
                value_29 = _storage._copy_e18b50ad06c684(value_28, True)
                value_30 = _Cell(value_29)
                value_31 = capture2._value if not capture2._state else capture2.get()
                value_32 = _storage._copy_e18b50ad06c684(value_31, True)
                value_33 = _Cell(value_32)
                return value_25(value_27, value_30, value_33)
            return _Function(unit_8072cb8ae5db.fn_vendor_cordis_src_logger_ts_t2p_call_776_d8cadfe54b, invoke, clone, state._function_code(unit_8072cb8ae5db.fn_vendor_cordis_src_logger_ts_t2p_call_776_d8cadfe54b), (state, capture0, capture1, capture2,))
        value_34 = value_25(value_20, value_22, value_24)
        value_35 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 0.0, "", False, True, value_34, True)
        value_36 = _Cell(value_35)
        value_37 = "ctx.logger.exporter()"
        value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_37,))
        value_39 = _Cell(value_38)
        value_40 = _Vector([value_36, value_39], 2)
        local_t2p_l437_889804e607_40 = _Cell(value_40)
        value_42 = local_t2p_l437_889804e607_40
        value_43 = value_42
        value_44 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_16, value_17, value_18, value_43, True)
        value_45 = value_44
        return value_45
        value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_46
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_logger_ts_t2p_ctor_654_aa63709f4d = False
def fn_vendor_cordis_src_logger_ts_t2p_ctor_654_aa63709f4d(state, local_t2p_l507_974132fc1e_0, local_t2p_l508_c00033ee7a_1, local_t2p_l509_30ff9f5cf5_2, local_t2p_l510_f728cb540b_3, _by_value=False):
    "Generated function: fn_vendor_cordis_src_logger_ts_t2p_ctor_654_aa63709f4d"
    if not _by_value:
        local_t2p_l507_974132fc1e_0 = local_t2p_l507_974132fc1e_0._value if not local_t2p_l507_974132fc1e_0._state else local_t2p_l507_974132fc1e_0.get()
        local_t2p_l508_c00033ee7a_1 = local_t2p_l508_c00033ee7a_1._value if not local_t2p_l508_c00033ee7a_1._state else local_t2p_l508_c00033ee7a_1.get()
        local_t2p_l509_30ff9f5cf5_2 = local_t2p_l509_30ff9f5cf5_2._value if not local_t2p_l509_30ff9f5cf5_2._state else local_t2p_l509_30ff9f5cf5_2.get()
    global _linked_fn_vendor_cordis_src_logger_ts_t2p_ctor_654_aa63709f4d, unit_232313f05355, unit_4d89f1d7a209, unit_51fda80c043a, unit_5b13a77dc822, unit_5eff9a3dc39c, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563, unit_ffc8b0d74469
    if not _linked_fn_vendor_cordis_src_logger_ts_t2p_ctor_654_aa63709f4d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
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
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        from harness._translated.units.vendor.cordis.src.logger_b7ebe7944b.functions import part_f as unit_ffc8b0d74469
        _linked_fn_vendor_cordis_src_logger_ts_t2p_ctor_654_aa63709f4d = True
    try:
        value_5 = local_t2p_l508_c00033ee7a_1
        value_6 = 1000.0
        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_6,))
        value_8 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsDefineClassField_36923__14090ffac0(state, value_5, "bufferSize", value_7, True)
        value_9 = local_t2p_l508_c00033ee7a_1
        value_10 = _Vector([], 0)
        local_t2p_l511_fda375da5f_10 = _Cell(value_10)
        value_12 = local_t2p_l511_fda375da5f_10
        value_13 = value_12
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_13, True)
        value_15 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsDefineClassField_36923__14090ffac0(state, value_9, "buffer", value_14, True)
        value_16 = local_t2p_l508_c00033ee7a_1
        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_18 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsDefineClassField_36923__14090ffac0(state, value_16, "ctx", value_17, True)
        value_19 = local_t2p_l508_c00033ee7a_1
        value_20 = 0.0
        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_20,))
        value_22 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsDefineClassField_36923__14090ffac0(state, value_19, "_snMessage", value_21, True)
        value_23 = local_t2p_l508_c00033ee7a_1
        value_24 = 0.0
        value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_24,))
        value_26 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsDefineClassField_36923__14090ffac0(state, value_23, "_snExporter", value_25, True)
        value_27 = local_t2p_l508_c00033ee7a_1
        value_28 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Map", True, True)
        value_29 = _Vector([], 0)
        local_t2p_l512_06d1e42187_29 = _Cell(value_29)
        value_31 = local_t2p_l512_06d1e42187_29
        value_32 = value_31
        value_33 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_28, value_32, True)
        value_34 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsDefineClassField_36923__14090ffac0(state, value_27, "exporters", value_33, True)
        value_35 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "tracker", False, True)
        local_t2p_l513_e75f8ec5d5_35 = value_35
        value_37 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "self", False, True)
        local_t2p_l514_a1b60fd3d9_37 = value_37
        value_39 = local_t2p_l513_e75f8ec5d5_35
        value_40 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l515_5a7553e71f_40 = value_40
        value_42 = local_t2p_l515_5a7553e71f_40
        value_43 = "ctx"
        value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_43,))
        value_45 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_42, "property", value_44, True)
        value_46 = local_t2p_l515_5a7553e71f_40
        value_47 = True
        value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_47,))
        value_49 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_46, "noShadow", value_48, True)
        value_50 = local_t2p_l515_5a7553e71f_40
        value_51 = value_50
        value_52 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_39, value_51, True)
        value_53 = local_t2p_l514_a1b60fd3d9_37
        value_54 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
        value_54 = value_54._value if not value_54._state else value_54.get()
        value_55 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_54, "createCallable", "createCallable", True)
        value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_57 = "logger"
        value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_57,))
        value_59 = _Cell(value_58)
        value_60 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
        value_60 = value_60._value if not value_60._state else value_60.get()
        value_61 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_60, "joinPrototype", "joinPrototype", True)
        value_62 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_63 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        local_t2p_l516_ae30b01bc5_63 = value_63
        value_65 = local_t2p_l516_ae30b01bc5_63
        value_66 = "getPrototypeOf"
        value_67 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_66,))
        value_68 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_65, value_67, True)
        local_t2p_l517_0d317d136f_68 = value_68
        value_70 = local_t2p_l516_ae30b01bc5_63
        value_71 = local_t2p_l517_0d317d136f_68
        value_72 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_70, value_71, True)
        local_t2p_l518_0660c091ee_72 = value_72
        value_74 = local_t2p_l518_0660c091ee_72
        value_75 = local_t2p_l516_ae30b01bc5_63
        value_76 = local_t2p_l517_0d317d136f_68
        value_77 = local_t2p_l508_c00033ee7a_1
        value_78 = _Cell(value_77)
        value_79 = _Vector([value_78], 1)
        local_t2p_l519_8cffd8b1b1_79 = _Cell(value_79)
        value_81 = local_t2p_l519_8cffd8b1b1_79
        value_82 = value_81
        value_83 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_74, value_75, value_76, value_82, True)
        value_84 = value_83
        value_85 = _Cell(value_84)
        value_86 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Function", True, True)
        value_87 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_86, "prototype", True)
        value_88 = _Cell(value_87)
        value_89 = _Vector([value_85, value_88], 2)
        local_t2p_l520_24a0ed1c81_89 = _Cell(value_89)
        value_91 = local_t2p_l520_24a0ed1c81_89
        value_92 = value_91
        value_93 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_61, value_62, value_92, "joinPrototype", True, True)
        value_94 = _Cell(value_93)
        value_95 = local_t2p_l513_e75f8ec5d5_35
        value_96 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_95, True)
        value_97 = _Cell(value_96)
        value_98 = _Vector([value_59, value_94, value_97], 3)
        local_t2p_l521_fb7dbd9e24_98 = _Cell(value_98)
        value_100 = local_t2p_l521_fb7dbd9e24_98
        value_101 = value_100
        value_102 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_55, value_56, value_101, "createCallable", True, True)
        value_103 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_53, value_102, True)
        value_104 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        local_t2p_l522_60f1e343f3_104 = value_104
        value_106 = local_t2p_l522_60f1e343f3_104
        value_107 = "assign"
        value_108 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_107,))
        value_109 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_106, value_108, True)
        local_t2p_l523_dc52ff6926_109 = value_109
        value_111 = local_t2p_l522_60f1e343f3_104
        value_112 = local_t2p_l523_dc52ff6926_109
        value_113 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_111, value_112, True)
        local_t2p_l524_fe15ee999e_113 = value_113
        value_115 = local_t2p_l524_fe15ee999e_113
        value_116 = local_t2p_l522_60f1e343f3_104
        value_117 = local_t2p_l523_dc52ff6926_109
        value_118 = local_t2p_l514_a1b60fd3d9_37
        value_119 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_118, True)
        value_120 = _Cell(value_119)
        value_121 = local_t2p_l508_c00033ee7a_1
        value_122 = _Cell(value_121)
        value_123 = _Vector([value_120, value_122], 2)
        local_t2p_l525_a3d70e171d_123 = _Cell(value_123)
        value_125 = local_t2p_l525_a3d70e171d_123
        value_126 = value_125
        value_127 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_115, value_116, value_117, value_126, True)
        value_128 = value_127
        value_129 = local_t2p_l514_a1b60fd3d9_37
        value_130 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_129, True)
        local_t2p_l526_573d1a5220_130 = value_130
        value_132 = "ctx"
        value_133 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_132,))
        local_t2p_l527_e0c5459c24_133 = value_133
        value_135 = local_t2p_l509_30ff9f5cf5_2
        local_t2p_l528_c499f3437c_135 = value_135
        value_137 = local_t2p_l526_573d1a5220_130
        value_138 = local_t2p_l527_e0c5459c24_133
        value_139 = local_t2p_l528_c499f3437c_135
        value_140 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_137, value_138, value_139, True, True)
        value_141 = local_t2p_l528_c499f3437c_135
        value_142 = value_141
        value_143 = value_142
        value_144 = state.global_vendor_cosmokit_src_index_ts_t2p_module__15ef790459
        value_144 = value_144._value if not value_144._state else value_144.get()
        value_145 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_144, "defineProperty", "defineProperty", True)
        value_146 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_147 = local_t2p_l514_a1b60fd3d9_37
        value_148 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_147, True)
        value_149 = _Cell(value_148)
        value_150 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
        value_150 = value_150._value if not value_150._state else value_150.get()
        value_151 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_150, "symbols", "symbols", True)
        value_152 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_151, "tracker", True)
        value_153 = _Cell(value_152)
        value_154 = local_t2p_l513_e75f8ec5d5_35
        value_155 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_154, True)
        value_156 = _Cell(value_155)
        value_157 = _Vector([value_149, value_153, value_156], 3)
        local_t2p_l529_e1ecbfe862_157 = _Cell(value_157)
        value_159 = local_t2p_l529_e1ecbfe862_157
        value_160 = value_159
        value_161 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_145, value_146, value_160, "defineProperty", True, True)
        value_162 = local_t2p_l514_a1b60fd3d9_37
        value_163 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_162, True)
        local_t2p_l530_ba9203539e_163 = value_163
        value_165 = local_t2p_l530_ba9203539e_163
        value_166 = "exporter"
        value_167 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_166,))
        value_168 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_165, value_167, True)
        local_t2p_l531_fc838e851f_168 = value_168
        value_170 = local_t2p_l530_ba9203539e_163
        value_171 = local_t2p_l531_fc838e851f_168
        value_172 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_170, value_171, True)
        local_t2p_l532_691e756ac2_172 = value_172
        value_174 = local_t2p_l532_691e756ac2_172
        value_175 = local_t2p_l530_ba9203539e_163
        value_176 = local_t2p_l531_fc838e851f_168
        value_177 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l533_ecda6dd5e5_177 = value_177
        value_179 = local_t2p_l533_ecda6dd5e5_177
        value_180 = 3.0
        value_181 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_180,))
        value_182 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_179, "colors", value_181, True)
        value_183 = local_t2p_l533_ecda6dd5e5_177
        value_184 = local_t2p_l507_974132fc1e_0
        value_185 = _Cell(value_184)
        value_186 = local_t2p_l514_a1b60fd3d9_37
        value_187 = _Cell(value_186)
        def value_188(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return unit_ffc8b0d74469.fn_vendor_cordis_src_logger_ts_t2p_call_717_6fdfe963ea(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_189 = capture0._value if not capture0._state else capture0.get()
                value_190 = _Cell(value_189)
                value_191 = capture1._value if not capture1._state else capture1.get()
                value_192 = _Cell(value_191)
                return value_188(value_190, value_192)
            return _Function(unit_ffc8b0d74469.fn_vendor_cordis_src_logger_ts_t2p_call_717_6fdfe963ea, invoke, clone, state._function_code(unit_ffc8b0d74469.fn_vendor_cordis_src_logger_ts_t2p_call_717_6fdfe963ea), (state, capture0, capture1,))
        value_193 = value_188(value_185, value_187)
        value_194 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "export", 1.0, "", False, True, value_193, True)
        value_195 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_183, "export", value_194, True)
        value_196 = local_t2p_l533_ecda6dd5e5_177
        value_197 = value_196
        value_198 = _Cell(value_197)
        value_199 = _Vector([value_198], 1)
        local_t2p_l534_4bfc2a95c8_199 = _Cell(value_199)
        value_201 = local_t2p_l534_4bfc2a95c8_199
        value_202 = value_201
        value_203 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_174, value_175, value_176, value_202, True)
        value_204 = value_203
        value_205 = local_t2p_l514_a1b60fd3d9_37
        value_206 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_205, True)
        return value_206
        value_207 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_207
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_logger_ts_t2p_export_v_755cda552a = False
def fn_vendor_cordis_src_logger_ts_t2p_export_v_755cda552a(state):
    "Generated function: fn_vendor_cordis_src_logger_ts_t2p_export_v_755cda552a"
    global _linked_fn_vendor_cordis_src_logger_ts_t2p_export_v_755cda552a, unit_276400ce220d
    if not _linked_fn_vendor_cordis_src_logger_ts_t2p_export_v_755cda552a:
        from harness._translated.units.vendor.cordis.src import logger_b7ebe7944b as unit_276400ce220d
        _linked_fn_vendor_cordis_src_logger_ts_t2p_export_v_755cda552a = True
    _leaf_result = None
    value_1 = state.global_vendor_cordis_src_logger_ts_defaultForma_cfbddf59f9
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result
