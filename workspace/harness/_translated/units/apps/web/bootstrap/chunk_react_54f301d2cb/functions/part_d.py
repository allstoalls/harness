# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_chunk_react_mjs_t2p_fn_2938____e5937fdc0a = False
def fn_chunk_react_mjs_t2p_fn_2938____e5937fdc0a(state, local_t2p_l99_92f082e013_0, local_t2p_l100_b145b592de_1, local_t2p_l101_11840e347f_2, local_t2p_l102_cfdbf1cea5_3, local_t2p_l103_c6600a5705_4, local_t2p_l104_7e36effbcb_5, local_t2p_l105_94afa48e74_6, local_t2p_l106_ce297db04e_7, _by_value=False):
    "Generated function: fn_chunk_react_mjs_t2p_fn_2938____e5937fdc0a"
    if not _by_value:
        local_t2p_l99_92f082e013_0 = local_t2p_l99_92f082e013_0._value if not local_t2p_l99_92f082e013_0._state else local_t2p_l99_92f082e013_0.get()
        local_t2p_l104_7e36effbcb_5 = local_t2p_l104_7e36effbcb_5._value if not local_t2p_l104_7e36effbcb_5._state else local_t2p_l104_7e36effbcb_5.get()
        local_t2p_l105_94afa48e74_6 = local_t2p_l105_94afa48e74_6._value if not local_t2p_l105_94afa48e74_6._state else local_t2p_l105_94afa48e74_6.get()
        local_t2p_l106_ce297db04e_7 = local_t2p_l106_ce297db04e_7._value if not local_t2p_l106_ce297db04e_7._state else local_t2p_l106_ce297db04e_7.get()
    global _linked_fn_chunk_react_mjs_t2p_fn_2938____e5937fdc0a, unit_232313f05355, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_chunk_react_mjs_t2p_fn_2938____e5937fdc0a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_chunk_react_mjs_t2p_fn_2938____e5937fdc0a = True
    try:
        value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "refProp", True, True)
        local_t2p_l107_4e12ac27c8_9 = value_9
        value_11 = local_t2p_l107_4e12ac27c8_9
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_11, value_12, True)
        value_14 = local_t2p_l107_4e12ac27c8_9
        value_15 = local_t2p_l106_ce297db04e_7
        value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_15, "ref", True)
        value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_14, value_16, True)
        value_18 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l108_d9cd7b3475_18 = value_18
        value_20 = local_t2p_l108_d9cd7b3475_18
        value_21 = local_t2p_l99_92f082e013_0
        value_22 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_21, True)
        value_23 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_20, "$$typeof", value_22, True)
        value_24 = local_t2p_l108_d9cd7b3475_18
        value_25 = local_t2p_l104_7e36effbcb_5
        value_26 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_24, "type", value_25, True)
        value_27 = local_t2p_l108_d9cd7b3475_18
        value_28 = local_t2p_l105_94afa48e74_6
        value_29 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_27, "key", value_28, True)
        value_30 = local_t2p_l108_d9cd7b3475_18
        value_31 = 0.0
        value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_31,))
        value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_34 = value_33
        value_35 = local_t2p_l107_4e12ac27c8_9
        value_36 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_35, True)
        value_37 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_34, value_36, True)
        value_38 = not (value_37)
        value_39 = value_38
        value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_39,))
        value_41 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_40, True)
        if value_41:
            value_43 = local_t2p_l107_4e12ac27c8_9
            value_44 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_43, True)
            value_42 = value_44
        else:
            value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
            value_42 = value_45
        value_46 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_30, "ref", value_42, True)
        value_47 = local_t2p_l108_d9cd7b3475_18
        value_48 = local_t2p_l106_ce297db04e_7
        value_49 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_47, "props", value_48, True)
        value_50 = local_t2p_l108_d9cd7b3475_18
        value_51 = value_50
        return value_51
        value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_52
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_mjs_t2p_call_2938____bd17c31d12 = False
def fn_chunk_react_mjs_t2p_call_2938____bd17c31d12(state, local_t2p_l109_9cb708f1bd_0, local_t2p_l110_ea352cdc7a_1, local_t2p_l111_90fcc95819_2, local_t2p_l112_d2555c70f0_3, local_t2p_l113_2af19f2002_4, _by_value=False):
    "Generated function: fn_chunk_react_mjs_t2p_call_2938____bd17c31d12"
    if not _by_value:
        local_t2p_l109_9cb708f1bd_0 = local_t2p_l109_9cb708f1bd_0._value if not local_t2p_l109_9cb708f1bd_0._state else local_t2p_l109_9cb708f1bd_0.get()
        local_t2p_l110_ea352cdc7a_1 = local_t2p_l110_ea352cdc7a_1._value if not local_t2p_l110_ea352cdc7a_1._state else local_t2p_l110_ea352cdc7a_1.get()
        local_t2p_l111_90fcc95819_2 = local_t2p_l111_90fcc95819_2._value if not local_t2p_l111_90fcc95819_2._state else local_t2p_l111_90fcc95819_2.get()
        local_t2p_l112_d2555c70f0_3 = local_t2p_l112_d2555c70f0_3._value if not local_t2p_l112_d2555c70f0_3._state else local_t2p_l112_d2555c70f0_3.get()
        local_t2p_l113_2af19f2002_4 = local_t2p_l113_2af19f2002_4._value if not local_t2p_l113_2af19f2002_4._state else local_t2p_l113_2af19f2002_4.get()
    global _linked_fn_chunk_react_mjs_t2p_call_2938____bd17c31d12, unit_51fda80c043a
    if not _linked_fn_chunk_react_mjs_t2p_call_2938____bd17c31d12:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_chunk_react_mjs_t2p_call_2938____bd17c31d12 = True
    try:
        value_6 = local_t2p_l109_9cb708f1bd_0
        value_7 = local_t2p_l113_2af19f2002_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l110_ea352cdc7a_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l111_90fcc95819_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l112_d2555c70f0_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l113_2af19f2002_4
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 0.0, True)
        value_17 = local_t2p_l113_2af19f2002_4
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 1.0, True)
        value_19 = local_t2p_l113_2af19f2002_4
        value_20 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_19, 2.0, True)
        value_21 = fn_chunk_react_mjs_t2p_fn_2938____e5937fdc0a(state, value_6, value_8, value_10, value_12, value_14, value_16, value_18, value_20, True)
        return value_21
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_mjs_t2p_fn_6628____c9aa95947b = False
def fn_chunk_react_mjs_t2p_fn_6628____c9aa95947b(state, local_t2p_l420_2323411c5e_0, local_t2p_l421_8683cd7679_1, local_t2p_l422_e0d8907585_2, local_t2p_l423_fc274b76e1_3, local_t2p_l424_7b20a309d4_4, local_t2p_l425_ecf64a3b95_5, local_t2p_l426_7af04a8f4d_6, _by_value=False):
    "Generated function: fn_chunk_react_mjs_t2p_fn_6628____c9aa95947b"
    if not _by_value:
        local_t2p_l420_2323411c5e_0 = local_t2p_l420_2323411c5e_0._value if not local_t2p_l420_2323411c5e_0._state else local_t2p_l420_2323411c5e_0.get()
        local_t2p_l421_8683cd7679_1 = local_t2p_l421_8683cd7679_1._value if not local_t2p_l421_8683cd7679_1._state else local_t2p_l421_8683cd7679_1.get()
        local_t2p_l426_7af04a8f4d_6 = local_t2p_l426_7af04a8f4d_6._value if not local_t2p_l426_7af04a8f4d_6._state else local_t2p_l426_7af04a8f4d_6.get()
    global _linked_fn_chunk_react_mjs_t2p_fn_6628____c9aa95947b, unit_4d89f1d7a209, unit_a28d0c353178, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_chunk_react_mjs_t2p_fn_6628____c9aa95947b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_chunk_react_mjs_t2p_fn_6628____c9aa95947b = True
    try:
        value_8 = 0.0
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_8,))
        value_10 = local_t2p_l420_2323411c5e_0
        value_11 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_10, "_status", True)
        value_12 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_9, value_11, True)
        value_13 = value_12
        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_13,))
        local_t2p_l427_7597dba74e_14 = value_14
        value_16 = local_t2p_l427_7597dba74e_14
        value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_16, True)
        if value_17:
            value_19 = local_t2p_l427_7597dba74e_14
            value_18 = value_19
        else:
            value_20 = 1.0
            value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_20,))
            value_22 = unit_de618a50001c.fn_t2p_rt_core_ts_jsNegate_157033____b480cfc7b5(state, value_21, True)
            value_23 = local_t2p_l420_2323411c5e_0
            value_24 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_23, "_status", True)
            value_25 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_22, value_24, True)
            value_26 = value_25
            value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_26,))
            value_18 = value_27
        value_28 = value_18
        value_29 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_28, True)
        if value_29:
            value_30 = local_t2p_l420_2323411c5e_0
            local_t2p_l428_bb839307d8_30 = value_30
            value_32 = "_status"
            value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_32,))
            local_t2p_l429_566fb868c4_33 = value_33
            value_35 = 1.0
            value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_35,))
            local_t2p_l430_688a88d892_36 = value_36
            value_38 = local_t2p_l428_bb839307d8_30
            value_39 = local_t2p_l429_566fb868c4_33
            value_40 = local_t2p_l430_688a88d892_36
            value_41 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_38, value_39, value_40, True, True)
            value_42 = local_t2p_l430_688a88d892_36
            value_43 = value_42
            value_44 = value_43
            value_45 = local_t2p_l420_2323411c5e_0
            local_t2p_l431_a3c7a6ae7b_45 = value_45
            value_47 = "_result"
            value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_47,))
            local_t2p_l432_a407c87dff_48 = value_48
            value_50 = local_t2p_l426_7af04a8f4d_6
            local_t2p_l433_9754cc4ce1_50 = value_50
            value_52 = local_t2p_l431_a3c7a6ae7b_45
            value_53 = local_t2p_l432_a407c87dff_48
            value_54 = local_t2p_l433_9754cc4ce1_50
            value_55 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_52, value_53, value_54, True, True)
            value_56 = local_t2p_l433_9754cc4ce1_50
            value_57 = value_56
            value_58 = value_57
            value_59 = 0.0
            value_60 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_59,))
            value_61 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_62 = value_61
            value_63 = local_t2p_l421_8683cd7679_1
            value_64 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_63, True)
            value_65 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_64, "status", True)
            value_66 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_62, value_65, True)
            value_67 = value_66
            value_68 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_67,))
            local_t2p_l434_82ee72bd7a_68 = value_68
            value_70 = local_t2p_l434_82ee72bd7a_68
            value_71 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_70, True)
            if value_71:
                value_73 = local_t2p_l421_8683cd7679_1
                value_74 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_73, True)
                local_t2p_l435_db9aa165d2_74 = value_74
                value_76 = "status"
                value_77 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_76,))
                local_t2p_l436_f9299e6a57_77 = value_77
                value_79 = "fulfilled"
                value_80 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_79,))
                local_t2p_l437_889804e607_80 = value_80
                value_82 = local_t2p_l435_db9aa165d2_74
                value_83 = local_t2p_l436_f9299e6a57_77
                value_84 = local_t2p_l437_889804e607_80
                value_85 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_82, value_83, value_84, True, True)
                value_86 = local_t2p_l437_889804e607_80
                value_87 = value_86
                value_88 = value_87
                value_89 = local_t2p_l421_8683cd7679_1
                value_90 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_89, True)
                local_t2p_l438_aa2616c465_90 = value_90
                value_92 = "value"
                value_93 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_92,))
                local_t2p_l439_3c123da189_93 = value_93
                value_95 = local_t2p_l426_7af04a8f4d_6
                local_t2p_l440_8d797c0d3a_95 = value_95
                value_97 = local_t2p_l438_aa2616c465_90
                value_98 = local_t2p_l439_3c123da189_93
                value_99 = local_t2p_l440_8d797c0d3a_95
                value_100 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_97, value_98, value_99, True, True)
                value_101 = local_t2p_l440_8d797c0d3a_95
                value_102 = value_101
                value_103 = value_102
                value_104 = value_103
                value_72 = value_104
            else:
                value_105 = local_t2p_l434_82ee72bd7a_68
                value_72 = value_105
            value_106 = value_72
            value_107 = value_106
        else:
            pass
        value_108 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_108
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_mjs_t2p_fn_9868____7139b59bb5 = False
def fn_chunk_react_mjs_t2p_fn_9868____7139b59bb5(state, local_t2p_l804_35ac0914a3_0, local_t2p_l805_7b21692dbc_1, local_t2p_l806_16615175a1_2, local_t2p_l807_11a7516021_3, local_t2p_l808_fcfd6368a8_4, local_t2p_l809_89e6ac0d34_5, local_t2p_l810_81e3dd0f30_6, local_t2p_l811_dbc73851c1_7, local_t2p_l812_8be75d12a9_8, local_t2p_l813_c80be2be52_9, _by_value=False):
    "Generated function: fn_chunk_react_mjs_t2p_fn_9868____7139b59bb5"
    if not _by_value:
        local_t2p_l804_35ac0914a3_0 = local_t2p_l804_35ac0914a3_0._value if not local_t2p_l804_35ac0914a3_0._state else local_t2p_l804_35ac0914a3_0.get()
        local_t2p_l805_7b21692dbc_1 = local_t2p_l805_7b21692dbc_1._value if not local_t2p_l805_7b21692dbc_1._state else local_t2p_l805_7b21692dbc_1.get()
        local_t2p_l806_16615175a1_2 = local_t2p_l806_16615175a1_2._value if not local_t2p_l806_16615175a1_2._state else local_t2p_l806_16615175a1_2.get()
        local_t2p_l807_11a7516021_3 = local_t2p_l807_11a7516021_3._value if not local_t2p_l807_11a7516021_3._state else local_t2p_l807_11a7516021_3.get()
        local_t2p_l811_dbc73851c1_7 = local_t2p_l811_dbc73851c1_7._value if not local_t2p_l811_dbc73851c1_7._state else local_t2p_l811_dbc73851c1_7.get()
        local_t2p_l812_8be75d12a9_8 = local_t2p_l812_8be75d12a9_8._value if not local_t2p_l812_8be75d12a9_8._state else local_t2p_l812_8be75d12a9_8.get()
        local_t2p_l813_c80be2be52_9 = local_t2p_l813_c80be2be52_9._value if not local_t2p_l813_c80be2be52_9._state else local_t2p_l813_c80be2be52_9.get()
    global _linked_fn_chunk_react_mjs_t2p_fn_9868____7139b59bb5, unit_232313f05355, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_e6a74994bc62, unit_f27a6b9cd6f7, unit_fa6768f26563
    if not _linked_fn_chunk_react_mjs_t2p_fn_9868____7139b59bb5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import arguments_676cb3286c as unit_e6a74994bc62
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_chunk_react_mjs_t2p_fn_9868____7139b59bb5 = True
    try:
        value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "arguments", True, True)
        local_t2p_l814_96e50a172b_11 = value_11
        value_13 = local_t2p_l814_96e50a172b_11
        value_14 = local_t2p_l807_11a7516021_3
        value_15 = _Vector([], 0)
        local_t2p_l815_2b5c5f8886_15 = _Cell(value_15)
        value_17 = local_t2p_l815_2b5c5f8886_15
        value_18 = value_17
        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_20 = unit_e6a74994bc62.fn_t2p_rt_arguments_ts_jsArgumentsNew_423___80573e0885(state, value_14, value_18, True, value_19, True)
        value_21 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_13, value_20, True)
        value_22 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "props", True, True)
        local_t2p_l816_7a38bb7514_22 = value_22
        value_24 = local_t2p_l816_7a38bb7514_22
        value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_26 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_24, value_25, True)
        value_27 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "key", True, True)
        local_t2p_l817_3c945fe32a_27 = value_27
        value_29 = local_t2p_l817_3c945fe32a_27
        value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_31 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_29, value_30, True)
        value_32 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "propName", True, True)
        local_t2p_l818_9c61db4393_32 = value_32
        value_34 = local_t2p_l818_9c61db4393_32
        value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_36 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_34, value_35, True)
        value_37 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "childArray", True, True)
        local_t2p_l819_ac1b72ef0e_37 = value_37
        value_39 = local_t2p_l819_ac1b72ef0e_37
        value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_41 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_39, value_40, True)
        value_42 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "i", True, True)
        local_t2p_l820_155c17c366_42 = value_42
        value_44 = local_t2p_l820_155c17c366_42
        value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_46 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_44, value_45, True)
        value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        value_48 = local_t2p_l811_dbc73851c1_7
        value_49 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_47, value_48, True)
        value_50 = value_49
        value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_50,))
        local_t2p_l821_1fd1a58e33_51 = value_51
        value_53 = local_t2p_l821_1fd1a58e33_51
        value_54 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_53, True)
        if value_54:
            value_56 = local_t2p_l821_1fd1a58e33_51
            value_55 = value_56
        else:
            value_57 = 0.0
            value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_57,))
            value_59 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_60 = value_59
            value_61 = local_t2p_l811_dbc73851c1_7
            value_62 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_60, value_61, True)
            value_63 = value_62
            value_64 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_63,))
            value_55 = value_64
        value_65 = value_55
        value_66 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_65, True)
        if value_66:
            value_67 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Error", True, True)
            value_68 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_69 = "The argument must be a React element, but you passed "
            value_70 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_69,))
            value_71 = local_t2p_l811_dbc73851c1_7
            value_72 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_70, value_71, True)
            value_73 = "."
            value_74 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_73,))
            value_75 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_72, value_74, True)
            value_76 = _Cell(value_75)
            value_77 = _Vector([value_76], 1)
            local_t2p_l822_2e65f76d5d_77 = _Cell(value_77)
            value_79 = local_t2p_l822_2e65f76d5d_77
            value_80 = value_79
            value_81 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_67, value_68, value_80, "Error", True, True)
            raise _Thrown("_exception_e18b50ad06c684", value_81, True)
        else:
            pass
        value_82 = local_t2p_l816_7a38bb7514_22
        value_83 = local_t2p_l804_35ac0914a3_0
        value_84 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_83, True)
        value_85 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_86 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l823_f61a35aebc_86 = value_86
        value_88 = local_t2p_l823_f61a35aebc_86
        value_89 = value_88
        value_90 = _Cell(value_89)
        value_91 = local_t2p_l811_dbc73851c1_7
        value_92 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_91, "props", True)
        value_93 = _Cell(value_92)
        value_94 = _Vector([value_90, value_93], 2)
        local_t2p_l824_24222d541b_94 = _Cell(value_94)
        value_96 = local_t2p_l824_24222d541b_94
        value_97 = value_96
        value_98 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_84, value_85, value_97, "assign", True, True)
        value_99 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_82, value_98, True)
        value_100 = local_t2p_l817_3c945fe32a_27
        value_101 = local_t2p_l811_dbc73851c1_7
        value_102 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_101, "key", True)
        value_103 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_100, value_102, True)
        value_104 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        value_105 = _Cell(value_104)
        value_106 = local_t2p_l812_8be75d12a9_8
        value_107 = _Cell(value_106)
        value_108 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsLooseEqual_118140____381cfa57de(state, value_105, value_107)
        value_109 = not (value_108)
        value_110 = value_109
        value_111 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_110,))
        value_112 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_111, True)
        if value_112:
            def value_113():
                nonlocal local_t2p_l804_35ac0914a3_0, local_t2p_l805_7b21692dbc_1, local_t2p_l806_16615175a1_2, local_t2p_l807_11a7516021_3, local_t2p_l811_dbc73851c1_7, local_t2p_l812_8be75d12a9_8, local_t2p_l813_c80be2be52_9
                value_114 = 0.0
                value_115 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_114,))
                value_116 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                value_117 = value_116
                value_118 = local_t2p_l812_8be75d12a9_8
                value_119 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_118, "key", True)
                value_120 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_117, value_119, True)
                value_121 = not (value_120)
                value_122 = value_121
                value_123 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_122,))
                local_t2p_l825_ee2860b1a6_123 = value_123
                value_125 = local_t2p_l825_ee2860b1a6_123
                value_126 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_125, True)
                if value_126:
                    value_128 = ""
                    value_129 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_128,))
                    value_130 = local_t2p_l812_8be75d12a9_8
                    value_131 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_130, "key", True)
                    value_132 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_129, value_131, True)
                    local_t2p_l826_eb84f48600_132 = value_132
                    value_134 = local_t2p_l817_3c945fe32a_27
                    value_135 = local_t2p_l826_eb84f48600_132
                    value_136 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_134, value_135, True)
                    value_137 = local_t2p_l826_eb84f48600_132
                    value_138 = value_137
                    value_139 = value_138
                    value_127 = value_139
                else:
                    value_140 = local_t2p_l825_ee2860b1a6_123
                    value_127 = value_140
                value_141 = value_127
                return value_141
            value_142 = value_113()
            value_143 = local_t2p_l812_8be75d12a9_8
            value_144 = value_143
            value_145 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsForInStart_315618____9b34f5d60d(state, value_144, True)
            local_t2p_l827_cb9fe9de61_145 = value_145
            while True:
                value_147 = local_t2p_l827_cb9fe9de61_145
                value_148 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsForInNext_319420____b5da7105ac(state, value_147, True)
                value_149 = value_148
                if not value_149:
                    break
                try:
                    def value_150():
                        nonlocal local_t2p_l804_35ac0914a3_0, local_t2p_l805_7b21692dbc_1, local_t2p_l806_16615175a1_2, local_t2p_l807_11a7516021_3, local_t2p_l811_dbc73851c1_7, local_t2p_l812_8be75d12a9_8, local_t2p_l813_c80be2be52_9
                        value_151 = local_t2p_l818_9c61db4393_32
                        value_152 = local_t2p_l827_cb9fe9de61_145
                        value_153 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForInValue_319996____3dbe6c9bc2(state, value_152, True)
                        value_154 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_151, value_153, True)
                        value_155 = local_t2p_l805_7b21692dbc_1
                        value_156 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_155, True)
                        local_t2p_l828_23cbb029ff_156 = value_156
                        value_158 = local_t2p_l828_23cbb029ff_156
                        value_159 = "call"
                        value_160 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_159,))
                        value_161 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_158, value_160, True)
                        local_t2p_l829_99e41982d7_161 = value_161
                        value_163 = local_t2p_l828_23cbb029ff_156
                        value_164 = local_t2p_l829_99e41982d7_161
                        value_165 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_163, value_164, True)
                        local_t2p_l830_503ec3ddf1_165 = value_165
                        value_167 = local_t2p_l830_503ec3ddf1_165
                        value_168 = local_t2p_l828_23cbb029ff_156
                        value_169 = local_t2p_l829_99e41982d7_161
                        value_170 = local_t2p_l812_8be75d12a9_8
                        value_171 = _Cell(value_170)
                        value_172 = local_t2p_l818_9c61db4393_32
                        value_173 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_172, True)
                        value_174 = _Cell(value_173)
                        value_175 = _Vector([value_171, value_174], 2)
                        local_t2p_l831_ccd751c3fb_175 = _Cell(value_175)
                        value_177 = local_t2p_l831_ccd751c3fb_175
                        value_178 = value_177
                        value_179 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_167, value_168, value_169, value_178, True)
                        value_180 = value_179
                        value_181 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_180, True)
                        value_182 = not (value_181)
                        value_183 = value_182
                        value_184 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_183,))
                        local_t2p_l832_11000a4a39_184 = _Cell(value_184)
                        while True:
                            value_186 = True
                            if not value_186:
                                break
                            try:
                                value_187 = local_t2p_l832_11000a4a39_184._value if not local_t2p_l832_11000a4a39_184._state else local_t2p_l832_11000a4a39_184.get()
                                value_188 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_187, True)
                                value_189 = not (value_188)
                                if value_189:
                                    value_190 = "key"
                                    value_191 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_190,))
                                    value_192 = local_t2p_l818_9c61db4393_32
                                    value_193 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_192, True)
                                    value_194 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_191, value_193, True)
                                    value_195 = value_194
                                    value_196 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_195,))
                                    local_t2p_l832_11000a4a39_184._value = value_196
                                    local_t2p_l832_11000a4a39_184._state = 0
                                else:
                                    raise _Break()
                                value_197 = local_t2p_l832_11000a4a39_184._value if not local_t2p_l832_11000a4a39_184._state else local_t2p_l832_11000a4a39_184.get()
                                value_198 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_197, True)
                                value_199 = not (value_198)
                                if value_199:
                                    value_200 = "__self"
                                    value_201 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_200,))
                                    value_202 = local_t2p_l818_9c61db4393_32
                                    value_203 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_202, True)
                                    value_204 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_201, value_203, True)
                                    value_205 = value_204
                                    value_206 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_205,))
                                    local_t2p_l832_11000a4a39_184._value = value_206
                                    local_t2p_l832_11000a4a39_184._state = 0
                                else:
                                    raise _Break()
                                value_207 = local_t2p_l832_11000a4a39_184._value if not local_t2p_l832_11000a4a39_184._state else local_t2p_l832_11000a4a39_184.get()
                                value_208 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_207, True)
                                value_209 = not (value_208)
                                if value_209:
                                    value_210 = "__source"
                                    value_211 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_210,))
                                    value_212 = local_t2p_l818_9c61db4393_32
                                    value_213 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_212, True)
                                    value_214 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_211, value_213, True)
                                    value_215 = value_214
                                    value_216 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_215,))
                                    local_t2p_l832_11000a4a39_184._value = value_216
                                    local_t2p_l832_11000a4a39_184._state = 0
                                else:
                                    raise _Break()
                                value_217 = local_t2p_l832_11000a4a39_184._value if not local_t2p_l832_11000a4a39_184._state else local_t2p_l832_11000a4a39_184.get()
                                value_218 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_217, True)
                                value_219 = not (value_218)
                                if value_219:
                                    value_220 = "ref"
                                    value_221 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_220,))
                                    value_222 = local_t2p_l818_9c61db4393_32
                                    value_223 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_222, True)
                                    value_224 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_221, value_223, True)
                                    value_225 = value_224
                                    value_226 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_225,))
                                    local_t2p_l833_1647a4a6e9_226 = value_226
                                    value_228 = local_t2p_l833_1647a4a6e9_226
                                    value_229 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_228, True)
                                    if value_229:
                                        def value_231():
                                            nonlocal local_t2p_l804_35ac0914a3_0, local_t2p_l805_7b21692dbc_1, local_t2p_l806_16615175a1_2, local_t2p_l807_11a7516021_3, local_t2p_l811_dbc73851c1_7, local_t2p_l812_8be75d12a9_8, local_t2p_l813_c80be2be52_9
                                            value_232 = 0.0
                                            value_233 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_232,))
                                            value_234 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                            value_235 = value_234
                                            return value_235
                                        value_236 = value_231()
                                        value_237 = local_t2p_l812_8be75d12a9_8
                                        value_238 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_237, "ref", True)
                                        value_239 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_236, value_238, True)
                                        value_240 = value_239
                                        value_241 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_240,))
                                        value_230 = value_241
                                    else:
                                        value_242 = local_t2p_l833_1647a4a6e9_226
                                        value_230 = value_242
                                    value_243 = value_230
                                    local_t2p_l832_11000a4a39_184._value = value_243
                                    local_t2p_l832_11000a4a39_184._state = 0
                                else:
                                    raise _Break()
                                value_244 = local_t2p_l832_11000a4a39_184._value if not local_t2p_l832_11000a4a39_184._state else local_t2p_l832_11000a4a39_184.get()
                                value_245 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_244, True)
                                value_246 = not (value_245)
                                if value_246:
                                    value_247 = local_t2p_l816_7a38bb7514_22
                                    value_248 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_247, True)
                                    local_t2p_l834_20f6b72b5c_248 = value_248
                                    value_250 = local_t2p_l818_9c61db4393_32
                                    value_251 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_250, True)
                                    local_t2p_l835_11a38ffe53_251 = value_251
                                    value_253 = local_t2p_l812_8be75d12a9_8
                                    value_254 = local_t2p_l818_9c61db4393_32
                                    value_255 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_254, True)
                                    value_256 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_253, value_255, True)
                                    local_t2p_l836_70b0063153_256 = value_256
                                    value_258 = local_t2p_l834_20f6b72b5c_248
                                    value_259 = local_t2p_l835_11a38ffe53_251
                                    value_260 = local_t2p_l836_70b0063153_256
                                    value_261 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_258, value_259, value_260, True, True)
                                    value_262 = local_t2p_l836_70b0063153_256
                                    value_263 = value_262
                                    value_264 = value_263
                                    local_t2p_l832_11000a4a39_184._value = value_264
                                    local_t2p_l832_11000a4a39_184._state = 0
                                else:
                                    raise _Break()
                                raise _Break()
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
                        value_265 = local_t2p_l832_11000a4a39_184._value if not local_t2p_l832_11000a4a39_184._state else local_t2p_l832_11000a4a39_184.get()
                        value_266 = value_265
                    value_150()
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
        value_267 = local_t2p_l818_9c61db4393_32
        value_268 = local_t2p_l814_96e50a172b_11
        value_269 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_268, "arguments", True)
        value_270 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_269, "length", True)
        value_271 = 2.0
        value_272 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_271,))
        value_273 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSubtract_370274____164f16eac9(state, value_270, value_272, True)
        value_274 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_267, value_273, True)
        value_275 = 1.0
        value_276 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_275,))
        value_277 = local_t2p_l818_9c61db4393_32
        value_278 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_277, True)
        value_279 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_276, value_278, True)
        value_280 = value_279
        value_281 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_280,))
        value_282 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_281, True)
        if value_282:
            value_283 = local_t2p_l816_7a38bb7514_22
            value_284 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_283, True)
            local_t2p_l837_b176fe1916_284 = value_284
            value_286 = "children"
            value_287 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_286,))
            local_t2p_l838_d87e7a1018_287 = value_287
            value_289 = local_t2p_l813_c80be2be52_9
            local_t2p_l839_a396722b54_289 = value_289
            value_291 = local_t2p_l837_b176fe1916_284
            value_292 = local_t2p_l838_d87e7a1018_287
            value_293 = local_t2p_l839_a396722b54_289
            value_294 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_291, value_292, value_293, True, True)
            value_295 = local_t2p_l839_a396722b54_289
            value_296 = value_295
            value_297 = value_296
        else:
            value_298 = 1.0
            value_299 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_298,))
            value_300 = local_t2p_l818_9c61db4393_32
            value_301 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_300, True)
            value_302 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_299, value_301, "Lt", True)
            value_303 = value_302
            value_304 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_303,))
            value_305 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_304, True)
            if value_305:
                value_306 = local_t2p_l819_ac1b72ef0e_37
                value_307 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Array", True, True)
                value_308 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                value_309 = local_t2p_l818_9c61db4393_32
                value_310 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_309, True)
                value_311 = _Cell(value_310)
                value_312 = _Vector([value_311], 1)
                local_t2p_l840_306f836722_312 = _Cell(value_312)
                value_314 = local_t2p_l840_306f836722_312
                value_315 = value_314
                value_316 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_307, value_308, value_315, "Array", True, True)
                value_317 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_306, value_316, True)
                value_318 = local_t2p_l820_155c17c366_42
                value_319 = 0.0
                value_320 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_319,))
                value_321 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_318, value_320, True)
                while True:
                    value_322 = local_t2p_l820_155c17c366_42
                    value_323 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_322, True)
                    value_324 = local_t2p_l818_9c61db4393_32
                    value_325 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_324, True)
                    value_326 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_323, value_325, "Lt", True)
                    value_327 = value_326
                    value_328 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_327,))
                    value_329 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_328, True)
                    value_330 = value_329
                    if not value_330:
                        break
                    try:
                        def value_331():
                            nonlocal local_t2p_l804_35ac0914a3_0, local_t2p_l805_7b21692dbc_1, local_t2p_l806_16615175a1_2, local_t2p_l807_11a7516021_3, local_t2p_l811_dbc73851c1_7, local_t2p_l812_8be75d12a9_8, local_t2p_l813_c80be2be52_9
                            value_332 = local_t2p_l819_ac1b72ef0e_37
                            value_333 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_332, True)
                            local_t2p_l841_64d3f155f0_333 = value_333
                            value_335 = local_t2p_l820_155c17c366_42
                            value_336 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_335, True)
                            local_t2p_l842_6642327029_336 = value_336
                            value_338 = local_t2p_l814_96e50a172b_11
                            value_339 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_338, "arguments", True)
                            value_340 = local_t2p_l820_155c17c366_42
                            value_341 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_340, True)
                            value_342 = 2.0
                            value_343 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_342,))
                            value_344 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_341, value_343, True)
                            value_345 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_339, value_344, True)
                            local_t2p_l843_fa5e63dcb0_345 = value_345
                            value_347 = local_t2p_l841_64d3f155f0_333
                            value_348 = local_t2p_l842_6642327029_336
                            value_349 = local_t2p_l843_fa5e63dcb0_345
                            value_350 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_347, value_348, value_349, True, True)
                            value_351 = local_t2p_l843_fa5e63dcb0_345
                            value_352 = value_351
                            value_353 = value_352
                        value_331()
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        def value_354():
                            nonlocal local_t2p_l804_35ac0914a3_0, local_t2p_l805_7b21692dbc_1, local_t2p_l806_16615175a1_2, local_t2p_l807_11a7516021_3, local_t2p_l811_dbc73851c1_7, local_t2p_l812_8be75d12a9_8, local_t2p_l813_c80be2be52_9
                            value_355 = local_t2p_l820_155c17c366_42
                            value_356 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_355, "i", True)
                            value_357 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsToNumeric_156369____e775d3e885(state, value_356, True)
                            local_t2p_l844_629c53ca5e_357 = value_357
                            value_359 = local_t2p_l844_629c53ca5e_357
                            value_360 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumericStep_157564____6ce8b6abcb(state, value_359, 1.0, True)
                            local_t2p_l845_203952d32f_360 = value_360
                            value_362 = local_t2p_l820_155c17c366_42
                            value_363 = local_t2p_l845_203952d32f_360
                            value_364 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_362, value_363, True)
                            value_365 = local_t2p_l844_629c53ca5e_357
                            value_366 = value_365
                        value_354()
                    except _Continue:
                        continue
                    except _Break:
                        break
                value_367 = local_t2p_l816_7a38bb7514_22
                value_368 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_367, True)
                local_t2p_l846_4f06959680_368 = value_368
                value_370 = "children"
                value_371 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_370,))
                local_t2p_l847_6e7a22aa7c_371 = value_371
                value_373 = local_t2p_l819_ac1b72ef0e_37
                value_374 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_373, True)
                local_t2p_l848_a567c30fd7_374 = value_374
                value_376 = local_t2p_l846_4f06959680_368
                value_377 = local_t2p_l847_6e7a22aa7c_371
                value_378 = local_t2p_l848_a567c30fd7_374
                value_379 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_376, value_377, value_378, True, True)
                value_380 = local_t2p_l848_a567c30fd7_374
                value_381 = value_380
                value_382 = value_381
            else:
                pass
        value_383 = local_t2p_l806_16615175a1_2
        value_384 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_383, True)
        value_385 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_386 = local_t2p_l811_dbc73851c1_7
        value_387 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_386, "type", True)
        value_388 = _Cell(value_387)
        value_389 = local_t2p_l817_3c945fe32a_27
        value_390 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_389, True)
        value_391 = _Cell(value_390)
        value_392 = local_t2p_l816_7a38bb7514_22
        value_393 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_392, True)
        value_394 = _Cell(value_393)
        value_395 = _Vector([value_388, value_391, value_394], 3)
        local_t2p_l849_f06c4e3c00_395 = _Cell(value_395)
        value_397 = local_t2p_l849_f06c4e3c00_395
        value_398 = value_397
        value_399 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_384, value_385, value_398, "ReactElement", True, True)
        raise _Return(value_399)
        value_400 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_400)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_mjs_t2p_call_12093____0a22e3a033 = False
