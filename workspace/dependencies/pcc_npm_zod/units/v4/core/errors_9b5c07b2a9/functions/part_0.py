# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_e9f581e62a = False
def fn____npm_cache_packages_e149b34141797f1bdf_e9f581e62a(state, local_t2p_l197_205f8a75d2_0, local_t2p_l198_da5bf2b888_1, local_t2p_l199_7c77063e68_2, local_t2p_l200_41909c15b8_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e9f581e62a"
    if not _by_value:
        local_t2p_l197_205f8a75d2_0 = local_t2p_l197_205f8a75d2_0._value if not local_t2p_l197_205f8a75d2_0._state else local_t2p_l197_205f8a75d2_0.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e9f581e62a, unit_a3f5c78ce292
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e9f581e62a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e9f581e62a = True
    try:
        value_5 = local_t2p_l197_205f8a75d2_0
        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_5, "message", True)
        return value_6
        return None
    except _Return as returned:
        return returned.value

def fn____npm_cache_packages_e149b34141797f1bdf_e539744d48(state, local_t2p_l201_6cec617665_0, local_t2p_l202_29620d5fd4_1, local_t2p_l203_4e0e49947a_2, local_t2p_l204_5d2babe075_3, local_t2p_l205_1523613f66_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e539744d48"
    if not _by_value:
        local_t2p_l201_6cec617665_0 = local_t2p_l201_6cec617665_0._value if not local_t2p_l201_6cec617665_0._state else local_t2p_l201_6cec617665_0.get()
        local_t2p_l202_29620d5fd4_1 = local_t2p_l202_29620d5fd4_1._value if not local_t2p_l202_29620d5fd4_1._state else local_t2p_l202_29620d5fd4_1.get()
        local_t2p_l203_4e0e49947a_2 = local_t2p_l203_4e0e49947a_2._value if not local_t2p_l203_4e0e49947a_2._state else local_t2p_l203_4e0e49947a_2.get()
        local_t2p_l205_1523613f66_4 = local_t2p_l205_1523613f66_4._value if not local_t2p_l205_1523613f66_4._state else local_t2p_l205_1523613f66_4.get()
    try:
        value_6 = local_t2p_l201_6cec617665_0
        value_7 = local_t2p_l205_1523613f66_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l202_29620d5fd4_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l203_4e0e49947a_2
        value_12 = _Cell(value_11)
        value_13 = fn____npm_cache_packages_e149b34141797f1bdf_e9f581e62a(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_18978d5f94 = False
def fn____npm_cache_packages_e149b34141797f1bdf_18978d5f94(state, local_t2p_l298_485020c907_0, local_t2p_l299_75376850f1_1, local_t2p_l300_5837fcac6d_2, local_t2p_l301_ffbfeb1fe0_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_18978d5f94"
    if not _by_value:
        local_t2p_l301_ffbfeb1fe0_3 = local_t2p_l301_ffbfeb1fe0_3._value if not local_t2p_l301_ffbfeb1fe0_3._state else local_t2p_l301_ffbfeb1fe0_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_18978d5f94, unit_a3f5c78ce292
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_18978d5f94:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_18978d5f94 = True
    try:
        value_5 = local_t2p_l301_ffbfeb1fe0_3
        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_5, "message", True)
        return value_6
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_b944e8c7d5 = False
def fn____npm_cache_packages_e149b34141797f1bdf_b944e8c7d5(state, local_t2p_l302_10e8864d93_0, local_t2p_l303_3e82642130_1, local_t2p_l304_f7bf752b09_2, local_t2p_l305_b60955803d_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b944e8c7d5"
    if not _by_value:
        local_t2p_l302_10e8864d93_0 = local_t2p_l302_10e8864d93_0._value if not local_t2p_l302_10e8864d93_0._state else local_t2p_l302_10e8864d93_0.get()
        local_t2p_l303_3e82642130_1 = local_t2p_l303_3e82642130_1._value if not local_t2p_l303_3e82642130_1._state else local_t2p_l303_3e82642130_1.get()
        local_t2p_l305_b60955803d_3 = local_t2p_l305_b60955803d_3._value if not local_t2p_l305_b60955803d_3._state else local_t2p_l305_b60955803d_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_b944e8c7d5, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_b944e8c7d5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_b944e8c7d5 = True
    try:
        value_5 = local_t2p_l305_b60955803d_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l302_10e8864d93_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l303_3e82642130_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l305_b60955803d_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = fn____npm_cache_packages_e149b34141797f1bdf_18978d5f94(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_f4fbc640ff = False
def fn____npm_cache_packages_e149b34141797f1bdf_f4fbc640ff(state, local_t2p_l421_8683cd7679_0, local_t2p_l422_e0d8907585_1, local_t2p_l423_fc274b76e1_2, local_t2p_l424_7b20a309d4_3, local_t2p_l425_ecf64a3b95_4, local_t2p_l426_7af04a8f4d_5, local_t2p_l427_7597dba74e_6, local_t2p_l428_bb839307d8_7, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_f4fbc640ff"
    if not _by_value:
        local_t2p_l421_8683cd7679_0 = local_t2p_l421_8683cd7679_0._value if not local_t2p_l421_8683cd7679_0._state else local_t2p_l421_8683cd7679_0.get()
        local_t2p_l422_e0d8907585_1 = local_t2p_l422_e0d8907585_1._value if not local_t2p_l422_e0d8907585_1._state else local_t2p_l422_e0d8907585_1.get()
        local_t2p_l423_fc274b76e1_2 = local_t2p_l423_fc274b76e1_2._value if not local_t2p_l423_fc274b76e1_2._state else local_t2p_l423_fc274b76e1_2.get()
        local_t2p_l427_7597dba74e_6 = local_t2p_l427_7597dba74e_6._value if not local_t2p_l427_7597dba74e_6._state else local_t2p_l427_7597dba74e_6.get()
        local_t2p_l428_bb839307d8_7 = local_t2p_l428_bb839307d8_7._value if not local_t2p_l428_bb839307d8_7._state else local_t2p_l428_bb839307d8_7.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_f4fbc640ff, unit_232313f05355, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_704840b5a92e, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_f4fbc640ff:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.errors_9b5c07b2a9.functions import part_d as unit_704840b5a92e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_f4fbc640ff = True
    try:
        value_9 = local_t2p_l428_bb839307d8_7
        local_t2p_l429_566fb868c4_9 = value_9
        value_11 = local_t2p_l429_566fb868c4_9
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_13 = _storage._equal_e18b50ad06c684(value_11, value_12)
        if value_13:
            value_15 = _Vector([], 0)
            local_t2p_l430_688a88d892_15 = _Cell(value_15)
            value_17 = local_t2p_l430_688a88d892_15
            value_18 = value_17
            value_19 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_18, True)
            value_14 = value_19
        else:
            value_20 = local_t2p_l429_566fb868c4_9
            value_14 = value_20
        value_21 = value_14
        local_t2p_l431_a3c7a6ae7b_21 = value_21
        value_23 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "_a", True, True)
        local_t2p_l432_a407c87dff_23 = value_23
        value_25 = local_t2p_l432_a407c87dff_23
        value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_27 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_25, value_26, True)
        value_28 = local_t2p_l427_7597dba74e_6
        value_29 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_28, "issues", True)
        value_30 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_284206____aeeee07127(state, value_29, True)
        local_t2p_l433_9754cc4ce1_30 = value_30
        value_32 = local_t2p_l433_9754cc4ce1_30
        value_33 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_32, 0.0, True)
        local_t2p_l434_82ee72bd7a_33 = value_33
        value_35 = None
        try:
            try:
                while True:
                    value_37 = local_t2p_l434_82ee72bd7a_33
                    value_38 = value_37 >= 0.0
                    value_39 = value_38
                    if not value_39:
                        break
                    try:
                        def value_40():
                            nonlocal local_t2p_l421_8683cd7679_0, local_t2p_l422_e0d8907585_1, local_t2p_l423_fc274b76e1_2, local_t2p_l427_7597dba74e_6, local_t2p_l428_bb839307d8_7, local_t2p_l434_82ee72bd7a_33
                            value_41 = local_t2p_l433_9754cc4ce1_30
                            value_42 = local_t2p_l434_82ee72bd7a_33
                            value_43 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da(state, value_41, value_42, True)
                            local_t2p_l435_db9aa165d2_43 = value_43
                            local_t2p_l436_f9299e6a57_44 = True
                            value_46 = local_t2p_l436_f9299e6a57_44
                            if value_46:
                                value_47 = local_t2p_l435_db9aa165d2_43
                                value_48 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_47, "code", True)
                                value_49 = "invalid_union"
                                value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_49,))
                                value_51 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_48, value_50, True)
                                value_52 = value_51
                                value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_52,))
                                local_t2p_l437_889804e607_53 = value_53
                                value_55 = local_t2p_l437_889804e607_53
                                value_56 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_55, True)
                                if value_56:
                                    value_58 = local_t2p_l435_db9aa165d2_43
                                    value_59 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_58, "errors", True)
                                    value_60 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_59, "length", True)
                                    value_57 = value_60
                                else:
                                    value_61 = local_t2p_l437_889804e607_53
                                    value_57 = value_61
                                value_62 = value_57
                                value_63 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_62, True)
                                if value_63:
                                    local_t2p_l436_f9299e6a57_44 = False
                                    value_64 = local_t2p_l435_db9aa165d2_43
                                    value_65 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_64, "errors", True)
                                    local_t2p_l438_aa2616c465_65 = value_65
                                    value_67 = local_t2p_l438_aa2616c465_65
                                    value_68 = "map"
                                    value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_68,))
                                    value_70 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_67, value_69, True)
                                    local_t2p_l439_3c123da189_70 = value_70
                                    value_72 = local_t2p_l438_aa2616c465_65
                                    value_73 = local_t2p_l439_3c123da189_70
                                    value_74 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_72, value_73, True)
                                    local_t2p_l440_8d797c0d3a_74 = value_74
                                    value_76 = local_t2p_l440_8d797c0d3a_74
                                    value_77 = local_t2p_l438_aa2616c465_65
                                    value_78 = local_t2p_l439_3c123da189_70
                                    value_79 = local_t2p_l423_fc274b76e1_2
                                    value_80 = _Cell(value_79)
                                    value_81 = local_t2p_l431_a3c7a6ae7b_21
                                    value_82 = _Cell(value_81)
                                    value_83 = local_t2p_l435_db9aa165d2_43
                                    value_84 = _Cell(value_83)
                                    def value_85(capture0, capture1, capture2):
                                        def invoke(argument3, argument4, argument5, argument6):
                                            return unit_704840b5a92e.fn____npm_cache_packages_e149b34141797f1bdf_a5ec0fb55b(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                                        def clone():
                                            value_86 = capture0._value if not capture0._state else capture0.get()
                                            value_87 = _Cell(value_86)
                                            value_88 = capture1._value if not capture1._state else capture1.get()
                                            value_89 = _storage._copy_e18b50ad06c684(value_88, True)
                                            value_90 = _Cell(value_89)
                                            value_91 = capture2._value if not capture2._state else capture2.get()
                                            value_92 = _storage._copy_e18b50ad06c684(value_91, True)
                                            value_93 = _Cell(value_92)
                                            return value_85(value_87, value_90, value_93)
                                        return _Function(unit_704840b5a92e.fn____npm_cache_packages_e149b34141797f1bdf_a5ec0fb55b, invoke, clone, state._function_code(unit_704840b5a92e.fn____npm_cache_packages_e149b34141797f1bdf_a5ec0fb55b), (state, capture0, capture1, capture2,))
                                    value_94 = value_85(value_80, value_82, value_84)
                                    value_95 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "(issues) => processError({ issues }, [...path, ...issue.path])", False, True, value_94, True)
                                    value_96 = _Cell(value_95)
                                    value_97 = _Vector([value_96], 1)
                                    local_t2p_l441_8510a59661_97 = _Cell(value_97)
                                    value_99 = local_t2p_l441_8510a59661_97
                                    value_100 = value_99
                                    value_101 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_76, value_77, value_78, value_100, True)
                                    value_102 = value_101
                                else:
                                    pass
                            else:
                                pass
                            value_103 = local_t2p_l436_f9299e6a57_44
                            if value_103:
                                value_104 = local_t2p_l435_db9aa165d2_43
                                value_105 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_104, "code", True)
                                value_106 = "invalid_key"
                                value_107 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_106,))
                                value_108 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_105, value_107, True)
                                value_109 = value_108
                                value_110 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_109,))
                                value_111 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_110, True)
                                if value_111:
                                    local_t2p_l436_f9299e6a57_44 = False
                                    value_112 = local_t2p_l423_fc274b76e1_2
                                    value_113 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_112, True)
                                    value_114 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    value_115 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                                    local_t2p_l442_981916214f_115 = value_115
                                    value_117 = local_t2p_l442_981916214f_115
                                    value_118 = local_t2p_l435_db9aa165d2_43
                                    value_119 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_118, "issues", True)
                                    value_120 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_117, "issues", value_119, True)
                                    value_121 = local_t2p_l442_981916214f_115
                                    value_122 = value_121
                                    value_123 = _Cell(value_122)
                                    value_124 = _Vector([], 0)
                                    local_t2p_l443_7cdff1acde_124 = _Cell(value_124)
                                    value_126 = local_t2p_l443_7cdff1acde_124
                                    value_127 = local_t2p_l431_a3c7a6ae7b_21
                                    value_128 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsSpreadInto_290131____204991c9a2(state, value_126, value_127, True)
                                    value_129 = local_t2p_l443_7cdff1acde_124
                                    value_130 = local_t2p_l435_db9aa165d2_43
                                    value_131 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_130, "path", True)
                                    value_132 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsSpreadInto_290131____204991c9a2(state, value_129, value_131, True)
                                    value_133 = local_t2p_l443_7cdff1acde_124
                                    value_134 = value_133
                                    value_135 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_134, True)
                                    value_136 = _Cell(value_135)
                                    value_137 = _Vector([value_123, value_136], 2)
                                    local_t2p_l444_0c7325cf67_137 = _Cell(value_137)
                                    value_139 = local_t2p_l444_0c7325cf67_137
                                    value_140 = value_139
                                    value_141 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_113, value_114, value_140, "processError", True, True)
                                else:
                                    pass
                            else:
                                pass
                            value_142 = local_t2p_l436_f9299e6a57_44
                            if value_142:
                                value_143 = local_t2p_l435_db9aa165d2_43
                                value_144 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_143, "code", True)
                                value_145 = "invalid_element"
                                value_146 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_145,))
                                value_147 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_144, value_146, True)
                                value_148 = value_147
                                value_149 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_148,))
                                value_150 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_149, True)
                                if value_150:
                                    local_t2p_l436_f9299e6a57_44 = False
                                    value_151 = local_t2p_l423_fc274b76e1_2
                                    value_152 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_151, True)
                                    value_153 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    value_154 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                                    local_t2p_l445_8af2c7bced_154 = value_154
                                    value_156 = local_t2p_l445_8af2c7bced_154
                                    value_157 = local_t2p_l435_db9aa165d2_43
                                    value_158 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_157, "issues", True)
                                    value_159 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_156, "issues", value_158, True)
                                    value_160 = local_t2p_l445_8af2c7bced_154
                                    value_161 = value_160
                                    value_162 = _Cell(value_161)
                                    value_163 = _Vector([], 0)
                                    local_t2p_l446_a340583acc_163 = _Cell(value_163)
                                    value_165 = local_t2p_l446_a340583acc_163
                                    value_166 = local_t2p_l431_a3c7a6ae7b_21
                                    value_167 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsSpreadInto_290131____204991c9a2(state, value_165, value_166, True)
                                    value_168 = local_t2p_l446_a340583acc_163
                                    value_169 = local_t2p_l435_db9aa165d2_43
                                    value_170 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_169, "path", True)
                                    value_171 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsSpreadInto_290131____204991c9a2(state, value_168, value_170, True)
                                    value_172 = local_t2p_l446_a340583acc_163
                                    value_173 = value_172
                                    value_174 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_173, True)
                                    value_175 = _Cell(value_174)
                                    value_176 = _Vector([value_162, value_175], 2)
                                    local_t2p_l447_55e12650b7_176 = _Cell(value_176)
                                    value_178 = local_t2p_l447_55e12650b7_176
                                    value_179 = value_178
                                    value_180 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_152, value_153, value_179, "processError", True, True)
                                else:
                                    pass
                            else:
                                pass
                            value_181 = local_t2p_l436_f9299e6a57_44
                            if value_181:
                                value_182 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "fullpath", False, True)
                                local_t2p_l448_5962b1b3fa_182 = value_182
                                value_184 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "curr", True, True)
                                local_t2p_l449_a4336b834a_184 = value_184
                                value_186 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "i", True, True)
                                local_t2p_l450_ac16e4845a_186 = value_186
                                value_188 = local_t2p_l448_5962b1b3fa_182
                                value_189 = _Vector([], 0)
                                local_t2p_l451_be64301109_189 = _Cell(value_189)
                                value_191 = local_t2p_l451_be64301109_189
                                value_192 = local_t2p_l431_a3c7a6ae7b_21
                                value_193 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsSpreadInto_290131____204991c9a2(state, value_191, value_192, True)
                                value_194 = local_t2p_l451_be64301109_189
                                value_195 = local_t2p_l435_db9aa165d2_43
                                value_196 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_195, "path", True)
                                value_197 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsSpreadInto_290131____204991c9a2(state, value_194, value_196, True)
                                value_198 = local_t2p_l451_be64301109_189
                                value_199 = value_198
                                value_200 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_199, True)
                                value_201 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_188, value_200, True)
                                value_202 = local_t2p_l448_5962b1b3fa_182
                                value_203 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_202, True)
                                value_204 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_203, "length", True)
                                value_205 = 0.0
                                value_206 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_205,))
                                value_207 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_204, value_206, True)
                                value_208 = value_207
                                value_209 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_208,))
                                value_210 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_209, True)
                                if value_210:
                                    value_211 = local_t2p_l422_e0d8907585_1
                                    value_212 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_211, True)
                                    value_213 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_212, "errors", True)
                                    local_t2p_l452_bb5b1c697e_213 = value_213
                                    value_215 = local_t2p_l452_bb5b1c697e_213
                                    value_216 = "push"
                                    value_217 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_216,))
                                    value_218 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_215, value_217, True)
                                    local_t2p_l453_89415d9cf4_218 = value_218
                                    value_220 = local_t2p_l452_bb5b1c697e_213
                                    value_221 = local_t2p_l453_89415d9cf4_218
                                    value_222 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_220, value_221, True)
                                    local_t2p_l454_5c168e2a85_222 = value_222
                                    value_224 = local_t2p_l454_5c168e2a85_222
                                    value_225 = local_t2p_l452_bb5b1c697e_213
                                    value_226 = local_t2p_l453_89415d9cf4_218
                                    value_227 = local_t2p_l421_8683cd7679_0
                                    value_228 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    def value_229():
                                        nonlocal local_t2p_l421_8683cd7679_0, local_t2p_l422_e0d8907585_1, local_t2p_l423_fc274b76e1_2, local_t2p_l427_7597dba74e_6, local_t2p_l428_bb839307d8_7, local_t2p_l434_82ee72bd7a_33, local_t2p_l436_f9299e6a57_44
                                        value_230 = local_t2p_l435_db9aa165d2_43
                                        value_231 = _Cell(value_230)
                                        value_232 = _Vector([value_231], 1)
                                        local_t2p_l455_0676711305_232 = _Cell(value_232)
                                        value_234 = local_t2p_l455_0676711305_232
                                        value_235 = value_234
                                        return value_235
                                    value_236 = value_229()
                                    value_237 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_227, value_228, value_236, "mapper", True, True)
                                    value_238 = _Cell(value_237)
                                    value_239 = _Vector([value_238], 1)
                                    local_t2p_l456_b9221b7e47_239 = _Cell(value_239)
                                    value_241 = local_t2p_l456_b9221b7e47_239
                                    value_242 = value_241
                                    value_243 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_224, value_225, value_226, value_242, True)
                                    value_244 = value_243
                                    raise _Continue()
                                else:
                                    pass
                                value_245 = local_t2p_l449_a4336b834a_184
                                value_246 = local_t2p_l422_e0d8907585_1
                                value_247 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_246, True)
                                value_248 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_245, value_247, True)
                                value_249 = local_t2p_l450_ac16e4845a_186
                                value_250 = 0.0
                                value_251 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_250,))
                                value_252 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_249, value_251, True)
                                while True:
                                    value_253 = local_t2p_l450_ac16e4845a_186
                                    value_254 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_253, True)
                                    value_255 = local_t2p_l448_5962b1b3fa_182
                                    value_256 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_255, True)
                                    value_257 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_256, "length", True)
                                    value_258 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_254, value_257, "Lt", True)
                                    value_259 = value_258
                                    value_260 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_259,))
                                    value_261 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_260, True)
                                    value_262 = value_261
                                    if not value_262:
                                        break
                                    try:
                                        value_263 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "el", False, True)
                                        local_t2p_l457_5c93c63624_263 = value_263
                                        value_265 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "terminal", False, True)
                                        local_t2p_l458_738c2d6f83_265 = value_265
                                        value_267 = local_t2p_l457_5c93c63624_263
                                        value_268 = local_t2p_l448_5962b1b3fa_182
                                        value_269 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_268, True)
                                        value_270 = local_t2p_l450_ac16e4845a_186
                                        value_271 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_270, True)
                                        value_272 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_269, value_271, True)
                                        value_273 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_267, value_272, True)
                                        value_274 = local_t2p_l458_738c2d6f83_265
                                        value_275 = local_t2p_l450_ac16e4845a_186
                                        value_276 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_275, True)
                                        value_277 = local_t2p_l448_5962b1b3fa_182
                                        value_278 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_277, True)
                                        value_279 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_278, "length", True)
                                        value_280 = 1.0
                                        value_281 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_280,))
                                        value_282 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSubtract_370274____164f16eac9(state, value_279, value_281, True)
                                        value_283 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_276, value_282, True)
                                        value_284 = value_283
                                        value_285 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_284,))
                                        value_286 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_274, value_285, True)
                                        value_287 = local_t2p_l457_5c93c63624_263
                                        value_288 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_287, True)
                                        value_289 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_288, True)
                                        value_290 = value_289
                                        value_291 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_290,))
                                        value_292 = "string"
                                        value_293 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_292,))
                                        value_294 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_291, value_293, True)
                                        value_295 = value_294
                                        value_296 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_295,))
                                        value_297 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_296, True)
                                        if value_297:
                                            def value_298():
                                                nonlocal local_t2p_l421_8683cd7679_0, local_t2p_l422_e0d8907585_1, local_t2p_l423_fc274b76e1_2, local_t2p_l427_7597dba74e_6, local_t2p_l428_bb839307d8_7, local_t2p_l434_82ee72bd7a_33, local_t2p_l436_f9299e6a57_44
                                                value_299 = local_t2p_l449_a4336b834a_184
                                                value_300 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_299, True)
                                                value_301 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_300, "properties", True)
                                                local_t2p_l459_f025a8fe43_301 = value_301
                                                value_303 = local_t2p_l459_f025a8fe43_301
                                                value_304 = value_303.tag
                                                value_305 = value_304 == 0
                                                value_306 = value_305
                                                if not value_305:
                                                    value_307 = local_t2p_l459_f025a8fe43_301
                                                    value_308 = value_307.tag
                                                    value_309 = value_308 == 1
                                                    value_306 = value_309
                                                if value_306:
                                                    value_311 = local_t2p_l449_a4336b834a_184
                                                    value_312 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_311, True)
                                                    local_t2p_l460_9b507ad7c4_312 = value_312
                                                    value_314 = "properties"
                                                    value_315 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_314,))
                                                    local_t2p_l461_2459c399db_315 = value_315
                                                    value_317 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                                                    local_t2p_l462_8dbc4a143e_317 = value_317
                                                    value_319 = local_t2p_l462_8dbc4a143e_317
                                                    value_320 = value_319
                                                    local_t2p_l463_04970c883d_320 = value_320
                                                    value_322 = local_t2p_l460_9b507ad7c4_312
                                                    value_323 = local_t2p_l461_2459c399db_315
                                                    value_324 = local_t2p_l463_04970c883d_320
                                                    value_325 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_322, value_323, value_324, True, True)
                                                    value_326 = local_t2p_l463_04970c883d_320
                                                    value_327 = value_326
                                                    value_328 = value_327
                                                    value_310 = value_328
                                                else:
                                                    value_329 = local_t2p_l459_f025a8fe43_301
                                                    value_310 = value_329
                                                value_330 = value_310
                                                value_331 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
                                                value_332 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_331, "prototype", True)
                                                value_333 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_332, "hasOwnProperty", True)
                                                local_t2p_l464_06b95a23fa_333 = value_333
                                                value_335 = local_t2p_l464_06b95a23fa_333
                                                value_336 = "call"
                                                value_337 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_336,))
                                                value_338 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_335, value_337, True)
                                                local_t2p_l465_674f3ec0aa_338 = value_338
                                                value_340 = local_t2p_l464_06b95a23fa_333
                                                value_341 = local_t2p_l465_674f3ec0aa_338
                                                value_342 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_340, value_341, True)
                                                local_t2p_l466_b2a921a891_342 = value_342
                                                value_344 = local_t2p_l466_b2a921a891_342
                                                value_345 = local_t2p_l464_06b95a23fa_333
                                                value_346 = local_t2p_l465_674f3ec0aa_338
                                                value_347 = local_t2p_l449_a4336b834a_184
                                                value_348 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_347, True)
                                                value_349 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_348, "properties", True)
                                                value_350 = _Cell(value_349)
                                                value_351 = local_t2p_l457_5c93c63624_263
                                                value_352 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_351, True)
                                                value_353 = _Cell(value_352)
                                                value_354 = _Vector([value_350, value_353], 2)
                                                local_t2p_l467_77efe3b9a4_354 = _Cell(value_354)
                                                value_356 = local_t2p_l467_77efe3b9a4_354
                                                value_357 = value_356
                                                value_358 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_344, value_345, value_346, value_357, True)
                                                value_359 = value_358
                                                value_360 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_359, True)
                                                value_361 = not (value_360)
                                                value_362 = value_361
                                                value_363 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_362,))
                                                value_364 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_363, True)
                                                if value_364:
                                                    value_365 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
                                                    local_t2p_l468_2160f67ed6_365 = value_365
                                                    value_367 = local_t2p_l468_2160f67ed6_365
                                                    value_368 = "defineProperty"
                                                    value_369 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_368,))
                                                    value_370 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_367, value_369, True)
                                                    local_t2p_l469_aa49a37ac2_370 = value_370
                                                    value_372 = local_t2p_l468_2160f67ed6_365
                                                    value_373 = local_t2p_l469_aa49a37ac2_370
                                                    value_374 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_372, value_373, True)
                                                    local_t2p_l470_0dc2b312c2_374 = value_374
                                                    value_376 = local_t2p_l470_0dc2b312c2_374
                                                    value_377 = local_t2p_l468_2160f67ed6_365
                                                    value_378 = local_t2p_l469_aa49a37ac2_370
                                                    value_379 = local_t2p_l449_a4336b834a_184
                                                    value_380 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_379, True)
                                                    value_381 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_380, "properties", True)
                                                    value_382 = _Cell(value_381)
                                                    value_383 = local_t2p_l457_5c93c63624_263
                                                    value_384 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_383, True)
                                                    value_385 = _Cell(value_384)
                                                    value_386 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                                                    local_t2p_l471_c83676c4ec_386 = value_386
                                                    value_388 = local_t2p_l471_c83676c4ec_386
                                                    value_389 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                                                    local_t2p_l472_0e053d156a_389 = value_389
                                                    value_391 = local_t2p_l472_0e053d156a_389
                                                    def value_392():
                                                        nonlocal local_t2p_l421_8683cd7679_0, local_t2p_l422_e0d8907585_1, local_t2p_l423_fc274b76e1_2, local_t2p_l427_7597dba74e_6, local_t2p_l428_bb839307d8_7, local_t2p_l434_82ee72bd7a_33, local_t2p_l436_f9299e6a57_44
                                                        value_393 = _Vector([], 0)
                                                        local_t2p_l473_c953517ffb_393 = _Cell(value_393)
                                                        value_395 = local_t2p_l473_c953517ffb_393
                                                        value_396 = value_395
                                                        return value_396
                                                    value_397 = value_392()
                                                    value_398 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_397, True)
                                                    value_399 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_391, "errors", value_398, True)
                                                    value_400 = local_t2p_l472_0e053d156a_389
                                                    value_401 = value_400
                                                    value_402 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_388, "value", value_401, True)
                                                    value_403 = local_t2p_l471_c83676c4ec_386
                                                    value_404 = True
                                                    value_405 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_404,))
                                                    value_406 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_403, "enumerable", value_405, True)
                                                    value_407 = local_t2p_l471_c83676c4ec_386
                                                    value_408 = True
                                                    value_409 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_408,))
                                                    value_410 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_407, "writable", value_409, True)
                                                    value_411 = local_t2p_l471_c83676c4ec_386
                                                    value_412 = True
                                                    value_413 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_412,))
                                                    value_414 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_411, "configurable", value_413, True)
                                                    value_415 = local_t2p_l471_c83676c4ec_386
                                                    value_416 = value_415
                                                    value_417 = _Cell(value_416)
                                                    value_418 = _Vector([value_382, value_385, value_417], 3)
                                                    local_t2p_l474_1c07885d0b_418 = _Cell(value_418)
                                                    value_420 = local_t2p_l474_1c07885d0b_418
                                                    value_421 = value_420
                                                    value_422 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_376, value_377, value_378, value_421, True)
                                                    value_423 = value_422
                                                else:
                                                    pass
                                                value_424 = local_t2p_l449_a4336b834a_184
                                                value_425 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_424, True)
                                                value_426 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_425, "properties", True)
                                                value_427 = local_t2p_l457_5c93c63624_263
                                                value_428 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_427, True)
                                                value_429 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_426, value_428, True)
                                                local_t2p_l475_7e914a0058_429 = value_429
                                                value_431 = local_t2p_l449_a4336b834a_184
                                                value_432 = local_t2p_l475_7e914a0058_429
                                                value_433 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_431, value_432, True)
                                                value_434 = local_t2p_l475_7e914a0058_429
                                                value_435 = value_434
                                                value_436 = value_435
                                            value_298()
                                        else:
                                            def value_437():
                                                nonlocal local_t2p_l421_8683cd7679_0, local_t2p_l422_e0d8907585_1, local_t2p_l423_fc274b76e1_2, local_t2p_l427_7597dba74e_6, local_t2p_l428_bb839307d8_7, local_t2p_l434_82ee72bd7a_33, local_t2p_l436_f9299e6a57_44
                                                value_438 = local_t2p_l449_a4336b834a_184
                                                value_439 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_438, True)
                                                value_440 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_439, "items", True)
                                                local_t2p_l476_ffeb3cef7b_440 = value_440
                                                value_442 = local_t2p_l476_ffeb3cef7b_440
                                                value_443 = value_442.tag
                                                value_444 = value_443 == 0
                                                value_445 = value_444
                                                if not value_444:
                                                    value_446 = local_t2p_l476_ffeb3cef7b_440
                                                    value_447 = value_446.tag
                                                    value_448 = value_447 == 1
                                                    value_445 = value_448
                                                if value_445:
                                                    value_450 = local_t2p_l449_a4336b834a_184
                                                    value_451 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_450, True)
                                                    local_t2p_l477_c38470c0d3_451 = value_451
                                                    value_453 = "items"
                                                    value_454 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_453,))
                                                    local_t2p_l478_ae37251f97_454 = value_454
                                                    value_456 = _Vector([], 0)
                                                    local_t2p_l479_05409d6a8c_456 = _Cell(value_456)
                                                    value_458 = local_t2p_l479_05409d6a8c_456
                                                    value_459 = value_458
                                                    value_460 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_459, True)
                                                    local_t2p_l480_3616a0eccc_460 = value_460
                                                    value_462 = local_t2p_l477_c38470c0d3_451
                                                    value_463 = local_t2p_l478_ae37251f97_454
                                                    value_464 = local_t2p_l480_3616a0eccc_460
                                                    value_465 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_462, value_463, value_464, True, True)
                                                    value_466 = local_t2p_l480_3616a0eccc_460
                                                    value_467 = value_466
                                                    value_468 = value_467
                                                    value_449 = value_468
                                                else:
                                                    value_469 = local_t2p_l476_ffeb3cef7b_440
                                                    value_449 = value_469
                                                value_470 = value_449
                                                value_471 = local_t2p_l449_a4336b834a_184
                                                value_472 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_471, True)
                                                value_473 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_472, "items", True)
                                                local_t2p_l481_b96326ab50_473 = value_473
                                                value_475 = local_t2p_l432_a407c87dff_23
                                                value_476 = local_t2p_l481_b96326ab50_473
                                                value_477 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_475, value_476, True)
                                                value_478 = local_t2p_l481_b96326ab50_473
                                                value_479 = value_478
                                                value_480 = value_479
                                                value_481 = local_t2p_l457_5c93c63624_263
                                                value_482 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_481, True)
                                                value_483 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_480, value_482, True)
                                                local_t2p_l482_951451dd01_483 = value_483
                                                value_485 = local_t2p_l482_951451dd01_483
                                                value_486 = value_485.tag
                                                value_487 = value_486 == 0
                                                value_488 = value_487
                                                if not value_487:
                                                    value_489 = local_t2p_l482_951451dd01_483
                                                    value_490 = value_489.tag
                                                    value_491 = value_490 == 1
                                                    value_488 = value_491
                                                if value_488:
                                                    value_493 = local_t2p_l432_a407c87dff_23
                                                    value_494 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_493, True)
                                                    local_t2p_l483_22f2ebc3d5_494 = value_494
                                                    value_496 = local_t2p_l457_5c93c63624_263
                                                    value_497 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_496, True)
                                                    local_t2p_l484_6f79ce13b2_497 = value_497
                                                    value_499 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                                                    local_t2p_l485_5c45851d91_499 = value_499
                                                    value_501 = local_t2p_l485_5c45851d91_499
                                                    value_502 = _Vector([], 0)
                                                    local_t2p_l486_cac44bebe9_502 = _Cell(value_502)
                                                    value_504 = local_t2p_l486_cac44bebe9_502
                                                    value_505 = value_504
                                                    value_506 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_505, True)
                                                    value_507 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_501, "errors", value_506, True)
                                                    value_508 = local_t2p_l485_5c45851d91_499
                                                    value_509 = value_508
                                                    local_t2p_l487_b0a398fc1c_509 = value_509
                                                    value_511 = local_t2p_l483_22f2ebc3d5_494
                                                    value_512 = local_t2p_l484_6f79ce13b2_497
                                                    value_513 = local_t2p_l487_b0a398fc1c_509
                                                    value_514 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_511, value_512, value_513, True, True)
                                                    value_515 = local_t2p_l487_b0a398fc1c_509
                                                    value_516 = value_515
                                                    value_517 = value_516
                                                    value_492 = value_517
                                                else:
                                                    value_518 = local_t2p_l482_951451dd01_483
                                                    value_492 = value_518
                                                value_519 = value_492
                                                value_520 = local_t2p_l449_a4336b834a_184
                                                value_521 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_520, True)
                                                value_522 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_521, "items", True)
                                                value_523 = local_t2p_l457_5c93c63624_263
                                                value_524 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_523, True)
                                                value_525 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_522, value_524, True)
                                                local_t2p_l488_78b76163f2_525 = value_525
                                                value_527 = local_t2p_l449_a4336b834a_184
                                                value_528 = local_t2p_l488_78b76163f2_525
                                                value_529 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_527, value_528, True)
                                                value_530 = local_t2p_l488_78b76163f2_525
                                                value_531 = value_530
                                                value_532 = value_531
                                            value_437()
                                        value_533 = local_t2p_l458_738c2d6f83_265
                                        value_534 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_533, True)
                                        value_535 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_534, True)
                                        if value_535:
                                            def value_536():
                                                nonlocal local_t2p_l421_8683cd7679_0, local_t2p_l422_e0d8907585_1, local_t2p_l423_fc274b76e1_2, local_t2p_l427_7597dba74e_6, local_t2p_l428_bb839307d8_7, local_t2p_l434_82ee72bd7a_33, local_t2p_l436_f9299e6a57_44
                                                value_537 = local_t2p_l449_a4336b834a_184
                                                value_538 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_537, True)
                                                value_539 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_538, "errors", True)
                                                local_t2p_l489_42336b02b8_539 = value_539
                                                value_541 = local_t2p_l489_42336b02b8_539
                                                value_542 = "push"
                                                value_543 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_542,))
                                                value_544 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_541, value_543, True)
                                                local_t2p_l490_58e23165ad_544 = value_544
                                                value_546 = local_t2p_l489_42336b02b8_539
                                                value_547 = local_t2p_l490_58e23165ad_544
                                                value_548 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_546, value_547, True)
                                                local_t2p_l491_126243e8fb_548 = value_548
                                                value_550 = local_t2p_l491_126243e8fb_548
                                                value_551 = local_t2p_l489_42336b02b8_539
                                                value_552 = local_t2p_l490_58e23165ad_544
                                                value_553 = local_t2p_l421_8683cd7679_0
                                                value_554 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                value_555 = local_t2p_l435_db9aa165d2_43
                                                value_556 = _Cell(value_555)
                                                value_557 = _Vector([value_556], 1)
                                                local_t2p_l492_e3178678e3_557 = _Cell(value_557)
                                                value_559 = local_t2p_l492_e3178678e3_557
                                                value_560 = value_559
                                                value_561 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_553, value_554, value_560, "mapper", True, True)
                                                value_562 = _Cell(value_561)
                                                value_563 = _Vector([value_562], 1)
                                                local_t2p_l493_fa8f39ed4f_563 = _Cell(value_563)
                                                value_565 = local_t2p_l493_fa8f39ed4f_563
                                                value_566 = value_565
                                                value_567 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_550, value_551, value_552, value_566, True)
                                                value_568 = value_567
                                            value_536()
                                        else:
                                            pass
                                        def value_569():
                                            nonlocal local_t2p_l421_8683cd7679_0, local_t2p_l422_e0d8907585_1, local_t2p_l423_fc274b76e1_2, local_t2p_l427_7597dba74e_6, local_t2p_l428_bb839307d8_7, local_t2p_l434_82ee72bd7a_33, local_t2p_l436_f9299e6a57_44
                                            value_570 = local_t2p_l450_ac16e4845a_186
                                            value_571 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_570, "i", True)
                                            value_572 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsToNumeric_156369____e775d3e885(state, value_571, True)
                                            local_t2p_l494_ab787e6efb_572 = value_572
                                            value_574 = local_t2p_l494_ab787e6efb_572
                                            value_575 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumericStep_157564____6ce8b6abcb(state, value_574, 1.0, True)
                                            local_t2p_l495_67f356c5ec_575 = value_575
                                            value_577 = local_t2p_l450_ac16e4845a_186
                                            value_578 = local_t2p_l495_67f356c5ec_575
                                            value_579 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_577, value_578, True)
                                            value_580 = local_t2p_l494_ab787e6efb_572
                                            value_581 = value_580
                                            return value_581
                                        value_582 = value_569()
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
                        value_40()
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        def value_583():
                            nonlocal local_t2p_l421_8683cd7679_0, local_t2p_l422_e0d8907585_1, local_t2p_l423_fc274b76e1_2, local_t2p_l427_7597dba74e_6, local_t2p_l428_bb839307d8_7, local_t2p_l434_82ee72bd7a_33
                            value_584 = local_t2p_l433_9754cc4ce1_30
                            value_585 = local_t2p_l434_82ee72bd7a_33
                            value_586 = value_585 + 1.0
                            value_587 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_584, value_586, True)
                            local_t2p_l434_82ee72bd7a_33 = value_587
                        value_583()
                    except _Continue:
                        continue
                    except _Break:
                        break
            except _Thrown as value_36:
                if value_36.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l496_5b2a6fdfe1_587 = _Cell(value_36.value)
                    value_589 = None
                    try:
                        try:
                            def value_591():
                                nonlocal local_t2p_l421_8683cd7679_0, local_t2p_l422_e0d8907585_1, local_t2p_l423_fc274b76e1_2, local_t2p_l427_7597dba74e_6, local_t2p_l428_bb839307d8_7, local_t2p_l434_82ee72bd7a_33
                                value_592 = local_t2p_l433_9754cc4ce1_30
                                value_593 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_592, True)
                            value_591()
                        except _Thrown as value_590:
                            if value_590.type_key == "_exception_e18b50ad06c684":
                                local_t2p_l497_ae6655a79d_593 = _Cell(value_590.value)
                            else:
                                raise
                    except BaseException as value_590:
                        value_589 = value_590
                    if not isinstance(value_589, (_Exit, _Abort)):
                        try:
                            with _Unwinding(state, value_589):
                                pass
                        except BaseException as value_590:
                            value_589 = value_590
                    if value_589 is not None:
                        raise value_589
                    value_595 = local_t2p_l496_5b2a6fdfe1_587._value if not local_t2p_l496_5b2a6fdfe1_587._state else local_t2p_l496_5b2a6fdfe1_587.get()
                    raise _Thrown("_exception_e18b50ad06c684", value_595, True)
                else:
                    raise
        except BaseException as value_36:
            value_35 = value_36
        if not isinstance(value_35, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_35):
                    value_596 = local_t2p_l433_9754cc4ce1_30
                    value_597 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_596, True)
            except BaseException as value_36:
                value_35 = value_36
        if value_35 is not None:
            raise value_35
        value_598 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_598)
        return None
    except _Return as returned:
        return returned.value