def fn_chunk_react_mjs_t2p_call_12093____0a22e3a033(state, local_t2p_l992_84ffb169fd_0, local_t2p_l993_41c02d6681_1, local_t2p_l994_e408dcbc06_2, local_t2p_l995_e0740b51c7_3, local_t2p_l996_fe74c5e2ac_4, _by_value=False):
    "Generated function: fn_chunk_react_mjs_t2p_call_12093____0a22e3a033"
    if not _by_value:
        local_t2p_l992_84ffb169fd_0 = local_t2p_l992_84ffb169fd_0._value if not local_t2p_l992_84ffb169fd_0._state else local_t2p_l992_84ffb169fd_0.get()
        local_t2p_l993_41c02d6681_1 = local_t2p_l993_41c02d6681_1._value if not local_t2p_l993_41c02d6681_1._state else local_t2p_l993_41c02d6681_1.get()
        local_t2p_l994_e408dcbc06_2 = local_t2p_l994_e408dcbc06_2._value if not local_t2p_l994_e408dcbc06_2._state else local_t2p_l994_e408dcbc06_2.get()
        local_t2p_l995_e0740b51c7_3 = local_t2p_l995_e0740b51c7_3._value if not local_t2p_l995_e0740b51c7_3._state else local_t2p_l995_e0740b51c7_3.get()
        local_t2p_l996_fe74c5e2ac_4 = local_t2p_l996_fe74c5e2ac_4._value if not local_t2p_l996_fe74c5e2ac_4._state else local_t2p_l996_fe74c5e2ac_4.get()
    global _linked_fn_chunk_react_mjs_t2p_call_12093____0a22e3a033, unit_a50ec028897b
    if not _linked_fn_chunk_react_mjs_t2p_call_12093____0a22e3a033:
        from harness._translated.units.apps.web.bootstrap.chunk_react_54f301d2cb.functions import part_a as unit_a50ec028897b
        _linked_fn_chunk_react_mjs_t2p_call_12093____0a22e3a033 = True
    try:
        value_6 = local_t2p_l992_84ffb169fd_0
        value_7 = local_t2p_l996_fe74c5e2ac_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l993_41c02d6681_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l994_e408dcbc06_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l995_e0740b51c7_3
        value_14 = _Cell(value_13)
        value_15 = unit_a50ec028897b.fn_chunk_react_mjs_t2p_fn_12093____32b39f5355(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_mjs_t2p_fn_12577____c8f5aff70c = False
def fn_chunk_react_mjs_t2p_fn_12577____c8f5aff70c(state, local_t2p_l1060_b52a25be5c_0, local_t2p_l1061_5e89641294_1, local_t2p_l1062_6b4fc901c6_2, local_t2p_l1063_0832bcb60b_3):
    "Generated function: fn_chunk_react_mjs_t2p_fn_12577____c8f5aff70c"
    global _linked_fn_chunk_react_mjs_t2p_fn_12577____c8f5aff70c, unit_d79bc5f7d0bd
    if not _linked_fn_chunk_react_mjs_t2p_fn_12577____c8f5aff70c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_chunk_react_mjs_t2p_fn_12577____c8f5aff70c = True
    _leaf_result = None
    value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
    _leaf_result = value_5
    return _leaf_result

_linked_fn_chunk_react_mjs_t2p_call_13420____c62ad8b92e = False
def fn_chunk_react_mjs_t2p_call_13420____c62ad8b92e(state, local_t2p_l1205_51ff5ca962_0, local_t2p_l1206_497353d60a_1, local_t2p_l1207_58134b0d4f_2, local_t2p_l1208_bb5100fe78_3, local_t2p_l1209_2e2e786e38_4, _by_value=False):
    "Generated function: fn_chunk_react_mjs_t2p_call_13420____c62ad8b92e"
    if not _by_value:
        local_t2p_l1205_51ff5ca962_0 = local_t2p_l1205_51ff5ca962_0._value if not local_t2p_l1205_51ff5ca962_0._state else local_t2p_l1205_51ff5ca962_0.get()
        local_t2p_l1206_497353d60a_1 = local_t2p_l1206_497353d60a_1._value if not local_t2p_l1206_497353d60a_1._state else local_t2p_l1206_497353d60a_1.get()
        local_t2p_l1207_58134b0d4f_2 = local_t2p_l1207_58134b0d4f_2._value if not local_t2p_l1207_58134b0d4f_2._state else local_t2p_l1207_58134b0d4f_2.get()
        local_t2p_l1208_bb5100fe78_3 = local_t2p_l1208_bb5100fe78_3._value if not local_t2p_l1208_bb5100fe78_3._state else local_t2p_l1208_bb5100fe78_3.get()
        local_t2p_l1209_2e2e786e38_4 = local_t2p_l1209_2e2e786e38_4._value if not local_t2p_l1209_2e2e786e38_4._state else local_t2p_l1209_2e2e786e38_4.get()
    global _linked_fn_chunk_react_mjs_t2p_call_13420____c62ad8b92e, unit_51fda80c043a, unit_a0352038d6de
    if not _linked_fn_chunk_react_mjs_t2p_call_13420____c62ad8b92e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.apps.web.bootstrap.chunk_react_54f301d2cb.functions import part_f as unit_a0352038d6de
        _linked_fn_chunk_react_mjs_t2p_call_13420____c62ad8b92e = True
    try:
        value_6 = local_t2p_l1205_51ff5ca962_0
        value_7 = local_t2p_l1209_2e2e786e38_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1206_497353d60a_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1207_58134b0d4f_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l1208_bb5100fe78_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l1209_2e2e786e38_4
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 0.0, True)
        value_17 = local_t2p_l1209_2e2e786e38_4
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 1.0, True)
        value_19 = unit_a0352038d6de.fn_chunk_react_mjs_t2p_fn_13420____274f24d54d(state, value_6, value_8, value_10, value_12, value_14, value_16, value_18, True)
        return value_19
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_mjs_t2p_fn_13849____c7193e0fa3 = False
def fn_chunk_react_mjs_t2p_fn_13849____c7193e0fa3(state, local_t2p_l1257_e4bec27cc2_0, local_t2p_l1258_ee2b8dadb8_1, local_t2p_l1259_a8d27df13c_2, local_t2p_l1260_54ede439a7_3, local_t2p_l1261_b8de300dd3_4, local_t2p_l1262_54f2257155_5, local_t2p_l1263_ded13b6c2a_6, local_t2p_l1264_205ab2dc4c_7, _by_value=False):
    "Generated function: fn_chunk_react_mjs_t2p_fn_13849____c7193e0fa3"
    if not _by_value:
        local_t2p_l1257_e4bec27cc2_0 = local_t2p_l1257_e4bec27cc2_0._value if not local_t2p_l1257_e4bec27cc2_0._state else local_t2p_l1257_e4bec27cc2_0.get()
        local_t2p_l1262_54f2257155_5 = local_t2p_l1262_54f2257155_5._value if not local_t2p_l1262_54f2257155_5._state else local_t2p_l1262_54f2257155_5.get()
        local_t2p_l1263_ded13b6c2a_6 = local_t2p_l1263_ded13b6c2a_6._value if not local_t2p_l1263_ded13b6c2a_6._state else local_t2p_l1263_ded13b6c2a_6.get()
        local_t2p_l1264_205ab2dc4c_7 = local_t2p_l1264_205ab2dc4c_7._value if not local_t2p_l1264_205ab2dc4c_7._state else local_t2p_l1264_205ab2dc4c_7.get()
    global _linked_fn_chunk_react_mjs_t2p_fn_13849____c7193e0fa3, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_chunk_react_mjs_t2p_fn_13849____c7193e0fa3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_chunk_react_mjs_t2p_fn_13849____c7193e0fa3 = True
    try:
        value_9 = local_t2p_l1257_e4bec27cc2_0
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_9, True)
        value_11 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_10, "H", True)
        local_t2p_l1265_ed8f8ec145_11 = value_11
        value_13 = local_t2p_l1265_ed8f8ec145_11
        value_14 = "useSyncExternalStore"
        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_14,))
        value_16 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_13, value_15, True)
        local_t2p_l1266_4b898b4f34_16 = value_16
        value_18 = local_t2p_l1265_ed8f8ec145_11
        value_19 = local_t2p_l1266_4b898b4f34_16
        value_20 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_18, value_19, True)
        local_t2p_l1267_d33e6ac9cb_20 = value_20
        value_22 = local_t2p_l1267_d33e6ac9cb_20
        value_23 = local_t2p_l1265_ed8f8ec145_11
        value_24 = local_t2p_l1266_4b898b4f34_16
        value_25 = local_t2p_l1262_54f2257155_5
        value_26 = _Cell(value_25)
        value_27 = local_t2p_l1263_ded13b6c2a_6
        value_28 = _Cell(value_27)
        value_29 = local_t2p_l1264_205ab2dc4c_7
        value_30 = _Cell(value_29)
        value_31 = _Vector([value_26, value_28, value_30], 3)
        local_t2p_l1268_099379b84d_31 = _Cell(value_31)
        value_33 = local_t2p_l1268_099379b84d_31
        value_34 = value_33
        value_35 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_22, value_23, value_24, value_34, True)
        value_36 = value_35
        return value_36
        value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_37
        return None
    except _Return as returned:
        return returned.value
