# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_chunk_react_dom_client_mjs_t2p_fn_5711___4360e7ef78 = False
def fn_chunk_react_dom_client_mjs_t2p_fn_5711___4360e7ef78(state, local_t2p_l460_9b507ad7c4_0, local_t2p_l461_2459c399db_1, local_t2p_l462_8dbc4a143e_2, local_t2p_l463_04970c883d_3, local_t2p_l464_06b95a23fa_4, local_t2p_l465_674f3ec0aa_5, _by_value=False):
    "Generated function: fn_chunk_react_dom_client_mjs_t2p_fn_5711___4360e7ef78"
    if not _by_value:
        local_t2p_l460_9b507ad7c4_0 = local_t2p_l460_9b507ad7c4_0._value if not local_t2p_l460_9b507ad7c4_0._state else local_t2p_l460_9b507ad7c4_0.get()
        local_t2p_l465_674f3ec0aa_5 = local_t2p_l465_674f3ec0aa_5._value if not local_t2p_l465_674f3ec0aa_5._state else local_t2p_l465_674f3ec0aa_5.get()
    global _linked_fn_chunk_react_dom_client_mjs_t2p_fn_5711___4360e7ef78, unit_978244ecfe9e, unit_a28d0c353178, unit_cffcc7664ef6, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_chunk_react_dom_client_mjs_t2p_fn_5711___4360e7ef78:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.web.bootstrap.chunk_react_dom_client_9b75e67564 import types as unit_cffcc7664ef6
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_chunk_react_dom_client_mjs_t2p_fn_5711___4360e7ef78 = True
    try:
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "priorityLevel", True, True)
        local_t2p_l466_b2a921a891_7 = value_7
        value_9 = local_t2p_l466_b2a921a891_7
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_9, value_10, True)
        value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "previousPriorityLevel", True, True)
        local_t2p_l467_77efe3b9a4_12 = value_12
        value_14 = local_t2p_l467_77efe3b9a4_12
        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_16 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_14, value_15, True)
        value_17 = local_t2p_l460_9b507ad7c4_0
        value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_17, True)
        local_t2p_l468_2160f67ed6_18 = value_18
        local_t2p_l469_aa49a37ac2_19 = 4
        value_21 = None
        try:
            try:
                value_23 = local_t2p_l469_aa49a37ac2_19
                value_24 = value_23 == 4
                value_25 = value_24
                if value_24:
                    value_26 = local_t2p_l468_2160f67ed6_18
                    value_27 = 1.0
                    value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_27,))
                    value_29 = _storage._equal_e18b50ad06c684(value_26, value_28)
                    value_25 = value_29
                if value_25:
                    def value_30():
                        nonlocal local_t2p_l460_9b507ad7c4_0, local_t2p_l465_674f3ec0aa_5, local_t2p_l469_aa49a37ac2_19
                        local_t2p_l469_aa49a37ac2_19 = 0
                    value_30()
                else:
                    pass
                value_31 = local_t2p_l469_aa49a37ac2_19
                value_32 = value_31 == 4
                value_33 = value_32
                if value_32:
                    value_34 = local_t2p_l468_2160f67ed6_18
                    value_35 = 2.0
                    value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_35,))
                    value_37 = _storage._equal_e18b50ad06c684(value_34, value_36)
                    value_33 = value_37
                if value_33:
                    def value_38():
                        nonlocal local_t2p_l460_9b507ad7c4_0, local_t2p_l465_674f3ec0aa_5, local_t2p_l469_aa49a37ac2_19
                        local_t2p_l469_aa49a37ac2_19 = 1
                    value_38()
                else:
                    pass
                value_39 = local_t2p_l469_aa49a37ac2_19
                value_40 = value_39 == 4
                value_41 = value_40
                if value_40:
                    value_42 = local_t2p_l468_2160f67ed6_18
                    value_43 = 3.0
                    value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_43,))
                    value_45 = _storage._equal_e18b50ad06c684(value_42, value_44)
                    value_41 = value_45
                if value_41:
                    def value_46():
                        nonlocal local_t2p_l460_9b507ad7c4_0, local_t2p_l465_674f3ec0aa_5, local_t2p_l469_aa49a37ac2_19
                        local_t2p_l469_aa49a37ac2_19 = 2
                    value_46()
                else:
                    pass
                value_47 = local_t2p_l469_aa49a37ac2_19
                value_48 = value_47 == 4
                if value_48:
                    def value_49():
                        nonlocal local_t2p_l460_9b507ad7c4_0, local_t2p_l465_674f3ec0aa_5, local_t2p_l469_aa49a37ac2_19
                        local_t2p_l469_aa49a37ac2_19 = 3
                    value_49()
                else:
                    pass
                value_50 = local_t2p_l469_aa49a37ac2_19
                value_51 = value_50 <= 0
                if value_51:
                    pass
                else:
                    pass
                value_52 = local_t2p_l469_aa49a37ac2_19
                value_53 = value_52 <= 1
                if value_53:
                    pass
                else:
                    pass
                value_54 = local_t2p_l469_aa49a37ac2_19
                value_55 = value_54 <= 2
                if value_55:
                    def value_56():
                        nonlocal local_t2p_l460_9b507ad7c4_0, local_t2p_l465_674f3ec0aa_5, local_t2p_l469_aa49a37ac2_19
                        value_57 = local_t2p_l466_b2a921a891_7
                        value_58 = 3.0
                        value_59 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_58,))
                        value_60 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_57, value_59, True)
                        value_61 = unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_switch_br_42e016acbd._empty_0
                        raise _Thrown("_exception_4ce73e13301b0c", value_61, True)
                    value_56()
                else:
                    pass
                value_62 = local_t2p_l469_aa49a37ac2_19
                value_63 = value_62 <= 3
                if value_63:
                    def value_64():
                        nonlocal local_t2p_l460_9b507ad7c4_0, local_t2p_l465_674f3ec0aa_5, local_t2p_l469_aa49a37ac2_19
                        value_65 = local_t2p_l460_9b507ad7c4_0
                        value_66 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_65, True)
                        local_t2p_l470_0dc2b312c2_66 = value_66
                        value_68 = local_t2p_l466_b2a921a891_7
                        value_69 = local_t2p_l470_0dc2b312c2_66
                        value_70 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_68, value_69, True)
                        value_71 = local_t2p_l470_0dc2b312c2_66
                        value_72 = value_71
                        value_73 = value_72
                    value_64()
                else:
                    pass
            except _Thrown as value_22:
                if value_22.type_key == "_exception_4ce73e13301b0c":
                    local_t2p_l471_c83676c4ec_73 = _Cell(value_22.value)
                else:
                    raise
        except BaseException as value_22:
            value_21 = value_22
        if not isinstance(value_21, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_21):
                    pass
            except BaseException as value_22:
                value_21 = value_22
        if value_21 is not None:
            raise value_21
        value_75 = local_t2p_l467_77efe3b9a4_12
        value_76 = local_t2p_l460_9b507ad7c4_0
        value_77 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_76, True)
        value_78 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_75, value_77, True)
        value_79 = local_t2p_l466_b2a921a891_7
        value_80 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_79, True)
        local_t2p_l472_0e053d156a_80 = value_80
        value_82 = local_t2p_l460_9b507ad7c4_0
        value_83 = local_t2p_l472_0e053d156a_80
        value_84 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_82, value_83, True)
        value_85 = local_t2p_l472_0e053d156a_80
        value_86 = value_85
        value_87 = value_86
        value_88 = None
        try:
            try:
                value_90 = local_t2p_l465_674f3ec0aa_5
                value_91 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                value_92 = _Vector([], 0)
                local_t2p_l473_c953517ffb_92 = _Cell(value_92)
                value_94 = local_t2p_l473_c953517ffb_92
                value_95 = value_94
                value_96 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_90, value_91, value_95, "eventHandler", True, True)
                raise _Return(value_96)
            except _Thrown as value_89:
                raise
        except BaseException as value_89:
            value_88 = value_89
        if not isinstance(value_88, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_88):
                    value_97 = local_t2p_l467_77efe3b9a4_12
                    value_98 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_97, True)
                    local_t2p_l474_1c07885d0b_98 = value_98
                    value_100 = local_t2p_l460_9b507ad7c4_0
                    value_101 = local_t2p_l474_1c07885d0b_98
                    value_102 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_100, value_101, True)
                    value_103 = local_t2p_l474_1c07885d0b_98
                    value_104 = value_103
                    value_105 = value_104
            except BaseException as value_89:
                value_88 = value_89
        if value_88 is not None:
            raise value_88
        value_106 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_106)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_dom_client_mjs_t2p_fn_8785___58728e70e4 = False
def fn_chunk_react_dom_client_mjs_t2p_fn_8785___58728e70e4(state, local_t2p_l773_25a2d54c13_0, local_t2p_l774_f1bfee5ad1_1, local_t2p_l775_706758f197_2, local_t2p_l776_8a3d472d54_3, local_t2p_l777_73013fae5a_4, _by_value=False):
    "Generated function: fn_chunk_react_dom_client_mjs_t2p_fn_8785___58728e70e4"
    if not _by_value:
        local_t2p_l777_73013fae5a_4 = local_t2p_l777_73013fae5a_4._value if not local_t2p_l777_73013fae5a_4._state else local_t2p_l777_73013fae5a_4.get()
    global _linked_fn_chunk_react_dom_client_mjs_t2p_fn_8785___58728e70e4, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_chunk_react_dom_client_mjs_t2p_fn_8785___58728e70e4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_chunk_react_dom_client_mjs_t2p_fn_8785___58728e70e4 = True
    try:
        value_6 = local_t2p_l777_73013fae5a_4
        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_6, True)
        value_8 = not (value_7)
        value_9 = value_8
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_9,))
        local_t2p_l778_53aa33fb10_10 = value_10
        value_12 = local_t2p_l778_53aa33fb10_10
        value_13 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_12, True)
        if value_13:
            value_15 = local_t2p_l778_53aa33fb10_10
            value_14 = value_15
        else:
            value_16 = 1.0
            value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_16,))
            value_18 = local_t2p_l777_73013fae5a_4
            value_19 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_18, "nodeType", True)
            value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_17, value_19, True)
            value_21 = not (value_20)
            value_22 = value_21
            value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_22,))
            local_t2p_l779_c8c1da2317_23 = _Cell(value_23)
            while True:
                value_25 = True
                if not value_25:
                    break
                try:
                    value_26 = local_t2p_l779_c8c1da2317_23._value if not local_t2p_l779_c8c1da2317_23._state else local_t2p_l779_c8c1da2317_23.get()
                    value_27 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_26, True)
                    if value_27:
                        value_28 = 9.0
                        value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_28,))
                        value_30 = local_t2p_l777_73013fae5a_4
                        value_31 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_30, "nodeType", True)
                        value_32 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_29, value_31, True)
                        value_33 = not (value_32)
                        value_34 = value_33
                        value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_34,))
                        local_t2p_l779_c8c1da2317_23._value = value_35
                        local_t2p_l779_c8c1da2317_23._state = 0
                    else:
                        raise _Break()
                    value_36 = local_t2p_l779_c8c1da2317_23._value if not local_t2p_l779_c8c1da2317_23._state else local_t2p_l779_c8c1da2317_23.get()
                    value_37 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_36, True)
                    if value_37:
                        value_38 = 11.0
                        value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_38,))
                        value_40 = local_t2p_l777_73013fae5a_4
                        value_41 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_40, "nodeType", True)
                        value_42 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_39, value_41, True)
                        value_43 = not (value_42)
                        value_44 = value_43
                        value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_44,))
                        local_t2p_l779_c8c1da2317_23._value = value_45
                        local_t2p_l779_c8c1da2317_23._state = 0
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
            value_46 = local_t2p_l779_c8c1da2317_23._value if not local_t2p_l779_c8c1da2317_23._state else local_t2p_l779_c8c1da2317_23.get()
            value_47 = value_46
            value_14 = value_47
        value_48 = value_14
        value_49 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_48, True)
        value_50 = not (value_49)
        value_51 = value_50
        value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_51,))
        return value_52
        value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_53
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_dom_client_mjs_t2p_fn_13378__fbf915f721 = False
def fn_chunk_react_dom_client_mjs_t2p_fn_13378__fbf915f721(state, local_t2p_l1068_9c6f4a6a20_0, local_t2p_l1069_35e641afb9_1, local_t2p_l1070_222e61ecf2_2, local_t2p_l1071_f0f9021633_3, local_t2p_l1072_381d99d455_4):
    "Generated function: fn_chunk_react_dom_client_mjs_t2p_fn_13378__fbf915f721"
    global _linked_fn_chunk_react_dom_client_mjs_t2p_fn_13378__fbf915f721, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_chunk_react_dom_client_mjs_t2p_fn_13378__fbf915f721:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_chunk_react_dom_client_mjs_t2p_fn_13378__fbf915f721 = True
    try:
        value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        value_7 = local_t2p_l1072_381d99d455_4._value if not local_t2p_l1072_381d99d455_4._state else local_t2p_l1072_381d99d455_4.get()
        value_8 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_6, value_7, True)
        value_9 = value_8
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_9,))
        value_11 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_10, True)
        if value_11:
            value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
            return value_12
        else:
            pass
        local_t2p_l1073_d3f4cd62d8_12 = True
        while True:
            value_14 = local_t2p_l1073_d3f4cd62d8_12
            value_15 = value_14
            if not value_14:
                value_16 = local_t2p_l1072_381d99d455_4._value if not local_t2p_l1072_381d99d455_4._state else local_t2p_l1072_381d99d455_4.get()
                local_t2p_l1074_a84142884e_16 = _Cell(value_16)
                while True:
                    value_18 = True
                    if not value_18:
                        break
                    try:
                        value_19 = local_t2p_l1074_a84142884e_16._value if not local_t2p_l1074_a84142884e_16._state else local_t2p_l1074_a84142884e_16.get()
                        value_20 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_19, True)
                        if value_20:
                            value_21 = 5.0
                            value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_21,))
                            value_23 = local_t2p_l1072_381d99d455_4._value if not local_t2p_l1072_381d99d455_4._state else local_t2p_l1072_381d99d455_4.get()
                            value_24 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_23, "tag", True)
                            value_25 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_22, value_24, True)
                            value_26 = not (value_25)
                            value_27 = value_26
                            value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_27,))
                            local_t2p_l1074_a84142884e_16._value = value_28
                            local_t2p_l1074_a84142884e_16._state = 0
                        else:
                            raise _Break()
                        value_29 = local_t2p_l1074_a84142884e_16._value if not local_t2p_l1074_a84142884e_16._state else local_t2p_l1074_a84142884e_16.get()
                        value_30 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_29, True)
                        if value_30:
                            value_31 = 27.0
                            value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_31,))
                            value_33 = local_t2p_l1072_381d99d455_4._value if not local_t2p_l1072_381d99d455_4._state else local_t2p_l1072_381d99d455_4.get()
                            value_34 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_33, "tag", True)
                            value_35 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_32, value_34, True)
                            value_36 = not (value_35)
                            value_37 = value_36
                            value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_37,))
                            local_t2p_l1074_a84142884e_16._value = value_38
                            local_t2p_l1074_a84142884e_16._state = 0
                        else:
                            raise _Break()
                        value_39 = local_t2p_l1074_a84142884e_16._value if not local_t2p_l1074_a84142884e_16._state else local_t2p_l1074_a84142884e_16.get()
                        value_40 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_39, True)
                        if value_40:
                            value_41 = 3.0
                            value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_41,))
                            value_43 = local_t2p_l1072_381d99d455_4._value if not local_t2p_l1072_381d99d455_4._state else local_t2p_l1072_381d99d455_4.get()
                            value_44 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_43, "tag", True)
                            value_45 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_42, value_44, True)
                            value_46 = not (value_45)
                            value_47 = value_46
                            value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_47,))
                            local_t2p_l1074_a84142884e_16._value = value_48
                            local_t2p_l1074_a84142884e_16._state = 0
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
                value_49 = local_t2p_l1074_a84142884e_16._value if not local_t2p_l1074_a84142884e_16._state else local_t2p_l1074_a84142884e_16.get()
                value_50 = value_49
                value_51 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_50, True)
                value_15 = value_51
            value_52 = value_15
            if not value_52:
                break
            try:
                local_t2p_l1073_d3f4cd62d8_12 = False
                value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                value_54 = local_t2p_l1072_381d99d455_4._value if not local_t2p_l1072_381d99d455_4._state else local_t2p_l1072_381d99d455_4.get()
                value_55 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_53, value_54, True)
                value_56 = value_55
                value_57 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_56,))
                value_58 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_57, True)
                if value_58:
                    value_60 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                    value_59 = value_60
                else:
                    value_61 = local_t2p_l1072_381d99d455_4._value if not local_t2p_l1072_381d99d455_4._state else local_t2p_l1072_381d99d455_4.get()
                    value_62 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_61, "return", True)
                    value_59 = value_62
                local_t2p_l1075_ffeb29e619_62 = value_59
                value_64 = local_t2p_l1075_ffeb29e619_62
                local_t2p_l1072_381d99d455_4._value = value_64
                local_t2p_l1072_381d99d455_4._state = 0
                value_65 = local_t2p_l1075_ffeb29e619_62
                value_66 = value_65
                value_67 = value_66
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
        value_68 = local_t2p_l1072_381d99d455_4._value if not local_t2p_l1072_381d99d455_4._state else local_t2p_l1072_381d99d455_4.get()
        value_69 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_68, True)
        if value_69:
            value_71 = local_t2p_l1072_381d99d455_4._value if not local_t2p_l1072_381d99d455_4._state else local_t2p_l1072_381d99d455_4.get()
            value_70 = value_71
        else:
            value_72 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
            value_70 = value_72
        return value_70
        value_73 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_73
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_dom_client_mjs_t2p_fn_24220__fa1f100763 = False
def fn_chunk_react_dom_client_mjs_t2p_fn_24220__fa1f100763(state, local_t2p_l1704_1b585e45bc_0, local_t2p_l1705_ce9486d568_1, local_t2p_l1706_072e590982_2, local_t2p_l1707_3c87365ab9_3, local_t2p_l1708_1a9188ee38_4, local_t2p_l1709_3be538cd91_5, local_t2p_l1710_9db5d9f9de_6, _by_value=False):
    "Generated function: fn_chunk_react_dom_client_mjs_t2p_fn_24220__fa1f100763"
    if not _by_value:
        local_t2p_l1704_1b585e45bc_0 = local_t2p_l1704_1b585e45bc_0._value if not local_t2p_l1704_1b585e45bc_0._state else local_t2p_l1704_1b585e45bc_0.get()
        local_t2p_l1705_ce9486d568_1 = local_t2p_l1705_ce9486d568_1._value if not local_t2p_l1705_ce9486d568_1._state else local_t2p_l1705_ce9486d568_1.get()
    global _linked_fn_chunk_react_dom_client_mjs_t2p_fn_24220__fa1f100763, unit_58f9b655bc45, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_chunk_react_dom_client_mjs_t2p_fn_24220__fa1f100763:
        from pcc_js.runtime.units.runtime_source import bitwise_5023304fae as unit_58f9b655bc45
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_chunk_react_dom_client_mjs_t2p_fn_24220__fa1f100763 = True
    try:
        value_8 = local_t2p_l1710_9db5d9f9de_6._value if not local_t2p_l1710_9db5d9f9de_6._state else local_t2p_l1710_9db5d9f9de_6.get()
        local_t2p_l1711_eff5b67206_8 = value_8
        value_10 = local_t2p_l1711_eff5b67206_8
        value_11 = 0.0
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_11,))
        value_13 = unit_58f9b655bc45.fn_t2p_rt_bitwise_ts_jsUnsignedShiftRight_2_8ab02e1f3c(state, value_10, value_12, True)
        local_t2p_l1712_3c4a552f24_13 = value_13
        value_15 = local_t2p_l1712_3c4a552f24_13
        local_t2p_l1710_9db5d9f9de_6._value = value_15
        local_t2p_l1710_9db5d9f9de_6._state = 0
        value_16 = local_t2p_l1712_3c4a552f24_13
        value_17 = value_16
        value_18 = value_17
        value_19 = value_18
        value_20 = 0.0
        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_20,))
        value_22 = local_t2p_l1710_9db5d9f9de_6._value if not local_t2p_l1710_9db5d9f9de_6._state else local_t2p_l1710_9db5d9f9de_6.get()
        value_23 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_21, value_22, True)
        value_24 = value_23
        value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_24,))
        value_26 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_25, True)
        if value_26:
            value_28 = 32.0
            value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_28,))
            value_27 = value_29
        else:
            value_30 = 31.0
            value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_30,))
            value_32 = local_t2p_l1704_1b585e45bc_0
            value_33 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_32, True)
            value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_35 = local_t2p_l1710_9db5d9f9de_6._value if not local_t2p_l1710_9db5d9f9de_6._state else local_t2p_l1710_9db5d9f9de_6.get()
            value_36 = _Cell(value_35)
            value_37 = _Vector([value_36], 1)
            local_t2p_l1713_0e73cc2573_37 = _Cell(value_37)
            value_39 = local_t2p_l1713_0e73cc2573_37
            value_40 = value_39
            value_41 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_33, value_34, value_40, "log", True, True)
            value_42 = local_t2p_l1705_ce9486d568_1
            value_43 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_42, True)
            value_44 = unit_de618a50001c.fn_t2p_rt_core_ts_jsDivide_370747____d7327569b1(state, value_41, value_43, True)
            value_45 = 0.0
            value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_45,))
            value_47 = unit_58f9b655bc45.fn_t2p_rt_bitwise_ts_jsBitOr_1703____205d549434(state, value_44, value_46, True)
            value_48 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSubtract_370274____164f16eac9(state, value_31, value_47, True)
            value_49 = 0.0
            value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_49,))
            value_51 = unit_58f9b655bc45.fn_t2p_rt_bitwise_ts_jsBitOr_1703____205d549434(state, value_48, value_50, True)
            value_27 = value_51
        return value_27
        value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_52
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_dom_client_mjs_t2p_fn_27514__292cdad377 = False
def fn_chunk_react_dom_client_mjs_t2p_fn_27514__292cdad377(state, local_t2p_l1843_a2928fea3d_0, local_t2p_l1844_94b0f3c920_1, local_t2p_l1845_fb27d92f6e_2, local_t2p_l1846_c34a4e86d0_3, local_t2p_l1847_695a0eb042_4, _by_value=False):
    "Generated function: fn_chunk_react_dom_client_mjs_t2p_fn_27514__292cdad377"
    if not _by_value:
        local_t2p_l1847_695a0eb042_4 = local_t2p_l1847_695a0eb042_4._value if not local_t2p_l1847_695a0eb042_4._state else local_t2p_l1847_695a0eb042_4.get()
    global _linked_fn_chunk_react_dom_client_mjs_t2p_fn_27514__292cdad377, unit_51fda80c043a, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_fa6768f26563
    if not _linked_fn_chunk_react_dom_client_mjs_t2p_fn_27514__292cdad377:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_chunk_react_dom_client_mjs_t2p_fn_27514__292cdad377 = True
    try:
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "laneMap", True, True)
        local_t2p_l1848_9e43fe2c72_6 = value_6
        value_8 = local_t2p_l1848_9e43fe2c72_6
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_8, value_9, True)
        value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "i", True, True)
        local_t2p_l1849_0bfb7e6490_11 = value_11
        value_13 = local_t2p_l1849_0bfb7e6490_11
        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_15 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_13, value_14, True)
        value_16 = local_t2p_l1848_9e43fe2c72_6
        value_17 = _Vector([], 0)
        local_t2p_l1850_2aec6ece6e_17 = _Cell(value_17)
        value_19 = local_t2p_l1850_2aec6ece6e_17
        value_20 = value_19
        value_21 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_20, True)
        value_22 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_16, value_21, True)
        value_23 = local_t2p_l1849_0bfb7e6490_11
        value_24 = 0.0
        value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_24,))
        value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_23, value_25, True)
        while True:
            value_27 = 31.0
            value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_27,))
            value_29 = local_t2p_l1849_0bfb7e6490_11
            value_30 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_29, True)
            value_31 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_28, value_30, "Gt", True)
            value_32 = value_31
            value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_32,))
            value_34 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_33, True)
            value_35 = value_34
            if not value_35:
                break
            try:
                value_36 = local_t2p_l1848_9e43fe2c72_6
                value_37 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_36, True)
                local_t2p_l1851_a3abf82a2e_37 = value_37
                value_39 = local_t2p_l1851_a3abf82a2e_37
                value_40 = "push"
                value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_40,))
                value_42 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_39, value_41, True)
                local_t2p_l1852_16a853ecf2_42 = value_42
                value_44 = local_t2p_l1851_a3abf82a2e_37
                value_45 = local_t2p_l1852_16a853ecf2_42
                value_46 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_44, value_45, True)
                local_t2p_l1853_8f5ffdd6e7_46 = value_46
                value_48 = local_t2p_l1853_8f5ffdd6e7_46
                value_49 = local_t2p_l1851_a3abf82a2e_37
                value_50 = local_t2p_l1852_16a853ecf2_42
                value_51 = local_t2p_l1847_695a0eb042_4
                value_52 = _Cell(value_51)
                value_53 = _Vector([value_52], 1)
                local_t2p_l1854_9627dafb4c_53 = _Cell(value_53)
                value_55 = local_t2p_l1854_9627dafb4c_53
                value_56 = value_55
                value_57 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_48, value_49, value_50, value_56, True)
                value_58 = value_57
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_59 = local_t2p_l1849_0bfb7e6490_11
                value_60 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_59, "i", True)
                value_61 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsToNumeric_156369____e775d3e885(state, value_60, True)
                local_t2p_l1855_109a78123b_61 = value_61
                value_63 = local_t2p_l1855_109a78123b_61
                value_64 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumericStep_157564____6ce8b6abcb(state, value_63, 1.0, True)
                local_t2p_l1856_7b4f91d086_64 = value_64
                value_66 = local_t2p_l1849_0bfb7e6490_11
                value_67 = local_t2p_l1856_7b4f91d086_64
                value_68 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_66, value_67, True)
                value_69 = local_t2p_l1855_109a78123b_61
                value_70 = value_69
            except _Continue:
                continue
            except _Break:
                break
        value_71 = local_t2p_l1848_9e43fe2c72_6
        value_72 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_71, True)
        return value_72
        value_73 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_73
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_dom_client_mjs_t2p_call_2751_4faf61d3c7 = False
def fn_chunk_react_dom_client_mjs_t2p_call_2751_4faf61d3c7(state, local_t2p_l1857_e754516cbe_0, local_t2p_l1858_9f52d502c9_1, local_t2p_l1859_4515f94886_2, local_t2p_l1860_88df748d5e_3, _by_value=False):
    "Generated function: fn_chunk_react_dom_client_mjs_t2p_call_2751_4faf61d3c7"
    if not _by_value:
        local_t2p_l1857_e754516cbe_0 = local_t2p_l1857_e754516cbe_0._value if not local_t2p_l1857_e754516cbe_0._state else local_t2p_l1857_e754516cbe_0.get()
        local_t2p_l1858_9f52d502c9_1 = local_t2p_l1858_9f52d502c9_1._value if not local_t2p_l1858_9f52d502c9_1._state else local_t2p_l1858_9f52d502c9_1.get()
        local_t2p_l1859_4515f94886_2 = local_t2p_l1859_4515f94886_2._value if not local_t2p_l1859_4515f94886_2._state else local_t2p_l1859_4515f94886_2.get()
        local_t2p_l1860_88df748d5e_3 = local_t2p_l1860_88df748d5e_3._value if not local_t2p_l1860_88df748d5e_3._state else local_t2p_l1860_88df748d5e_3.get()
    global _linked_fn_chunk_react_dom_client_mjs_t2p_call_2751_4faf61d3c7, unit_51fda80c043a
    if not _linked_fn_chunk_react_dom_client_mjs_t2p_call_2751_4faf61d3c7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_chunk_react_dom_client_mjs_t2p_call_2751_4faf61d3c7 = True
    try:
        value_5 = local_t2p_l1860_88df748d5e_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1857_e754516cbe_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1858_9f52d502c9_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1859_4515f94886_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l1860_88df748d5e_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
        value_15 = fn_chunk_react_dom_client_mjs_t2p_fn_27514__292cdad377(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_dom_client_mjs_t2p_call_3032_e0a53a05b1 = False
def fn_chunk_react_dom_client_mjs_t2p_call_3032_e0a53a05b1(state, local_t2p_l2077_098d73c45b_0, local_t2p_l2078_8b5896a18e_1, local_t2p_l2079_8512047026_2, local_t2p_l2080_34b6c3a29c_3, local_t2p_l2081_91e746e817_4, local_t2p_l2082_b133ec412f_5, _by_value=False):
    "Generated function: fn_chunk_react_dom_client_mjs_t2p_call_3032_e0a53a05b1"
    if not _by_value:
        local_t2p_l2077_098d73c45b_0 = local_t2p_l2077_098d73c45b_0._value if not local_t2p_l2077_098d73c45b_0._state else local_t2p_l2077_098d73c45b_0.get()
        local_t2p_l2078_8b5896a18e_1 = local_t2p_l2078_8b5896a18e_1._value if not local_t2p_l2078_8b5896a18e_1._state else local_t2p_l2078_8b5896a18e_1.get()
        local_t2p_l2079_8512047026_2 = local_t2p_l2079_8512047026_2._value if not local_t2p_l2079_8512047026_2._state else local_t2p_l2079_8512047026_2.get()
        local_t2p_l2080_34b6c3a29c_3 = local_t2p_l2080_34b6c3a29c_3._value if not local_t2p_l2080_34b6c3a29c_3._state else local_t2p_l2080_34b6c3a29c_3.get()
        local_t2p_l2081_91e746e817_4 = local_t2p_l2081_91e746e817_4._value if not local_t2p_l2081_91e746e817_4._state else local_t2p_l2081_91e746e817_4.get()
        local_t2p_l2082_b133ec412f_5 = local_t2p_l2082_b133ec412f_5._value if not local_t2p_l2082_b133ec412f_5._state else local_t2p_l2082_b133ec412f_5.get()
    global _linked_fn_chunk_react_dom_client_mjs_t2p_call_3032_e0a53a05b1, unit_7c2967c98267
    if not _linked_fn_chunk_react_dom_client_mjs_t2p_call_3032_e0a53a05b1:
        from harness._translated.units.apps.web.bootstrap.chunk_react_dom_client_9b75e67564.functions import part_0 as unit_7c2967c98267
        _linked_fn_chunk_react_dom_client_mjs_t2p_call_3032_e0a53a05b1 = True
    try:
        value_7 = local_t2p_l2077_098d73c45b_0
        value_8 = local_t2p_l2078_8b5896a18e_1
        value_9 = local_t2p_l2082_b133ec412f_5
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l2079_8512047026_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l2080_34b6c3a29c_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l2081_91e746e817_4
        value_16 = _Cell(value_15)
        value_17 = unit_7c2967c98267.fn_chunk_react_dom_client_mjs_t2p_fn_30321__54e47f551b(state, value_7, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_dom_client_mjs_t2p_fn_31443__a3dc9fd2ad = False
def fn_chunk_react_dom_client_mjs_t2p_fn_31443__a3dc9fd2ad(state, local_t2p_l2120_0c71126b93_0, local_t2p_l2121_c76f1d3870_1, local_t2p_l2122_6c96736bc2_2, local_t2p_l2123_8a9aa65f75_3, local_t2p_l2124_0126ad29f4_4, local_t2p_l2125_8e365ce96a_5, local_t2p_l2126_883c1cfee5_6, local_t2p_l2127_9e69c2e225_7, _by_value=False):
    "Generated function: fn_chunk_react_dom_client_mjs_t2p_fn_31443__a3dc9fd2ad"
    if not _by_value:
        local_t2p_l2120_0c71126b93_0 = local_t2p_l2120_0c71126b93_0._value if not local_t2p_l2120_0c71126b93_0._state else local_t2p_l2120_0c71126b93_0.get()
        local_t2p_l2121_c76f1d3870_1 = local_t2p_l2121_c76f1d3870_1._value if not local_t2p_l2121_c76f1d3870_1._state else local_t2p_l2121_c76f1d3870_1.get()
        local_t2p_l2122_6c96736bc2_2 = local_t2p_l2122_6c96736bc2_2._value if not local_t2p_l2122_6c96736bc2_2._state else local_t2p_l2122_6c96736bc2_2.get()
    global _linked_fn_chunk_react_dom_client_mjs_t2p_fn_31443__a3dc9fd2ad, unit_3d0c4d3b503e, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_chunk_react_dom_client_mjs_t2p_fn_31443__a3dc9fd2ad:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_chunk_react_dom_client_mjs_t2p_fn_31443__a3dc9fd2ad = True
    try:
        value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "targetInst", True, True)
        local_t2p_l2128_b9cd7f34da_9 = value_9
        value_11 = local_t2p_l2128_b9cd7f34da_9
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_11, value_12, True)
        value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "parentNode", True, True)
        local_t2p_l2129_037c0c526d_14 = value_14
        value_16 = local_t2p_l2129_037c0c526d_14
        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_18 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_16, value_17, True)
        value_19 = local_t2p_l2127_9e69c2e225_7._value if not local_t2p_l2127_9e69c2e225_7._state else local_t2p_l2127_9e69c2e225_7.get()
        value_20 = local_t2p_l2120_0c71126b93_0
        value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_20, True)
        value_22 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_19, value_21, True)
        local_t2p_l2130_58ab0aff0d_22 = value_22
        value_24 = local_t2p_l2128_b9cd7f34da_9
        value_25 = local_t2p_l2130_58ab0aff0d_22
        value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_24, value_25, True)
        value_27 = local_t2p_l2130_58ab0aff0d_22
        value_28 = value_27
        value_29 = value_28
        value_30 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_29, True)
        if value_30:
            value_31 = local_t2p_l2128_b9cd7f34da_9
            value_32 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_31, True)
            return value_32
        else:
            pass
        value_33 = local_t2p_l2129_037c0c526d_14
        value_34 = local_t2p_l2127_9e69c2e225_7._value if not local_t2p_l2127_9e69c2e225_7._state else local_t2p_l2127_9e69c2e225_7.get()
        value_35 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_34, "parentNode", True)
        value_36 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_33, value_35, True)
        while True:
            value_37 = local_t2p_l2129_037c0c526d_14
            value_38 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_37, True)
            value_39 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_38, True)
            value_40 = value_39
            if not value_40:
                break
            try:
                value_41 = local_t2p_l2129_037c0c526d_14
                value_42 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_41, True)
                value_43 = local_t2p_l2121_c76f1d3870_1
                value_44 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_43, True)
                value_45 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_42, value_44, True)
                local_t2p_l2131_81d0144348_45 = value_45
                value_47 = local_t2p_l2131_81d0144348_45
                value_48 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_47, True)
                if value_48:
                    value_50 = local_t2p_l2131_81d0144348_45
                    value_49 = value_50
                else:
                    value_51 = local_t2p_l2129_037c0c526d_14
                    value_52 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_51, True)
                    value_53 = local_t2p_l2120_0c71126b93_0
                    value_54 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_53, True)
                    value_55 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_52, value_54, True)
                    value_49 = value_55
                value_56 = value_49
                local_t2p_l2132_a3de062bdb_56 = value_56
                value_58 = local_t2p_l2128_b9cd7f34da_9
                value_59 = local_t2p_l2132_a3de062bdb_56
                value_60 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_58, value_59, True)
                value_61 = local_t2p_l2132_a3de062bdb_56
                value_62 = value_61
                value_63 = value_62
                value_64 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_63, True)
                if value_64:
                    value_65 = local_t2p_l2128_b9cd7f34da_9
                    value_66 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_65, True)
                    value_67 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_66, "alternate", True)
                    local_t2p_l2133_a1f614e70a_67 = value_67
                    value_69 = local_t2p_l2129_037c0c526d_14
                    value_70 = local_t2p_l2133_a1f614e70a_67
                    value_71 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_69, value_70, True)
                    value_72 = local_t2p_l2133_a1f614e70a_67
                    value_73 = value_72
                    value_74 = value_73
                    value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                    value_76 = local_t2p_l2128_b9cd7f34da_9
                    value_77 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_76, True)
                    value_78 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_77, "child", True)
                    value_79 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_75, value_78, True)
                    value_80 = not (value_79)
                    value_81 = value_80
                    value_82 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_81,))
                    local_t2p_l2134_d72e05915b_82 = value_82
                    value_84 = local_t2p_l2134_d72e05915b_82
                    value_85 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_84, True)
                    if value_85:
                        value_87 = local_t2p_l2134_d72e05915b_82
                        value_86 = value_87
                    else:
                        value_88 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                        value_89 = local_t2p_l2129_037c0c526d_14
                        value_90 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_89, True)
                        value_91 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_88, value_90, True)
                        value_92 = not (value_91)
                        value_93 = value_92
                        value_94 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_93,))
                        local_t2p_l2135_a8c0a85d66_94 = value_94
                        value_96 = local_t2p_l2135_a8c0a85d66_94
                        value_97 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_96, True)
                        if value_97:
                            value_99 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                            value_100 = local_t2p_l2129_037c0c526d_14
                            value_101 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_100, True)
                            value_102 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_101, "child", True)
                            value_103 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_99, value_102, True)
                            value_104 = not (value_103)
                            value_105 = value_104
                            value_106 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_105,))
                            value_98 = value_106
                        else:
                            value_107 = local_t2p_l2135_a8c0a85d66_94
                            value_98 = value_107
                        value_108 = value_98
                        value_86 = value_108
                    value_109 = value_86
                    value_110 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_109, True)
                    if value_110:
                        value_111 = local_t2p_l2122_6c96736bc2_2
                        value_112 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_111, True)
                        value_113 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        def value_114():
                            nonlocal local_t2p_l2120_0c71126b93_0, local_t2p_l2121_c76f1d3870_1, local_t2p_l2122_6c96736bc2_2
                            value_115 = local_t2p_l2127_9e69c2e225_7._value if not local_t2p_l2127_9e69c2e225_7._state else local_t2p_l2127_9e69c2e225_7.get()
                            value_116 = _Cell(value_115)
                            value_117 = _Vector([value_116], 1)
                            local_t2p_l2136_a5b7911545_117 = _Cell(value_117)
                            value_119 = local_t2p_l2136_a5b7911545_117
                            value_120 = value_119
                            return value_120
                        value_121 = value_114()
                        value_122 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_112, value_113, value_121, "getParentHydrationBoundary", True, True)
                        local_t2p_l2137_bb41b57ae8_122 = value_122
                        value_124 = local_t2p_l2137_bb41b57ae8_122
                        local_t2p_l2127_9e69c2e225_7._value = value_124
                        local_t2p_l2127_9e69c2e225_7._state = 0
                        value_125 = local_t2p_l2137_bb41b57ae8_122
                        value_126 = value_125
                        value_127 = value_126
                        while True:
                            value_128 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                            value_129 = local_t2p_l2127_9e69c2e225_7._value if not local_t2p_l2127_9e69c2e225_7._state else local_t2p_l2127_9e69c2e225_7.get()
                            value_130 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_128, value_129, True)
                            value_131 = not (value_130)
                            value_132 = value_131
                            value_133 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_132,))
                            value_134 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_133, True)
                            value_135 = value_134
                            if not value_135:
                                break
                            try:
                                def value_136():
                                    nonlocal local_t2p_l2120_0c71126b93_0, local_t2p_l2121_c76f1d3870_1, local_t2p_l2122_6c96736bc2_2
                                    value_137 = local_t2p_l2127_9e69c2e225_7._value if not local_t2p_l2127_9e69c2e225_7._state else local_t2p_l2127_9e69c2e225_7.get()
                                    value_138 = local_t2p_l2120_0c71126b93_0
                                    value_139 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_138, True)
                                    value_140 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_137, value_139, True)
                                    local_t2p_l2138_70ba8f31e4_140 = value_140
                                    value_142 = local_t2p_l2129_037c0c526d_14
                                    value_143 = local_t2p_l2138_70ba8f31e4_140
                                    value_144 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_142, value_143, True)
                                    value_145 = local_t2p_l2138_70ba8f31e4_140
                                    value_146 = value_145
                                    value_147 = value_146
                                    return value_147
                                value_148 = value_136()
                                value_149 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_148, True)
                                if value_149:
                                    def value_150():
                                        nonlocal local_t2p_l2120_0c71126b93_0, local_t2p_l2121_c76f1d3870_1, local_t2p_l2122_6c96736bc2_2
                                        value_151 = local_t2p_l2129_037c0c526d_14
                                        value_152 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_151, True)
                                        return (value_152,)
                                    _forwarded = value_150()
                                    if _forwarded is not None:
                                        return _forwarded[0]
                                else:
                                    pass
                                def value_153():
                                    nonlocal local_t2p_l2120_0c71126b93_0, local_t2p_l2121_c76f1d3870_1, local_t2p_l2122_6c96736bc2_2
                                    value_154 = local_t2p_l2122_6c96736bc2_2
                                    value_155 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_154, True)
                                    value_156 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    value_157 = local_t2p_l2127_9e69c2e225_7._value if not local_t2p_l2127_9e69c2e225_7._state else local_t2p_l2127_9e69c2e225_7.get()
                                    value_158 = _Cell(value_157)
                                    value_159 = _Vector([value_158], 1)
                                    local_t2p_l2139_af7692fc3a_159 = _Cell(value_159)
                                    value_161 = local_t2p_l2139_af7692fc3a_159
                                    value_162 = value_161
                                    value_163 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_155, value_156, value_162, "getParentHydrationBoundary", True, True)
                                    local_t2p_l2140_a332380b36_163 = value_163
                                    value_165 = local_t2p_l2140_a332380b36_163
                                    local_t2p_l2127_9e69c2e225_7._value = value_165
                                    local_t2p_l2127_9e69c2e225_7._state = 0
                                    value_166 = local_t2p_l2140_a332380b36_163
                                    value_167 = value_166
                                    value_168 = value_167
                                    return value_168
                                value_169 = value_153()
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
                    value_170 = local_t2p_l2128_b9cd7f34da_9
                    value_171 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_170, True)
                    return value_171
                else:
                    pass
                value_172 = local_t2p_l2129_037c0c526d_14
                value_173 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_172, True)
                local_t2p_l2141_f343ed8047_173 = value_173
                value_175 = local_t2p_l2141_f343ed8047_173
                local_t2p_l2127_9e69c2e225_7._value = value_175
                local_t2p_l2127_9e69c2e225_7._state = 0
                value_176 = local_t2p_l2141_f343ed8047_173
                value_177 = value_176
                value_178 = value_177
                value_179 = local_t2p_l2127_9e69c2e225_7._value if not local_t2p_l2127_9e69c2e225_7._state else local_t2p_l2127_9e69c2e225_7.get()
                value_180 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_179, "parentNode", True)
                local_t2p_l2142_9ddc4df635_180 = value_180
                value_182 = local_t2p_l2129_037c0c526d_14
                value_183 = local_t2p_l2142_9ddc4df635_180
                value_184 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_182, value_183, True)
                value_185 = local_t2p_l2142_9ddc4df635_180
                value_186 = value_185
                value_187 = value_186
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
        value_188 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        return value_188
        value_189 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_189
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_dom_client_mjs_t2p_fn_35523__39200b1da3 = False
def fn_chunk_react_dom_client_mjs_t2p_fn_35523__39200b1da3(state, local_t2p_l2509_1ef07e09bb_0, local_t2p_l2510_bf52f78d02_1, local_t2p_l2511_967afc32c6_2, local_t2p_l2512_7a89aa214d_3, local_t2p_l2513_fb6ed2aafc_4, local_t2p_l2514_d404c8bb22_5, local_t2p_l2515_c880718888_6, _by_value=False):
    "Generated function: fn_chunk_react_dom_client_mjs_t2p_fn_35523__39200b1da3"
    if not _by_value:
        local_t2p_l2513_fb6ed2aafc_4 = local_t2p_l2513_fb6ed2aafc_4._value if not local_t2p_l2513_fb6ed2aafc_4._state else local_t2p_l2513_fb6ed2aafc_4.get()
        local_t2p_l2514_d404c8bb22_5 = local_t2p_l2514_d404c8bb22_5._value if not local_t2p_l2514_d404c8bb22_5._state else local_t2p_l2514_d404c8bb22_5.get()
    global _linked_fn_chunk_react_dom_client_mjs_t2p_fn_35523__39200b1da3, unit_232313f05355, unit_2a0dda80fa97, unit_4372fc055a5f, unit_51fda80c043a, unit_7b3fe7ddb961, unit_7c2967c98267, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_a99c89101e86, unit_ac2a4879f67a, unit_b4b7c03c12ae, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_fa6768f26563
    if not _linked_fn_chunk_react_dom_client_mjs_t2p_fn_35523__39200b1da3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.apps.web.bootstrap.chunk_react_dom_client_9b75e67564.functions import part_a as unit_2a0dda80fa97
        from harness._translated.units.apps.web.bootstrap.chunk_react_dom_client_9b75e67564.functions import part_b as unit_4372fc055a5f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from harness._translated.units.apps.web.bootstrap.chunk_react_dom_client_9b75e67564.functions import part_0 as unit_7c2967c98267
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from harness._translated.units.apps.web.bootstrap.chunk_react_dom_client_9b75e67564.functions import part_d as unit_a99c89101e86
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from harness._translated.units.apps.web.bootstrap.chunk_react_dom_client_9b75e67564.functions import part_7 as unit_b4b7c03c12ae
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_chunk_react_dom_client_mjs_t2p_fn_35523__39200b1da3 = True
    try:
        value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "descriptor", True, True)
        local_t2p_l2516_1a41a36510_8 = value_8
        value_10 = local_t2p_l2516_1a41a36510_8
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_10, value_11, True)
        value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "get", True, True)
        local_t2p_l2517_e2a291c2ea_13 = value_13
        value_15 = local_t2p_l2517_e2a291c2ea_13
        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_17 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_15, value_16, True)
        value_18 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "set", True, True)
        local_t2p_l2518_949e473cf3_18 = value_18
        value_20 = local_t2p_l2518_949e473cf3_18
        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_22 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_20, value_21, True)
        value_23 = local_t2p_l2516_1a41a36510_8
        value_24 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        local_t2p_l2519_b42d282cda_24 = value_24
        value_26 = local_t2p_l2519_b42d282cda_24
        value_27 = "getOwnPropertyDescriptor"
        value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_27,))
        value_29 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_26, value_28, True)
        local_t2p_l2520_16dbdfcc6a_29 = value_29
        value_31 = local_t2p_l2519_b42d282cda_24
        value_32 = local_t2p_l2520_16dbdfcc6a_29
        value_33 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_31, value_32, True)
        local_t2p_l2521_f60809a409_33 = value_33
        value_35 = local_t2p_l2521_f60809a409_33
        value_36 = local_t2p_l2519_b42d282cda_24
        value_37 = local_t2p_l2520_16dbdfcc6a_29
        value_38 = local_t2p_l2513_fb6ed2aafc_4
        value_39 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_38, "constructor", True)
        value_40 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_39, "prototype", True)
        value_41 = _Cell(value_40)
        value_42 = local_t2p_l2514_d404c8bb22_5
        value_43 = _Cell(value_42)
        value_44 = _Vector([value_41, value_43], 2)
        local_t2p_l2522_df9b567791_44 = _Cell(value_44)
        value_46 = local_t2p_l2522_df9b567791_44
        value_47 = value_46
        value_48 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_35, value_36, value_37, value_47, True)
        value_49 = value_48
        value_50 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_23, value_49, True)
        value_51 = local_t2p_l2513_fb6ed2aafc_4
        local_t2p_l2523_477ecb10a0_51 = value_51
        value_53 = local_t2p_l2523_477ecb10a0_51
        value_54 = "hasOwnProperty"
        value_55 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_54,))
        value_56 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_53, value_55, True)
        local_t2p_l2524_9910aa2a64_56 = value_56
        value_58 = local_t2p_l2523_477ecb10a0_51
        value_59 = local_t2p_l2524_9910aa2a64_56
        value_60 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_58, value_59, True)
        local_t2p_l2525_1a196fdb1e_60 = value_60
        value_62 = local_t2p_l2525_1a196fdb1e_60
        value_63 = local_t2p_l2523_477ecb10a0_51
        value_64 = local_t2p_l2524_9910aa2a64_56
        value_65 = local_t2p_l2514_d404c8bb22_5
        value_66 = _Cell(value_65)
        value_67 = _Vector([value_66], 1)
        local_t2p_l2526_f13d5c309f_67 = _Cell(value_67)
        value_69 = local_t2p_l2526_f13d5c309f_67
        value_70 = value_69
        value_71 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_62, value_63, value_64, value_70, True)
        value_72 = value_71
        value_73 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_72, True)
        value_74 = not (value_73)
        value_75 = value_74
        value_76 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_75,))
        local_t2p_l2527_17ad3f677e_76 = _Cell(value_76)
        while True:
            value_78 = True
            if not value_78:
                break
            try:
                value_79 = local_t2p_l2527_17ad3f677e_76._value if not local_t2p_l2527_17ad3f677e_76._state else local_t2p_l2527_17ad3f677e_76.get()
                value_80 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_79, True)
                if value_80:
                    value_81 = "undefined"
                    value_82 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_81,))
                    value_83 = local_t2p_l2516_1a41a36510_8
                    value_84 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_83, True)
                    value_85 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_84, True)
                    value_86 = value_85
                    value_87 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_86,))
                    value_88 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_82, value_87, True)
                    value_89 = not (value_88)
                    value_90 = value_89
                    value_91 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_90,))
                    local_t2p_l2527_17ad3f677e_76._value = value_91
                    local_t2p_l2527_17ad3f677e_76._state = 0
                else:
                    raise _Break()
                value_92 = local_t2p_l2527_17ad3f677e_76._value if not local_t2p_l2527_17ad3f677e_76._state else local_t2p_l2527_17ad3f677e_76.get()
                value_93 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_92, True)
                if value_93:
                    value_94 = "function"
                    value_95 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_94,))
                    value_96 = local_t2p_l2516_1a41a36510_8
                    value_97 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_96, True)
                    value_98 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_97, "get", True)
                    value_99 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_98, True)
                    value_100 = value_99
                    value_101 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_100,))
                    value_102 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_95, value_101, True)
                    value_103 = value_102
                    value_104 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_103,))
                    local_t2p_l2527_17ad3f677e_76._value = value_104
                    local_t2p_l2527_17ad3f677e_76._state = 0
                else:
                    raise _Break()
                value_105 = local_t2p_l2527_17ad3f677e_76._value if not local_t2p_l2527_17ad3f677e_76._state else local_t2p_l2527_17ad3f677e_76.get()
                value_106 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_105, True)
                if value_106:
                    value_107 = "function"
                    value_108 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_107,))
                    value_109 = local_t2p_l2516_1a41a36510_8
                    value_110 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_109, True)
                    value_111 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_110, "set", True)
                    value_112 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_111, True)
                    value_113 = value_112
                    value_114 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_113,))
                    value_115 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_108, value_114, True)
                    value_116 = value_115
                    value_117 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_116,))
                    local_t2p_l2527_17ad3f677e_76._value = value_117
                    local_t2p_l2527_17ad3f677e_76._state = 0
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
        value_118 = local_t2p_l2527_17ad3f677e_76._value if not local_t2p_l2527_17ad3f677e_76._state else local_t2p_l2527_17ad3f677e_76.get()
        value_119 = value_118
        value_120 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_119, True)
        if value_120:
            value_121 = local_t2p_l2517_e2a291c2ea_13
            value_122 = local_t2p_l2516_1a41a36510_8
            value_123 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_122, True)
            value_124 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_123, "get", True)
            value_125 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_121, value_124, True)
            value_126 = local_t2p_l2518_949e473cf3_18
            value_127 = local_t2p_l2516_1a41a36510_8
            value_128 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_127, True)
            value_129 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_128, "set", True)
            value_130 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_126, value_129, True)
            value_131 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
            local_t2p_l2528_f74761ad30_131 = value_131
            value_133 = local_t2p_l2528_f74761ad30_131
            value_134 = "defineProperty"
            value_135 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_134,))
            value_136 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_133, value_135, True)
            local_t2p_l2529_a37789ac0e_136 = value_136
            value_138 = local_t2p_l2528_f74761ad30_131
            value_139 = local_t2p_l2529_a37789ac0e_136
            value_140 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_138, value_139, True)
            local_t2p_l2530_56ff12cf1a_140 = value_140
            value_142 = local_t2p_l2530_56ff12cf1a_140
            value_143 = local_t2p_l2528_f74761ad30_131
            value_144 = local_t2p_l2529_a37789ac0e_136
            value_145 = local_t2p_l2513_fb6ed2aafc_4
            value_146 = _Cell(value_145)
            value_147 = local_t2p_l2514_d404c8bb22_5
            value_148 = _Cell(value_147)
            value_149 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
            local_t2p_l2531_6034daefbf_149 = value_149
            value_151 = local_t2p_l2531_6034daefbf_149
            value_152 = 0.0
            value_153 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_152,))
            value_154 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_153, True)
            value_155 = not (value_154)
            value_156 = value_155
            value_157 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_156,))
            value_158 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_151, "configurable", value_157, True)
            value_159 = local_t2p_l2531_6034daefbf_149
            value_160 = local_t2p_l2517_e2a291c2ea_13
            value_161 = _Cell(value_160)
            def value_162(capture0):
                def invoke(argument1, argument2, argument3, argument4):
                    return unit_7c2967c98267.fn_chunk_react_dom_client_mjs_t2p_call_3590_8468b863a4(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                def clone():
                    value_163 = capture0._value if not capture0._state else capture0.get()
                    value_164 = _Cell(value_163)
                    return value_162(value_164)
                return _Function(unit_7c2967c98267.fn_chunk_react_dom_client_mjs_t2p_call_3590_8468b863a4, invoke, clone, state._function_code(unit_7c2967c98267.fn_chunk_react_dom_client_mjs_t2p_call_3590_8468b863a4), (state, capture0,))
            value_165 = value_162(value_161)
            value_166 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "get", 0.0, "function(){return get.call(this)}", True, True, value_165, True)
            value_167 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_159, "get", value_166, True)
            value_168 = local_t2p_l2531_6034daefbf_149
            value_169 = local_t2p_l2515_c880718888_6
            value_170 = _Cell(value_169)
            value_171 = local_t2p_l2518_949e473cf3_18
            value_172 = _Cell(value_171)
            def value_173(capture0, capture1):
                def invoke(argument2, argument3, argument4, argument5):
                    return unit_b4b7c03c12ae.fn_chunk_react_dom_client_mjs_t2p_call_3594_d7b72850cf(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                def clone():
                    value_174 = capture0._value if not capture0._state else capture0.get()
                    value_175 = _Cell(value_174)
                    value_176 = capture1._value if not capture1._state else capture1.get()
                    value_177 = _Cell(value_176)
                    return value_173(value_175, value_177)
                return _Function(unit_b4b7c03c12ae.fn_chunk_react_dom_client_mjs_t2p_call_3594_d7b72850cf, invoke, clone, state._function_code(unit_b4b7c03c12ae.fn_chunk_react_dom_client_mjs_t2p_call_3594_d7b72850cf), (state, capture0, capture1,))
            value_178 = value_173(value_170, value_172)
            value_179 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "set", 1.0, "function(value){currentValue=``+value;set.call(this,value)}", True, True, value_178, True)
            value_180 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_168, "set", value_179, True)
            value_181 = local_t2p_l2531_6034daefbf_149
            value_182 = value_181
            value_183 = _Cell(value_182)
            value_184 = _Vector([value_146, value_148, value_183], 3)
            local_t2p_l2532_1399c4c736_184 = _Cell(value_184)
            value_186 = local_t2p_l2532_1399c4c736_184
            value_187 = value_186
            value_188 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_142, value_143, value_144, value_187, True)
            value_189 = value_188
            value_190 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
            local_t2p_l2533_5b7605ef2d_190 = value_190
            value_192 = local_t2p_l2533_5b7605ef2d_190
            value_193 = "defineProperty"
            value_194 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_193,))
            value_195 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_192, value_194, True)
            local_t2p_l2534_59802df045_195 = value_195
            value_197 = local_t2p_l2533_5b7605ef2d_190
            value_198 = local_t2p_l2534_59802df045_195
            value_199 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_197, value_198, True)
            local_t2p_l2535_f6d4c1648e_199 = value_199
            value_201 = local_t2p_l2535_f6d4c1648e_199
            value_202 = local_t2p_l2533_5b7605ef2d_190
            value_203 = local_t2p_l2534_59802df045_195
            value_204 = local_t2p_l2513_fb6ed2aafc_4
            value_205 = _Cell(value_204)
            value_206 = local_t2p_l2514_d404c8bb22_5
            value_207 = _Cell(value_206)
            value_208 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
            local_t2p_l2536_8bc1e3e160_208 = value_208
            value_210 = local_t2p_l2536_8bc1e3e160_208
            value_211 = local_t2p_l2516_1a41a36510_8
            value_212 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_211, True)
            value_213 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_212, "enumerable", True)
            value_214 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_210, "enumerable", value_213, True)
            value_215 = local_t2p_l2536_8bc1e3e160_208
            value_216 = value_215
            value_217 = _Cell(value_216)
            value_218 = _Vector([value_205, value_207, value_217], 3)
            local_t2p_l2537_b88b4154ab_218 = _Cell(value_218)
            value_220 = local_t2p_l2537_b88b4154ab_218
            value_221 = value_220
            value_222 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_201, value_202, value_203, value_221, True)
            value_223 = value_222
            value_224 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
            local_t2p_l2538_280bc3d4f9_224 = value_224
            value_226 = local_t2p_l2538_280bc3d4f9_224
            value_227 = local_t2p_l2515_c880718888_6
            value_228 = _Cell(value_227)
            def value_229(capture0):
                def invoke(argument1, argument2, argument3, argument4):
                    return unit_4372fc055a5f.fn_chunk_react_dom_client_mjs_t2p_call_3609_e8f5bd1d73(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                def clone():
                    value_230 = capture0._value if not capture0._state else capture0.get()
                    value_231 = _Cell(value_230)
                    return value_229(value_231)
                return _Function(unit_4372fc055a5f.fn_chunk_react_dom_client_mjs_t2p_call_3609_e8f5bd1d73, invoke, clone, state._function_code(unit_4372fc055a5f.fn_chunk_react_dom_client_mjs_t2p_call_3609_e8f5bd1d73), (state, capture0,))
            value_232 = value_229(value_228)
            value_233 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "getValue", 0.0, "function(){return currentValue}", True, True, value_232, True)
            value_234 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_226, "getValue", value_233, True)
            value_235 = local_t2p_l2538_280bc3d4f9_224
            value_236 = local_t2p_l2515_c880718888_6
            value_237 = _Cell(value_236)
            def value_238(capture0):
                def invoke(argument1, argument2, argument3, argument4):
                    return unit_2a0dda80fa97.fn_chunk_react_dom_client_mjs_t2p_call_3613_0b1cf37d91(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                def clone():
                    value_239 = capture0._value if not capture0._state else capture0.get()
                    value_240 = _Cell(value_239)
                    return value_238(value_240)
                return _Function(unit_2a0dda80fa97.fn_chunk_react_dom_client_mjs_t2p_call_3613_0b1cf37d91, invoke, clone, state._function_code(unit_2a0dda80fa97.fn_chunk_react_dom_client_mjs_t2p_call_3613_0b1cf37d91), (state, capture0,))
            value_241 = value_238(value_237)
            value_242 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "setValue", 1.0, "function(value){currentValue=``+value}", True, True, value_241, True)
            value_243 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_235, "setValue", value_242, True)
            value_244 = local_t2p_l2538_280bc3d4f9_224
            value_245 = local_t2p_l2513_fb6ed2aafc_4
            value_246 = _Cell(value_245)
            value_247 = local_t2p_l2514_d404c8bb22_5
            value_248 = _Cell(value_247)
            def value_249(capture0, capture1):
                def invoke(argument2, argument3, argument4, argument5):
                    return unit_a99c89101e86.fn_chunk_react_dom_client_mjs_t2p_call_3619_ca674f9b0e(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                def clone():
                    value_250 = capture0._value if not capture0._state else capture0.get()
                    value_251 = _storage._copy_e18b50ad06c684(value_250, True)
                    value_252 = _Cell(value_251)
                    value_253 = capture1._value if not capture1._state else capture1.get()
                    value_254 = _storage._copy_e18b50ad06c684(value_253, True)
                    value_255 = _Cell(value_254)
                    return value_249(value_252, value_255)
                return _Function(unit_a99c89101e86.fn_chunk_react_dom_client_mjs_t2p_call_3619_ca674f9b0e, invoke, clone, state._function_code(unit_a99c89101e86.fn_chunk_react_dom_client_mjs_t2p_call_3619_ca674f9b0e), (state, capture0, capture1,))
            value_256 = value_249(value_246, value_248)
            value_257 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "stopTracking", 0.0, "function(){node._valueTracker=null;delete node[valueField]}", True, True, value_256, True)
            value_258 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_244, "stopTracking", value_257, True)
            value_259 = local_t2p_l2538_280bc3d4f9_224
            value_260 = value_259
            return value_260
        else:
            pass
        value_261 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_261
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_dom_client_mjs_t2p_fn_36779__ce50500e55 = False
def fn_chunk_react_dom_client_mjs_t2p_fn_36779__ce50500e55(state, local_t2p_l2605_62ffa0b13a_0, local_t2p_l2606_482246a2f6_1, local_t2p_l2607_9cdcf8c05f_2, local_t2p_l2608_4d9e846211_3, local_t2p_l2609_de61bbf02c_4, local_t2p_l2610_fca7191765_5, _by_value=False):
    "Generated function: fn_chunk_react_dom_client_mjs_t2p_fn_36779__ce50500e55"
    if not _by_value:
        local_t2p_l2605_62ffa0b13a_0 = local_t2p_l2605_62ffa0b13a_0._value if not local_t2p_l2605_62ffa0b13a_0._state else local_t2p_l2605_62ffa0b13a_0.get()
        local_t2p_l2610_fca7191765_5 = local_t2p_l2610_fca7191765_5._value if not local_t2p_l2610_fca7191765_5._state else local_t2p_l2610_fca7191765_5.get()
    global _linked_fn_chunk_react_dom_client_mjs_t2p_fn_36779__ce50500e55, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_e26e31e85699
    if not _linked_fn_chunk_react_dom_client_mjs_t2p_fn_36779__ce50500e55:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.apps.web.bootstrap.chunk_react_dom_client_9b75e67564.functions import part_8 as unit_e26e31e85699
        _linked_fn_chunk_react_dom_client_mjs_t2p_fn_36779__ce50500e55 = True
    try:
        value_7 = local_t2p_l2610_fca7191765_5
        local_t2p_l2611_006dd8deff_7 = value_7
        value_9 = local_t2p_l2611_006dd8deff_7
        value_10 = "replace"
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
        value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_9, value_11, True)
        local_t2p_l2612_d68874409b_12 = value_12
        value_14 = local_t2p_l2611_006dd8deff_7
        value_15 = local_t2p_l2612_d68874409b_12
        value_16 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_14, value_15, True)
        local_t2p_l2613_c60f8bb757_16 = value_16
        value_18 = local_t2p_l2613_c60f8bb757_16
        value_19 = local_t2p_l2611_006dd8deff_7
        value_20 = local_t2p_l2612_d68874409b_12
        value_21 = local_t2p_l2605_62ffa0b13a_0
        value_22 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_21, True)
        value_23 = _Cell(value_22)
        def value_24():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_e26e31e85699.fn_chunk_react_dom_client_mjs_t2p_call_3691_5c914725f7(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_24()
            return _Function(unit_e26e31e85699.fn_chunk_react_dom_client_mjs_t2p_call_3691_5c914725f7, invoke, clone, state._function_code(unit_e26e31e85699.fn_chunk_react_dom_client_mjs_t2p_call_3691_5c914725f7), (state, ))
        value_25 = value_24()
        value_26 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "function(ch){return`\\\\`+ch.charCodeAt(0).toString(16)+` `}", True, True, value_25, True)
        value_27 = _Cell(value_26)
        value_28 = _Vector([value_23, value_27], 2)
        local_t2p_l2614_64b6db43fa_28 = _Cell(value_28)
        value_30 = local_t2p_l2614_64b6db43fa_28
        value_31 = value_30
        value_32 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_18, value_19, value_20, value_31, True)
        value_33 = value_32
        return value_33
        value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_34
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_dom_client_mjs_t2p_fn_40618__67f5d3839d = False
def fn_chunk_react_dom_client_mjs_t2p_fn_40618__67f5d3839d(state, local_t2p_l2894_69d91519a4_0, local_t2p_l2895_343d458a8a_1, local_t2p_l2896_f91db88369_2, local_t2p_l2897_7dd120dcba_3, local_t2p_l2898_8ce9f2b924_4, local_t2p_l2899_da4f491e27_5, _by_value=False):
    "Generated function: fn_chunk_react_dom_client_mjs_t2p_fn_40618__67f5d3839d"
    if not _by_value:
        local_t2p_l2898_8ce9f2b924_4 = local_t2p_l2898_8ce9f2b924_4._value if not local_t2p_l2898_8ce9f2b924_4._state else local_t2p_l2898_8ce9f2b924_4.get()
        local_t2p_l2899_da4f491e27_5 = local_t2p_l2899_da4f491e27_5._value if not local_t2p_l2899_da4f491e27_5._state else local_t2p_l2899_da4f491e27_5.get()
    global _linked_fn_chunk_react_dom_client_mjs_t2p_fn_40618__67f5d3839d, unit_4d89f1d7a209, unit_a28d0c353178, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_chunk_react_dom_client_mjs_t2p_fn_40618__67f5d3839d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_chunk_react_dom_client_mjs_t2p_fn_40618__67f5d3839d = True
    try:
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "firstChild", True, True)
        local_t2p_l2900_6ede755032_7 = value_7
        value_9 = local_t2p_l2900_6ede755032_7
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_9, value_10, True)
        value_12 = local_t2p_l2899_da4f491e27_5
        value_13 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_12, True)
        if value_13:
            value_14 = local_t2p_l2900_6ede755032_7
            value_15 = local_t2p_l2898_8ce9f2b924_4
            value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_15, "firstChild", True)
            value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_14, value_16, True)
            value_18 = local_t2p_l2900_6ede755032_7
            value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_18, True)
            local_t2p_l2901_d47f5c823d_19 = _Cell(value_19)
            while True:
                value_21 = True
                if not value_21:
                    break
                try:
                    value_22 = local_t2p_l2901_d47f5c823d_19._value if not local_t2p_l2901_d47f5c823d_19._state else local_t2p_l2901_d47f5c823d_19.get()
                    value_23 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_22, True)
                    if value_23:
                        value_24 = local_t2p_l2900_6ede755032_7
                        value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_24, True)
                        value_26 = local_t2p_l2898_8ce9f2b924_4
                        value_27 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_26, "lastChild", True)
                        value_28 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_25, value_27, True)
                        value_29 = value_28
                        value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_29,))
                        local_t2p_l2901_d47f5c823d_19._value = value_30
                        local_t2p_l2901_d47f5c823d_19._state = 0
                    else:
                        raise _Break()
                    value_31 = local_t2p_l2901_d47f5c823d_19._value if not local_t2p_l2901_d47f5c823d_19._state else local_t2p_l2901_d47f5c823d_19.get()
                    value_32 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_31, True)
                    if value_32:
                        value_33 = 3.0
                        value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_33,))
                        value_35 = local_t2p_l2900_6ede755032_7
                        value_36 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_35, True)
                        value_37 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_36, "nodeType", True)
                        value_38 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_34, value_37, True)
                        value_39 = value_38
                        value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_39,))
                        local_t2p_l2901_d47f5c823d_19._value = value_40
                        local_t2p_l2901_d47f5c823d_19._state = 0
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
            value_41 = local_t2p_l2901_d47f5c823d_19._value if not local_t2p_l2901_d47f5c823d_19._state else local_t2p_l2901_d47f5c823d_19.get()
            value_42 = value_41
            value_43 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_42, True)
            if value_43:
                value_44 = local_t2p_l2900_6ede755032_7
                value_45 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_44, True)
                local_t2p_l2902_bd0ea40e7b_45 = value_45
                value_47 = "nodeValue"
                value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_47,))
                local_t2p_l2903_7675bd90fe_48 = value_48
                value_50 = local_t2p_l2899_da4f491e27_5
                local_t2p_l2904_3277d39b56_50 = value_50
                value_52 = local_t2p_l2902_bd0ea40e7b_45
                value_53 = local_t2p_l2903_7675bd90fe_48
                value_54 = local_t2p_l2904_3277d39b56_50
                value_55 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_52, value_53, value_54, True, True)
                value_56 = local_t2p_l2904_3277d39b56_50
                value_57 = value_56
                value_58 = value_57
                value_59 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                return value_59
            else:
                pass
        else:
            pass
        value_60 = local_t2p_l2898_8ce9f2b924_4
        local_t2p_l2905_f27de97a05_60 = value_60
        value_62 = "textContent"
        value_63 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_62,))
        local_t2p_l2906_b77548101b_63 = value_63
        value_65 = local_t2p_l2899_da4f491e27_5
        local_t2p_l2907_8fb35d0450_65 = value_65
        value_67 = local_t2p_l2905_f27de97a05_60
        value_68 = local_t2p_l2906_b77548101b_63
        value_69 = local_t2p_l2907_8fb35d0450_65
        value_70 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_67, value_68, value_69, True, True)
        value_71 = local_t2p_l2907_8fb35d0450_65
        value_72 = value_71
        value_73 = value_72
        value_74 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_74
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_dom_client_mjs_t2p_fn_51652__e183ba42bb = False
def fn_chunk_react_dom_client_mjs_t2p_fn_51652__e183ba42bb(state, local_t2p_l3365_7063b1b2c3_0, local_t2p_l3366_581440afe5_1, local_t2p_l3367_be212fd8c5_2, local_t2p_l3368_dc984f49db_3, local_t2p_l3369_acfb73e2cc_4, _by_value=False):
    "Generated function: fn_chunk_react_dom_client_mjs_t2p_fn_51652__e183ba42bb"
    if not _by_value:
        local_t2p_l3365_7063b1b2c3_0 = local_t2p_l3365_7063b1b2c3_0._value if not local_t2p_l3365_7063b1b2c3_0._state else local_t2p_l3365_7063b1b2c3_0.get()
        local_t2p_l3369_acfb73e2cc_4 = local_t2p_l3369_acfb73e2cc_4._value if not local_t2p_l3369_acfb73e2cc_4._state else local_t2p_l3369_acfb73e2cc_4.get()
    global _linked_fn_chunk_react_dom_client_mjs_t2p_fn_51652__e183ba42bb, unit_4d89f1d7a209, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_fa6768f26563
    if not _linked_fn_chunk_react_dom_client_mjs_t2p_fn_51652__e183ba42bb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_chunk_react_dom_client_mjs_t2p_fn_51652__e183ba42bb = True
    try:
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "event", True, True)
        local_t2p_l3370_96cb4c03b2_6 = value_6
        value_8 = local_t2p_l3370_96cb4c03b2_6
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_8, value_9, True)
        value_11 = local_t2p_l3370_96cb4c03b2_6
        value_12 = local_t2p_l3369_acfb73e2cc_4
        value_13 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_12, "nativeEvent", True)
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_11, value_13, True)
        value_15 = local_t2p_l3370_96cb4c03b2_6
        value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_15, True)
        local_t2p_l3371_166bbca1dc_16 = value_16
        value_18 = local_t2p_l3371_166bbca1dc_16
        value_19 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_18, True)
        if value_19:
            value_21 = local_t2p_l3370_96cb4c03b2_6
            value_22 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_21, True)
            value_23 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_22, "stopPropagation", True)
            value_24 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_23, True)
            if value_24:
                value_26 = local_t2p_l3370_96cb4c03b2_6
                value_27 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_26, True)
                local_t2p_l3372_531656af22_27 = value_27
                value_29 = local_t2p_l3372_531656af22_27
                value_30 = "stopPropagation"
                value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_30,))
                value_32 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_29, value_31, True)
                local_t2p_l3373_b24b03fb94_32 = value_32
                value_34 = local_t2p_l3372_531656af22_27
                value_35 = local_t2p_l3373_b24b03fb94_32
                value_36 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_34, value_35, True)
                local_t2p_l3374_81d8bdd079_36 = value_36
                value_38 = local_t2p_l3374_81d8bdd079_36
                value_39 = local_t2p_l3372_531656af22_27
                value_40 = local_t2p_l3373_b24b03fb94_32
                value_41 = _Vector([], 0)
                local_t2p_l3375_6890180c13_41 = _Cell(value_41)
                value_43 = local_t2p_l3375_6890180c13_41
                value_44 = value_43
                value_45 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_38, value_39, value_40, value_44, True)
                value_46 = value_45
                value_25 = value_46
            else:
                value_47 = "unknown"
                value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_47,))
                value_49 = local_t2p_l3370_96cb4c03b2_6
                value_50 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_49, True)
                value_51 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_50, "cancelBubble", True)
                value_52 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_51, True)
                value_53 = value_52
                value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_53,))
                value_55 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_48, value_54, True)
                value_56 = not (value_55)
                value_57 = value_56
                value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_57,))
                local_t2p_l3376_4739abbcce_58 = value_58
                value_60 = local_t2p_l3376_4739abbcce_58
                value_61 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_60, True)
                if value_61:
                    value_63 = local_t2p_l3370_96cb4c03b2_6
                    value_64 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_63, True)
                    local_t2p_l3377_341d354dee_64 = value_64
                    value_66 = "cancelBubble"
                    value_67 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_66,))
                    local_t2p_l3378_58aed99cc7_67 = value_67
                    value_69 = 0.0
                    value_70 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_69,))
                    value_71 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_70, True)
                    value_72 = not (value_71)
                    value_73 = value_72
                    value_74 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_73,))
                    local_t2p_l3379_48cb190f7e_74 = value_74
                    value_76 = local_t2p_l3377_341d354dee_64
                    value_77 = local_t2p_l3378_58aed99cc7_67
                    value_78 = local_t2p_l3379_48cb190f7e_74
                    value_79 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_76, value_77, value_78, True, True)
                    value_80 = local_t2p_l3379_48cb190f7e_74
                    value_81 = value_80
                    value_82 = value_81
                    value_62 = value_82
                else:
                    value_83 = local_t2p_l3376_4739abbcce_58
                    value_62 = value_83
                value_84 = value_62
                value_25 = value_84
            value_85 = local_t2p_l3369_acfb73e2cc_4
            local_t2p_l3380_1cb33f4ac3_85 = value_85
            value_87 = "isPropagationStopped"
            value_88 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_87,))
            local_t2p_l3381_f96a8287c5_88 = value_88
            value_90 = local_t2p_l3365_7063b1b2c3_0
            value_91 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_90, True)
            local_t2p_l3382_7dea389c6c_91 = value_91
            value_93 = local_t2p_l3380_1cb33f4ac3_85
            value_94 = local_t2p_l3381_f96a8287c5_88
            value_95 = local_t2p_l3382_7dea389c6c_91
            value_96 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_93, value_94, value_95, True, True)
            value_97 = local_t2p_l3382_7dea389c6c_91
            value_98 = value_97
            value_99 = value_98
            value_100 = value_99
            value_20 = value_100
        else:
            value_101 = local_t2p_l3371_166bbca1dc_16
            value_20 = value_101
        value_102 = value_20
        value_103 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_103
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_dom_client_mjs_t2p_fn_57833__bd7fb8f87c = False
def fn_chunk_react_dom_client_mjs_t2p_fn_57833__bd7fb8f87c(state, local_t2p_l3494_afe5863b8a_0, local_t2p_l3495_dbe1d9045a_1, local_t2p_l3496_5edcf3939f_2, local_t2p_l3497_dbeb274dfe_3, local_t2p_l3498_c54e159bfa_4, local_t2p_l3499_8388715c64_5, local_t2p_l3500_b6a3384e51_6, local_t2p_l3501_7d55688a56_7, local_t2p_l3502_b90e8677f0_8, local_t2p_l3503_b2e1ac67d3_9, local_t2p_l3504_3c974b26ad_10, local_t2p_l3505_0ef5cbbeff_11, local_t2p_l3506_929d39f650_12, local_t2p_l3507_bf992c9323_13, _by_value=False):
    "Generated function: fn_chunk_react_dom_client_mjs_t2p_fn_57833__bd7fb8f87c"
    if not _by_value:
        local_t2p_l3494_afe5863b8a_0 = local_t2p_l3494_afe5863b8a_0._value if not local_t2p_l3494_afe5863b8a_0._state else local_t2p_l3494_afe5863b8a_0.get()
        local_t2p_l3495_dbe1d9045a_1 = local_t2p_l3495_dbe1d9045a_1._value if not local_t2p_l3495_dbe1d9045a_1._state else local_t2p_l3495_dbe1d9045a_1.get()
        local_t2p_l3496_5edcf3939f_2 = local_t2p_l3496_5edcf3939f_2._value if not local_t2p_l3496_5edcf3939f_2._state else local_t2p_l3496_5edcf3939f_2.get()
        local_t2p_l3497_dbeb274dfe_3 = local_t2p_l3497_dbeb274dfe_3._value if not local_t2p_l3497_dbeb274dfe_3._state else local_t2p_l3497_dbeb274dfe_3.get()
        local_t2p_l3498_c54e159bfa_4 = local_t2p_l3498_c54e159bfa_4._value if not local_t2p_l3498_c54e159bfa_4._state else local_t2p_l3498_c54e159bfa_4.get()
        local_t2p_l3499_8388715c64_5 = local_t2p_l3499_8388715c64_5._value if not local_t2p_l3499_8388715c64_5._state else local_t2p_l3499_8388715c64_5.get()
        local_t2p_l3500_b6a3384e51_6 = local_t2p_l3500_b6a3384e51_6._value if not local_t2p_l3500_b6a3384e51_6._state else local_t2p_l3500_b6a3384e51_6.get()
        local_t2p_l3501_7d55688a56_7 = local_t2p_l3501_7d55688a56_7._value if not local_t2p_l3501_7d55688a56_7._state else local_t2p_l3501_7d55688a56_7.get()
        local_t2p_l3507_bf992c9323_13 = local_t2p_l3507_bf992c9323_13._value if not local_t2p_l3507_bf992c9323_13._state else local_t2p_l3507_bf992c9323_13.get()
    global _linked_fn_chunk_react_dom_client_mjs_t2p_fn_57833__bd7fb8f87c, unit_51fda80c043a, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_chunk_react_dom_client_mjs_t2p_fn_57833__bd7fb8f87c:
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
        _linked_fn_chunk_react_dom_client_mjs_t2p_fn_57833__bd7fb8f87c = True
    try:
        value_15 = local_t2p_l3501_7d55688a56_7
        value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_15, True)
        value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_16, True)
        if value_17:
            value_18 = "compositionend"
            value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_18,))
            value_20 = local_t2p_l3506_929d39f650_12._value if not local_t2p_l3506_929d39f650_12._state else local_t2p_l3506_929d39f650_12.get()
            value_21 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_19, value_20, True)
            value_22 = value_21
            value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_22,))
            local_t2p_l3508_14f6fda606_23 = value_23
            value_25 = local_t2p_l3508_14f6fda606_23
            value_26 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_25, True)
            if value_26:
                value_28 = local_t2p_l3508_14f6fda606_23
                value_27 = value_28
            else:
                value_29 = local_t2p_l3498_c54e159bfa_4
                value_30 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_29, True)
                value_31 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_30, True)
                value_32 = not (value_31)
                value_33 = value_32
                value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_33,))
                local_t2p_l3509_788933d7f7_34 = value_34
                value_36 = local_t2p_l3509_788933d7f7_34
                value_37 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_36, True)
                if value_37:
                    value_39 = local_t2p_l3500_b6a3384e51_6
                    value_40 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_39, True)
                    value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    def value_42():
                        nonlocal local_t2p_l3494_afe5863b8a_0, local_t2p_l3495_dbe1d9045a_1, local_t2p_l3496_5edcf3939f_2, local_t2p_l3497_dbeb274dfe_3, local_t2p_l3498_c54e159bfa_4, local_t2p_l3499_8388715c64_5, local_t2p_l3500_b6a3384e51_6, local_t2p_l3501_7d55688a56_7, local_t2p_l3507_bf992c9323_13
                        value_43 = local_t2p_l3506_929d39f650_12._value if not local_t2p_l3506_929d39f650_12._state else local_t2p_l3506_929d39f650_12.get()
                        value_44 = _Cell(value_43)
                        value_45 = local_t2p_l3507_bf992c9323_13
                        value_46 = _Cell(value_45)
                        value_47 = _Vector([value_44, value_46], 2)
                        local_t2p_l3510_586e24daff_47 = _Cell(value_47)
                        value_49 = local_t2p_l3510_586e24daff_47
                        value_50 = value_49
                        return value_50
                    value_51 = value_42()
                    value_52 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_40, value_41, value_51, "isFallbackCompositionEnd", True, True)
                    value_38 = value_52
                else:
                    value_53 = local_t2p_l3509_788933d7f7_34
                    value_38 = value_53
                value_54 = value_38
                value_27 = value_54
            value_55 = value_27
            value_56 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_55, True)
            if value_56:
                def value_58():
                    nonlocal local_t2p_l3494_afe5863b8a_0, local_t2p_l3495_dbe1d9045a_1, local_t2p_l3496_5edcf3939f_2, local_t2p_l3497_dbeb274dfe_3, local_t2p_l3498_c54e159bfa_4, local_t2p_l3499_8388715c64_5, local_t2p_l3500_b6a3384e51_6, local_t2p_l3501_7d55688a56_7, local_t2p_l3507_bf992c9323_13
                    value_59 = local_t2p_l3497_dbeb274dfe_3
                    value_60 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_59, True)
                    value_61 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    value_62 = _Vector([], 0)
                    local_t2p_l3511_9738c226ab_62 = _Cell(value_62)
                    value_64 = local_t2p_l3511_9738c226ab_62
                    value_65 = value_64
                    value_66 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_60, value_61, value_65, "getData", True, True)
                    local_t2p_l3512_a2e7c0e192_66 = value_66
                    value_68 = local_t2p_l3512_a2e7c0e192_66
                    local_t2p_l3506_929d39f650_12._value = value_68
                    local_t2p_l3506_929d39f650_12._state = 0
                    value_69 = local_t2p_l3512_a2e7c0e192_66
                    value_70 = value_69
                    return value_70
                value_71 = value_58()
                value_72 = value_71
                def value_73():
                    nonlocal local_t2p_l3494_afe5863b8a_0, local_t2p_l3495_dbe1d9045a_1, local_t2p_l3496_5edcf3939f_2, local_t2p_l3497_dbeb274dfe_3, local_t2p_l3498_c54e159bfa_4, local_t2p_l3499_8388715c64_5, local_t2p_l3500_b6a3384e51_6, local_t2p_l3501_7d55688a56_7, local_t2p_l3507_bf992c9323_13
                    value_74 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                    local_t2p_l3513_0910ba6052_74 = value_74
                    value_76 = local_t2p_l3494_afe5863b8a_0
                    value_77 = local_t2p_l3513_0910ba6052_74
                    value_78 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_76, value_77, True)
                    value_79 = local_t2p_l3513_0910ba6052_74
                    value_80 = value_79
                    value_81 = value_80
                    local_t2p_l3514_2caed95f5c_81 = value_81
                    value_83 = local_t2p_l3495_dbe1d9045a_1
                    value_84 = local_t2p_l3514_2caed95f5c_81
                    value_85 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_83, value_84, True)
                    value_86 = local_t2p_l3514_2caed95f5c_81
                    value_87 = value_86
                    value_88 = value_87
                    local_t2p_l3515_b4677c6b58_88 = value_88
                    value_90 = local_t2p_l3496_5edcf3939f_2
                    value_91 = local_t2p_l3515_b4677c6b58_88
                    value_92 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_90, value_91, True)
                    value_93 = local_t2p_l3515_b4677c6b58_88
                    value_94 = value_93
                    return value_94
                value_95 = value_73()
                value_96 = value_95
                def value_97():
                    nonlocal local_t2p_l3494_afe5863b8a_0, local_t2p_l3495_dbe1d9045a_1, local_t2p_l3496_5edcf3939f_2, local_t2p_l3497_dbeb274dfe_3, local_t2p_l3498_c54e159bfa_4, local_t2p_l3499_8388715c64_5, local_t2p_l3500_b6a3384e51_6, local_t2p_l3501_7d55688a56_7, local_t2p_l3507_bf992c9323_13
                    value_98 = 1.0
                    value_99 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_98,))
                    value_100 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_99, True)
                    value_101 = not (value_100)
                    value_102 = value_101
                    value_103 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_102,))
                    local_t2p_l3516_e07b388e01_103 = value_103
                    value_105 = local_t2p_l3501_7d55688a56_7
                    value_106 = local_t2p_l3516_e07b388e01_103
                    value_107 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_105, value_106, True)
                    value_108 = local_t2p_l3516_e07b388e01_103
                    value_109 = value_108
                    return value_109
                value_110 = value_97()
                value_111 = value_110
                value_112 = local_t2p_l3506_929d39f650_12._value if not local_t2p_l3506_929d39f650_12._state else local_t2p_l3506_929d39f650_12.get()
                value_113 = value_112
                value_57 = value_113
            else:
                value_114 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                value_57 = value_114
            raise _Return(value_57)
        else:
            pass
        value_115 = local_t2p_l3506_929d39f650_12._value if not local_t2p_l3506_929d39f650_12._state else local_t2p_l3506_929d39f650_12.get()
        local_t2p_l3517_1f7079b303_115 = value_115
        local_t2p_l3518_28d777ea8c_116 = 4
        value_118 = None
        try:
            try:
                value_120 = local_t2p_l3518_28d777ea8c_116
                value_121 = value_120 == 4
                value_122 = value_121
                if value_121:
                    value_123 = local_t2p_l3517_1f7079b303_115
                    value_124 = "paste"
                    value_125 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_124,))
                    value_126 = _storage._equal_e18b50ad06c684(value_123, value_125)
                    value_122 = value_126
                if value_122:
                    def value_127():
                        nonlocal local_t2p_l3494_afe5863b8a_0, local_t2p_l3495_dbe1d9045a_1, local_t2p_l3496_5edcf3939f_2, local_t2p_l3497_dbeb274dfe_3, local_t2p_l3498_c54e159bfa_4, local_t2p_l3499_8388715c64_5, local_t2p_l3500_b6a3384e51_6, local_t2p_l3501_7d55688a56_7, local_t2p_l3507_bf992c9323_13, local_t2p_l3518_28d777ea8c_116
                        local_t2p_l3518_28d777ea8c_116 = 0
                    value_127()
                else:
                    pass
                value_128 = local_t2p_l3518_28d777ea8c_116
                value_129 = value_128 == 4
                value_130 = value_129
                if value_129:
                    value_131 = local_t2p_l3517_1f7079b303_115
                    value_132 = "keypress"
                    value_133 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_132,))
                    value_134 = _storage._equal_e18b50ad06c684(value_131, value_133)
                    value_130 = value_134
                if value_130:
                    def value_135():
                        nonlocal local_t2p_l3494_afe5863b8a_0, local_t2p_l3495_dbe1d9045a_1, local_t2p_l3496_5edcf3939f_2, local_t2p_l3497_dbeb274dfe_3, local_t2p_l3498_c54e159bfa_4, local_t2p_l3499_8388715c64_5, local_t2p_l3500_b6a3384e51_6, local_t2p_l3501_7d55688a56_7, local_t2p_l3507_bf992c9323_13, local_t2p_l3518_28d777ea8c_116
                        local_t2p_l3518_28d777ea8c_116 = 1
                    value_135()
                else:
                    pass
                value_136 = local_t2p_l3518_28d777ea8c_116
                value_137 = value_136 == 4
                value_138 = value_137
                if value_137:
                    value_139 = local_t2p_l3517_1f7079b303_115
                    value_140 = "compositionend"
                    value_141 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_140,))
                    value_142 = _storage._equal_e18b50ad06c684(value_139, value_141)
                    value_138 = value_142
                if value_138:
                    def value_143():
                        nonlocal local_t2p_l3494_afe5863b8a_0, local_t2p_l3495_dbe1d9045a_1, local_t2p_l3496_5edcf3939f_2, local_t2p_l3497_dbeb274dfe_3, local_t2p_l3498_c54e159bfa_4, local_t2p_l3499_8388715c64_5, local_t2p_l3500_b6a3384e51_6, local_t2p_l3501_7d55688a56_7, local_t2p_l3507_bf992c9323_13, local_t2p_l3518_28d777ea8c_116
                        local_t2p_l3518_28d777ea8c_116 = 2
                    value_143()
                else:
                    pass
                value_144 = local_t2p_l3518_28d777ea8c_116
                value_145 = value_144 == 4
                if value_145:
                    def value_146():
                        nonlocal local_t2p_l3494_afe5863b8a_0, local_t2p_l3495_dbe1d9045a_1, local_t2p_l3496_5edcf3939f_2, local_t2p_l3497_dbeb274dfe_3, local_t2p_l3498_c54e159bfa_4, local_t2p_l3499_8388715c64_5, local_t2p_l3500_b6a3384e51_6, local_t2p_l3501_7d55688a56_7, local_t2p_l3507_bf992c9323_13, local_t2p_l3518_28d777ea8c_116
                        local_t2p_l3518_28d777ea8c_116 = 3
                    value_146()
                else:
                    pass
                value_147 = local_t2p_l3518_28d777ea8c_116
                value_148 = value_147 <= 0
                if value_148:
                    def value_149():
                        nonlocal local_t2p_l3494_afe5863b8a_0, local_t2p_l3495_dbe1d9045a_1, local_t2p_l3496_5edcf3939f_2, local_t2p_l3497_dbeb274dfe_3, local_t2p_l3498_c54e159bfa_4, local_t2p_l3499_8388715c64_5, local_t2p_l3500_b6a3384e51_6, local_t2p_l3501_7d55688a56_7, local_t2p_l3507_bf992c9323_13, local_t2p_l3518_28d777ea8c_116
                        value_150 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                        raise _Return(value_150)
                    value_149()
                else:
                    pass
                value_151 = local_t2p_l3518_28d777ea8c_116
                value_152 = value_151 <= 1
                if value_152:
                    def value_153():
                        nonlocal local_t2p_l3494_afe5863b8a_0, local_t2p_l3495_dbe1d9045a_1, local_t2p_l3496_5edcf3939f_2, local_t2p_l3497_dbeb274dfe_3, local_t2p_l3498_c54e159bfa_4, local_t2p_l3499_8388715c64_5, local_t2p_l3500_b6a3384e51_6, local_t2p_l3501_7d55688a56_7, local_t2p_l3507_bf992c9323_13, local_t2p_l3518_28d777ea8c_116
                        value_154 = local_t2p_l3507_bf992c9323_13
                        value_155 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_154, "ctrlKey", True)
                        local_t2p_l3519_dbdc835dd2_155 = _Cell(value_155)
                        while True:
                            value_157 = True
                            if not value_157:
                                break
                            try:
                                value_158 = local_t2p_l3519_dbdc835dd2_155._value if not local_t2p_l3519_dbdc835dd2_155._state else local_t2p_l3519_dbdc835dd2_155.get()
                                value_159 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_158, True)
                                value_160 = not (value_159)
                                if value_160:
                                    value_161 = local_t2p_l3507_bf992c9323_13
                                    value_162 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_161, "altKey", True)
                                    local_t2p_l3519_dbdc835dd2_155._value = value_162
                                    local_t2p_l3519_dbdc835dd2_155._state = 0
                                else:
                                    raise _Break()
                                value_163 = local_t2p_l3519_dbdc835dd2_155._value if not local_t2p_l3519_dbdc835dd2_155._state else local_t2p_l3519_dbdc835dd2_155.get()
                                value_164 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_163, True)
                                value_165 = not (value_164)
                                if value_165:
                                    value_166 = local_t2p_l3507_bf992c9323_13
                                    value_167 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_166, "metaKey", True)
                                    local_t2p_l3519_dbdc835dd2_155._value = value_167
                                    local_t2p_l3519_dbdc835dd2_155._state = 0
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
                        value_168 = local_t2p_l3519_dbdc835dd2_155._value if not local_t2p_l3519_dbdc835dd2_155._state else local_t2p_l3519_dbdc835dd2_155.get()
                        value_169 = value_168
                        value_170 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_169, True)
                        value_171 = not (value_170)
                        value_172 = value_171
                        value_173 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_172,))
                        local_t2p_l3520_c02420ab6d_173 = value_173
                        value_175 = local_t2p_l3520_c02420ab6d_173
                        value_176 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_175, True)
                        if value_176:
                            value_178 = local_t2p_l3520_c02420ab6d_173
                            value_177 = value_178
                        else:
                            value_179 = local_t2p_l3507_bf992c9323_13
                            value_180 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_179, "ctrlKey", True)
                            local_t2p_l3521_fb1c2e12e7_180 = value_180
                            value_182 = local_t2p_l3521_fb1c2e12e7_180
                            value_183 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_182, True)
                            if value_183:
                                value_185 = local_t2p_l3507_bf992c9323_13
                                value_186 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_185, "altKey", True)
                                value_184 = value_186
                            else:
                                value_187 = local_t2p_l3521_fb1c2e12e7_180
                                value_184 = value_187
                            value_188 = value_184
                            value_177 = value_188
                        value_189 = value_177
                        value_190 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_189, True)
                        if value_190:
                            value_191 = local_t2p_l3507_bf992c9323_13
                            value_192 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_191, "char", True)
                            local_t2p_l3522_5f6410ea34_192 = value_192
                            value_194 = local_t2p_l3522_5f6410ea34_192
                            value_195 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_194, True)
                            if value_195:
                                value_197 = 1.0
                                value_198 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_197,))
                                value_199 = local_t2p_l3507_bf992c9323_13
                                value_200 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_199, "char", True)
                                value_201 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_200, "length", True)
                                value_202 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_198, value_201, "Lt", True)
                                value_203 = value_202
                                value_204 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_203,))
                                value_196 = value_204
                            else:
                                value_205 = local_t2p_l3522_5f6410ea34_192
                                value_196 = value_205
                            value_206 = value_196
                            value_207 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_206, True)
                            if value_207:
                                value_208 = local_t2p_l3507_bf992c9323_13
                                value_209 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_208, "char", True)
                                raise _Return(value_209)
                            else:
                                pass
                            value_210 = local_t2p_l3507_bf992c9323_13
                            value_211 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_210, "which", True)
                            value_212 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_211, True)
                            if value_212:
                                value_213 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "String", True, True)
                                local_t2p_l3523_aace615779_213 = value_213
                                value_215 = local_t2p_l3523_aace615779_213
                                value_216 = "fromCharCode"
                                value_217 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_216,))
                                value_218 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_215, value_217, True)
                                local_t2p_l3524_05413d4bbe_218 = value_218
                                value_220 = local_t2p_l3523_aace615779_213
                                value_221 = local_t2p_l3524_05413d4bbe_218
                                value_222 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_220, value_221, True)
                                local_t2p_l3525_593b4fd010_222 = value_222
                                value_224 = local_t2p_l3525_593b4fd010_222
                                value_225 = local_t2p_l3523_aace615779_213
                                value_226 = local_t2p_l3524_05413d4bbe_218
                                value_227 = local_t2p_l3507_bf992c9323_13
                                value_228 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_227, "which", True)
                                value_229 = _Cell(value_228)
                                value_230 = _Vector([value_229], 1)
                                local_t2p_l3526_27624fa03f_230 = _Cell(value_230)
                                value_232 = local_t2p_l3526_27624fa03f_230
                                value_233 = value_232
                                value_234 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_224, value_225, value_226, value_233, True)
                                value_235 = value_234
                                raise _Return(value_235)
                            else:
                                pass
                        else:
                            pass
                        value_236 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                        raise _Return(value_236)
                    value_153()
                else:
                    pass
                value_237 = local_t2p_l3518_28d777ea8c_116
                value_238 = value_237 <= 2
                if value_238:
                    def value_239():
                        nonlocal local_t2p_l3494_afe5863b8a_0, local_t2p_l3495_dbe1d9045a_1, local_t2p_l3496_5edcf3939f_2, local_t2p_l3497_dbeb274dfe_3, local_t2p_l3498_c54e159bfa_4, local_t2p_l3499_8388715c64_5, local_t2p_l3500_b6a3384e51_6, local_t2p_l3501_7d55688a56_7, local_t2p_l3507_bf992c9323_13, local_t2p_l3518_28d777ea8c_116
                        value_240 = local_t2p_l3499_8388715c64_5
                        value_241 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_240, True)
                        local_t2p_l3527_7d4eef1602_241 = value_241
                        value_243 = local_t2p_l3527_7d4eef1602_241
                        value_244 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_243, True)
                        if value_244:
                            value_246 = "ko"
                            value_247 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_246,))
                            value_248 = local_t2p_l3507_bf992c9323_13
                            value_249 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_248, "locale", True)
                            value_250 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_247, value_249, True)
                            value_251 = not (value_250)
                            value_252 = value_251
                            value_253 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_252,))
                            value_245 = value_253
                        else:
                            value_254 = local_t2p_l3527_7d4eef1602_241
                            value_245 = value_254
                        value_255 = value_245
                        value_256 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_255, True)
                        if value_256:
                            value_258 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                            value_257 = value_258
                        else:
                            value_259 = local_t2p_l3507_bf992c9323_13
                            value_260 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_259, "data", True)
                            value_257 = value_260
                        raise _Return(value_257)
                    value_239()
                else:
                    pass
                value_261 = local_t2p_l3518_28d777ea8c_116
                value_262 = value_261 <= 3
                if value_262:
                    def value_263():
                        nonlocal local_t2p_l3494_afe5863b8a_0, local_t2p_l3495_dbe1d9045a_1, local_t2p_l3496_5edcf3939f_2, local_t2p_l3497_dbeb274dfe_3, local_t2p_l3498_c54e159bfa_4, local_t2p_l3499_8388715c64_5, local_t2p_l3500_b6a3384e51_6, local_t2p_l3501_7d55688a56_7, local_t2p_l3507_bf992c9323_13, local_t2p_l3518_28d777ea8c_116
                        value_264 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                        raise _Return(value_264)
                    value_263()
                else:
                    pass
            except _Thrown as value_119:
                if value_119.type_key == "_exception_80ecba887095da":
                    local_t2p_l3528_9cb06596b3_264 = _Cell(value_119.value)
                else:
                    raise
        except BaseException as value_119:
            value_118 = value_119
        if not isinstance(value_118, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_118):
                    pass
            except BaseException as value_119:
                value_118 = value_119
        if value_118 is not None:
            raise value_118
        value_266 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_266)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_dom_client_mjs_t2p_fn_59416__f361bfeeb7 = False
def fn_chunk_react_dom_client_mjs_t2p_fn_59416__f361bfeeb7(state, local_t2p_l3607_937cb7ac0a_0, local_t2p_l3608_f134c9349f_1, local_t2p_l3609_e91a0c825a_2, local_t2p_l3610_62dade459a_3, local_t2p_l3611_5ec9bcf85d_4, local_t2p_l3612_339e56eea8_5, local_t2p_l3613_08e2632442_6, _by_value=False):
    "Generated function: fn_chunk_react_dom_client_mjs_t2p_fn_59416__f361bfeeb7"
    if not _by_value:
        local_t2p_l3607_937cb7ac0a_0 = local_t2p_l3607_937cb7ac0a_0._value if not local_t2p_l3607_937cb7ac0a_0._state else local_t2p_l3607_937cb7ac0a_0.get()
        local_t2p_l3608_f134c9349f_1 = local_t2p_l3608_f134c9349f_1._value if not local_t2p_l3608_f134c9349f_1._state else local_t2p_l3608_f134c9349f_1.get()
        local_t2p_l3613_08e2632442_6 = local_t2p_l3613_08e2632442_6._value if not local_t2p_l3613_08e2632442_6._state else local_t2p_l3613_08e2632442_6.get()
    global _linked_fn_chunk_react_dom_client_mjs_t2p_fn_59416__f361bfeeb7, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn_chunk_react_dom_client_mjs_t2p_fn_59416__f361bfeeb7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_chunk_react_dom_client_mjs_t2p_fn_59416__f361bfeeb7 = True
    try:
        value_8 = local_t2p_l3608_f134c9349f_1
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_8, True)
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_11 = local_t2p_l3607_937cb7ac0a_0
        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_11, True)
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_14 = local_t2p_l3613_08e2632442_6
        value_15 = _Cell(value_14)
        value_16 = _Vector([value_15], 1)
        local_t2p_l3614_5a9ae36de9_16 = _Cell(value_16)
        value_18 = local_t2p_l3614_5a9ae36de9_16
        value_19 = value_18
        value_20 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_12, value_13, value_19, "getNodeFromInstance", True, True)
        value_21 = _Cell(value_20)
        value_22 = _Vector([value_21], 1)
        local_t2p_l3615_762fe5fef4_22 = _Cell(value_22)
        value_24 = local_t2p_l3615_762fe5fef4_22
        value_25 = value_24
        value_26 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_9, value_10, value_25, "updateValueIfChanged", True, True)
        value_27 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_26, True)
        if value_27:
            value_28 = local_t2p_l3613_08e2632442_6
            return value_28
        else:
            pass
        value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_29
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_dom_client_mjs_t2p_fn_60418__0faf5237ca = False
def fn_chunk_react_dom_client_mjs_t2p_fn_60418__0faf5237ca(state, local_t2p_l3653_2b8f7e346e_0, local_t2p_l3654_2f1269a62e_1, local_t2p_l3655_68ca2845a2_2, local_t2p_l3656_2b9d6fabb8_3, local_t2p_l3657_ea21d5970f_4, local_t2p_l3658_b1abc3f158_5, local_t2p_l3659_0fe7a21bfe_6, local_t2p_l3660_1d5d4ce995_7, local_t2p_l3661_4dc90b18b4_8, local_t2p_l3662_61f7a59b07_9, local_t2p_l3663_d4fa74798b_10, _by_value=False):
    "Generated function: fn_chunk_react_dom_client_mjs_t2p_fn_60418__0faf5237ca"
    if not _by_value:
        local_t2p_l3653_2b8f7e346e_0 = local_t2p_l3653_2b8f7e346e_0._value if not local_t2p_l3653_2b8f7e346e_0._state else local_t2p_l3653_2b8f7e346e_0.get()
        local_t2p_l3654_2f1269a62e_1 = local_t2p_l3654_2f1269a62e_1._value if not local_t2p_l3654_2f1269a62e_1._state else local_t2p_l3654_2f1269a62e_1.get()
        local_t2p_l3655_68ca2845a2_2 = local_t2p_l3655_68ca2845a2_2._value if not local_t2p_l3655_68ca2845a2_2._state else local_t2p_l3655_68ca2845a2_2.get()
        local_t2p_l3656_2b9d6fabb8_3 = local_t2p_l3656_2b9d6fabb8_3._value if not local_t2p_l3656_2b9d6fabb8_3._state else local_t2p_l3656_2b9d6fabb8_3.get()
        local_t2p_l3657_ea21d5970f_4 = local_t2p_l3657_ea21d5970f_4._value if not local_t2p_l3657_ea21d5970f_4._state else local_t2p_l3657_ea21d5970f_4.get()
        local_t2p_l3658_b1abc3f158_5 = local_t2p_l3658_b1abc3f158_5._value if not local_t2p_l3658_b1abc3f158_5._state else local_t2p_l3658_b1abc3f158_5.get()
        local_t2p_l3663_d4fa74798b_10 = local_t2p_l3663_d4fa74798b_10._value if not local_t2p_l3663_d4fa74798b_10._state else local_t2p_l3663_d4fa74798b_10.get()
    global _linked_fn_chunk_react_dom_client_mjs_t2p_fn_60418__0faf5237ca, unit_51fda80c043a, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_chunk_react_dom_client_mjs_t2p_fn_60418__0faf5237ca:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_chunk_react_dom_client_mjs_t2p_fn_60418__0faf5237ca = True
    try:
        value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "dispatchQueue", True, True)
        local_t2p_l3664_a724dc8c4a_12 = value_12
        value_14 = local_t2p_l3664_a724dc8c4a_12
        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_16 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_14, value_15, True)
        value_17 = "value"
        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_17,))
        value_19 = local_t2p_l3663_d4fa74798b_10
        value_20 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_19, "propertyName", True)
        value_21 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_18, value_20, True)
        value_22 = value_21
        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_22,))
        local_t2p_l3665_f8ee80272b_23 = value_23
        value_25 = local_t2p_l3665_f8ee80272b_23
        value_26 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_25, True)
        if value_26:
            value_28 = local_t2p_l3658_b1abc3f158_5
            value_29 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_28, True)
            value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_31 = local_t2p_l3656_2b9d6fabb8_3
            value_32 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_31, True)
            value_33 = _Cell(value_32)
            value_34 = _Vector([value_33], 1)
            local_t2p_l3666_d766a83b77_34 = _Cell(value_34)
            value_36 = local_t2p_l3666_d766a83b77_34
            value_37 = value_36
            value_38 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_29, value_30, value_37, "getInstIfValueChanged", True, True)
            value_27 = value_38
        else:
            value_39 = local_t2p_l3665_f8ee80272b_23
            value_27 = value_39
        value_40 = value_27
        value_41 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_40, True)
        if value_41:
            value_42 = local_t2p_l3664_a724dc8c4a_12
            value_43 = _Vector([], 0)
            local_t2p_l3667_cfeaf7a61b_43 = _Cell(value_43)
            value_45 = local_t2p_l3667_cfeaf7a61b_43
            value_46 = value_45
            value_47 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_46, True)
            value_48 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_42, value_47, True)
            value_49 = local_t2p_l3655_68ca2845a2_2
            value_50 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_49, True)
            value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_52 = local_t2p_l3664_a724dc8c4a_12
            value_53 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_52, True)
            value_54 = _Cell(value_53)
            value_55 = local_t2p_l3656_2b9d6fabb8_3
            value_56 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_55, True)
            value_57 = _Cell(value_56)
            value_58 = local_t2p_l3663_d4fa74798b_10
            value_59 = _Cell(value_58)
            value_60 = local_t2p_l3653_2b8f7e346e_0
            value_61 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_60, True)
            value_62 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_63 = local_t2p_l3663_d4fa74798b_10
            value_64 = _Cell(value_63)
            value_65 = _Vector([value_64], 1)
            local_t2p_l3668_17c4249efd_65 = _Cell(value_65)
            value_67 = local_t2p_l3668_17c4249efd_65
            value_68 = value_67
            value_69 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_61, value_62, value_68, "getEventTarget", True, True)
            value_70 = _Cell(value_69)
            value_71 = _Vector([value_54, value_57, value_59, value_70], 4)
            local_t2p_l3669_28d9a25999_71 = _Cell(value_71)
            value_73 = local_t2p_l3669_28d9a25999_71
            value_74 = value_73
            value_75 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_50, value_51, value_74, "createAndAccumulateChangeEvent", True, True)
            value_76 = local_t2p_l3654_2f1269a62e_1
            value_77 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_76, True)
            value_78 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_79 = local_t2p_l3657_ea21d5970f_4
            value_80 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_79, True)
            value_81 = _Cell(value_80)
            value_82 = local_t2p_l3664_a724dc8c4a_12
            value_83 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_82, True)
            value_84 = _Cell(value_83)
            value_85 = _Vector([value_81, value_84], 2)
            local_t2p_l3670_662bef432c_85 = _Cell(value_85)
            value_87 = local_t2p_l3670_662bef432c_85
            value_88 = value_87
            value_89 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_77, value_78, value_88, "batchedUpdates$1", True, True)
        else:
            pass
        value_90 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_90
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_dom_client_mjs_t2p_call_7635_a8661db237 = False
def fn_chunk_react_dom_client_mjs_t2p_call_7635_a8661db237(state, local_t2p_l4756_fbf159bf75_0, local_t2p_l4757_3b8aab83e2_1, local_t2p_l4758_06e522fa6f_2, local_t2p_l4759_5b1593738d_3, local_t2p_l4760_d9c094409b_4, _by_value=False):
    "Generated function: fn_chunk_react_dom_client_mjs_t2p_call_7635_a8661db237"
    if not _by_value:
        local_t2p_l4756_fbf159bf75_0 = local_t2p_l4756_fbf159bf75_0._value if not local_t2p_l4756_fbf159bf75_0._state else local_t2p_l4756_fbf159bf75_0.get()
        local_t2p_l4757_3b8aab83e2_1 = local_t2p_l4757_3b8aab83e2_1._value if not local_t2p_l4757_3b8aab83e2_1._state else local_t2p_l4757_3b8aab83e2_1.get()
        local_t2p_l4758_06e522fa6f_2 = local_t2p_l4758_06e522fa6f_2._value if not local_t2p_l4758_06e522fa6f_2._state else local_t2p_l4758_06e522fa6f_2.get()
        local_t2p_l4759_5b1593738d_3 = local_t2p_l4759_5b1593738d_3._value if not local_t2p_l4759_5b1593738d_3._state else local_t2p_l4759_5b1593738d_3.get()
        local_t2p_l4760_d9c094409b_4 = local_t2p_l4760_d9c094409b_4._value if not local_t2p_l4760_d9c094409b_4._state else local_t2p_l4760_d9c094409b_4.get()
    global _linked_fn_chunk_react_dom_client_mjs_t2p_call_7635_a8661db237, unit_51fda80c043a, unit_ad57357c5add
    if not _linked_fn_chunk_react_dom_client_mjs_t2p_call_7635_a8661db237:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.apps.web.bootstrap.chunk_react_dom_client_9b75e67564.functions import part_c as unit_ad57357c5add
        _linked_fn_chunk_react_dom_client_mjs_t2p_call_7635_a8661db237 = True
    try:
        value_6 = local_t2p_l4756_fbf159bf75_0
        value_7 = local_t2p_l4760_d9c094409b_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l4757_3b8aab83e2_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l4758_06e522fa6f_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l4759_5b1593738d_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l4760_d9c094409b_4
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 0.0, True)
        value_17 = _Cell(value_16)
        value_18 = local_t2p_l4760_d9c094409b_4
        value_19 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_18, 1.0, True)
        value_20 = local_t2p_l4760_d9c094409b_4
        value_21 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_20, 2.0, True)
        value_22 = local_t2p_l4760_d9c094409b_4
        value_23 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_22, 3.0, True)
        value_24 = unit_ad57357c5add.fn_chunk_react_dom_client_mjs_t2p_fn_76354__b08781926e(state, value_6, value_8, value_10, value_12, value_14, value_17, value_19, value_21, value_23, True)
        return value_24
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_dom_client_mjs_t2p_fn_76500__11f964412f = False
def fn_chunk_react_dom_client_mjs_t2p_fn_76500__11f964412f(state, local_t2p_l4761_1f2975405b_0, local_t2p_l4762_4204b36b28_1, local_t2p_l4763_8a36ba3496_2, local_t2p_l4764_cb65c19c18_3, local_t2p_l4765_50a1fab8c4_4, local_t2p_l4766_0d75e8f860_5, local_t2p_l4767_488ff1d5f4_6, local_t2p_l4768_8517143f58_7, _by_value=False):
    "Generated function: fn_chunk_react_dom_client_mjs_t2p_fn_76500__11f964412f"
    if not _by_value:
        local_t2p_l4761_1f2975405b_0 = local_t2p_l4761_1f2975405b_0._value if not local_t2p_l4761_1f2975405b_0._state else local_t2p_l4761_1f2975405b_0.get()
        local_t2p_l4767_488ff1d5f4_6 = local_t2p_l4767_488ff1d5f4_6._value if not local_t2p_l4767_488ff1d5f4_6._state else local_t2p_l4767_488ff1d5f4_6.get()
        local_t2p_l4768_8517143f58_7 = local_t2p_l4768_8517143f58_7._value if not local_t2p_l4768_8517143f58_7._state else local_t2p_l4768_8517143f58_7.get()
    global _linked_fn_chunk_react_dom_client_mjs_t2p_fn_76500__11f964412f, unit_4d89f1d7a209, unit_978244ecfe9e, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_chunk_react_dom_client_mjs_t2p_fn_76500__11f964412f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_chunk_react_dom_client_mjs_t2p_fn_76500__11f964412f = True
    try:
        value_9 = local_t2p_l4761_1f2975405b_0
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_9, True)
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_12 = 6.0
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_12,))
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l4766_0d75e8f860_5._value if not local_t2p_l4766_0d75e8f860_5._state else local_t2p_l4766_0d75e8f860_5.get()
        value_16 = _Cell(value_15)
        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        value_18 = _Cell(value_17)
        value_19 = local_t2p_l4767_488ff1d5f4_6
        value_20 = _Cell(value_19)
        value_21 = _Vector([value_14, value_16, value_18, value_20], 4)
        local_t2p_l4769_48bb153985_21 = _Cell(value_21)
        value_23 = local_t2p_l4769_48bb153985_21
        value_24 = value_23
        value_25 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_10, value_11, value_24, "createFiberImplClass", True, True)
        local_t2p_l4770_d7f557a777_25 = value_25
        value_27 = local_t2p_l4770_d7f557a777_25
        local_t2p_l4766_0d75e8f860_5._value = value_27
        local_t2p_l4766_0d75e8f860_5._state = 0
        value_28 = local_t2p_l4770_d7f557a777_25
        value_29 = value_28
        value_30 = value_29
        value_31 = local_t2p_l4766_0d75e8f860_5._value if not local_t2p_l4766_0d75e8f860_5._state else local_t2p_l4766_0d75e8f860_5.get()
        local_t2p_l4771_8eb2e40015_31 = value_31
        value_33 = "lanes"
        value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_33,))
        local_t2p_l4772_755024543f_34 = value_34
        value_36 = local_t2p_l4768_8517143f58_7
        local_t2p_l4773_75386a0f89_36 = value_36
        value_38 = local_t2p_l4771_8eb2e40015_31
        value_39 = local_t2p_l4772_755024543f_34
        value_40 = local_t2p_l4773_75386a0f89_36
        value_41 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_38, value_39, value_40, True, True)
        value_42 = local_t2p_l4773_75386a0f89_36
        value_43 = value_42
        value_44 = value_43
        value_45 = local_t2p_l4766_0d75e8f860_5._value if not local_t2p_l4766_0d75e8f860_5._state else local_t2p_l4766_0d75e8f860_5.get()
        return value_45
        value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_46
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_dom_client_mjs_t2p_call_7759_56bffff8a5 = False
def fn_chunk_react_dom_client_mjs_t2p_call_7759_56bffff8a5(state, local_t2p_l4869_6e136328de_0, local_t2p_l4870_84406d2e43_1, local_t2p_l4871_f5fbb0fa9c_2, local_t2p_l4872_d5c9bf09f1_3, local_t2p_l4873_8423ebc60c_4, local_t2p_l4874_9c559fd729_5, local_t2p_l4875_e2b7bce7f6_6, local_t2p_l4876_0a4aa37e51_7, _by_value=False):
    "Generated function: fn_chunk_react_dom_client_mjs_t2p_call_7759_56bffff8a5"
    if not _by_value:
        local_t2p_l4869_6e136328de_0 = local_t2p_l4869_6e136328de_0._value if not local_t2p_l4869_6e136328de_0._state else local_t2p_l4869_6e136328de_0.get()
        local_t2p_l4870_84406d2e43_1 = local_t2p_l4870_84406d2e43_1._value if not local_t2p_l4870_84406d2e43_1._state else local_t2p_l4870_84406d2e43_1.get()
        local_t2p_l4871_f5fbb0fa9c_2 = local_t2p_l4871_f5fbb0fa9c_2._value if not local_t2p_l4871_f5fbb0fa9c_2._state else local_t2p_l4871_f5fbb0fa9c_2.get()
        local_t2p_l4872_d5c9bf09f1_3 = local_t2p_l4872_d5c9bf09f1_3._value if not local_t2p_l4872_d5c9bf09f1_3._state else local_t2p_l4872_d5c9bf09f1_3.get()
        local_t2p_l4873_8423ebc60c_4 = local_t2p_l4873_8423ebc60c_4._value if not local_t2p_l4873_8423ebc60c_4._state else local_t2p_l4873_8423ebc60c_4.get()
        local_t2p_l4874_9c559fd729_5 = local_t2p_l4874_9c559fd729_5._value if not local_t2p_l4874_9c559fd729_5._state else local_t2p_l4874_9c559fd729_5.get()
        local_t2p_l4875_e2b7bce7f6_6 = local_t2p_l4875_e2b7bce7f6_6._value if not local_t2p_l4875_e2b7bce7f6_6._state else local_t2p_l4875_e2b7bce7f6_6.get()
        local_t2p_l4876_0a4aa37e51_7 = local_t2p_l4876_0a4aa37e51_7._value if not local_t2p_l4876_0a4aa37e51_7._state else local_t2p_l4876_0a4aa37e51_7.get()
    global _linked_fn_chunk_react_dom_client_mjs_t2p_call_7759_56bffff8a5, unit_2a0dda80fa97, unit_51fda80c043a
    if not _linked_fn_chunk_react_dom_client_mjs_t2p_call_7759_56bffff8a5:
        from harness._translated.units.apps.web.bootstrap.chunk_react_dom_client_9b75e67564.functions import part_a as unit_2a0dda80fa97
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_chunk_react_dom_client_mjs_t2p_call_7759_56bffff8a5 = True
    try:
        value_9 = local_t2p_l4869_6e136328de_0
        value_10 = local_t2p_l4870_84406d2e43_1
        value_11 = local_t2p_l4871_f5fbb0fa9c_2
        value_12 = local_t2p_l4872_d5c9bf09f1_3
        value_13 = local_t2p_l4876_0a4aa37e51_7
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l4873_8423ebc60c_4
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l4874_9c559fd729_5
        value_18 = _Cell(value_17)
        value_19 = local_t2p_l4875_e2b7bce7f6_6
        value_20 = _Cell(value_19)
        value_21 = local_t2p_l4876_0a4aa37e51_7
        value_22 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_21, 0.0, True)
        value_23 = local_t2p_l4876_0a4aa37e51_7
        value_24 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_23, 1.0, True)
        value_25 = unit_2a0dda80fa97.fn_chunk_react_dom_client_mjs_t2p_fn_77595__6f4310d2b5(state, value_9, value_10, value_11, value_12, value_14, value_16, value_18, value_20, value_22, value_24, True)
        return value_25
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_dom_client_mjs_t2p_call_7779_8d3b8c5842 = False
def fn_chunk_react_dom_client_mjs_t2p_call_7779_8d3b8c5842(state, local_t2p_l4931_9f3a8d1eba_0, local_t2p_l4932_c7795d406e_1, local_t2p_l4933_c0887b1807_2, local_t2p_l4934_b0ef8b0e14_3, local_t2p_l4935_12912bcad8_4, local_t2p_l4936_958a568ca7_5, local_t2p_l4937_4acfc0083f_6, local_t2p_l4938_5862412e80_7, local_t2p_l4939_77e7104d5c_8, local_t2p_l4940_213d253ea4_9, _by_value=False):
    "Generated function: fn_chunk_react_dom_client_mjs_t2p_call_7779_8d3b8c5842"
    if not _by_value:
        local_t2p_l4931_9f3a8d1eba_0 = local_t2p_l4931_9f3a8d1eba_0._value if not local_t2p_l4931_9f3a8d1eba_0._state else local_t2p_l4931_9f3a8d1eba_0.get()
        local_t2p_l4932_c7795d406e_1 = local_t2p_l4932_c7795d406e_1._value if not local_t2p_l4932_c7795d406e_1._state else local_t2p_l4932_c7795d406e_1.get()
        local_t2p_l4933_c0887b1807_2 = local_t2p_l4933_c0887b1807_2._value if not local_t2p_l4933_c0887b1807_2._state else local_t2p_l4933_c0887b1807_2.get()
        local_t2p_l4934_b0ef8b0e14_3 = local_t2p_l4934_b0ef8b0e14_3._value if not local_t2p_l4934_b0ef8b0e14_3._state else local_t2p_l4934_b0ef8b0e14_3.get()
        local_t2p_l4935_12912bcad8_4 = local_t2p_l4935_12912bcad8_4._value if not local_t2p_l4935_12912bcad8_4._state else local_t2p_l4935_12912bcad8_4.get()
        local_t2p_l4936_958a568ca7_5 = local_t2p_l4936_958a568ca7_5._value if not local_t2p_l4936_958a568ca7_5._state else local_t2p_l4936_958a568ca7_5.get()
        local_t2p_l4937_4acfc0083f_6 = local_t2p_l4937_4acfc0083f_6._value if not local_t2p_l4937_4acfc0083f_6._state else local_t2p_l4937_4acfc0083f_6.get()
        local_t2p_l4938_5862412e80_7 = local_t2p_l4938_5862412e80_7._value if not local_t2p_l4938_5862412e80_7._state else local_t2p_l4938_5862412e80_7.get()
        local_t2p_l4939_77e7104d5c_8 = local_t2p_l4939_77e7104d5c_8._value if not local_t2p_l4939_77e7104d5c_8._state else local_t2p_l4939_77e7104d5c_8.get()
        local_t2p_l4940_213d253ea4_9 = local_t2p_l4940_213d253ea4_9._value if not local_t2p_l4940_213d253ea4_9._state else local_t2p_l4940_213d253ea4_9.get()
    global _linked_fn_chunk_react_dom_client_mjs_t2p_call_7779_8d3b8c5842, unit_51fda80c043a, unit_dcc64b32c345
    if not _linked_fn_chunk_react_dom_client_mjs_t2p_call_7779_8d3b8c5842:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.apps.web.bootstrap.chunk_react_dom_client_9b75e67564.functions import part_2 as unit_dcc64b32c345
        _linked_fn_chunk_react_dom_client_mjs_t2p_call_7779_8d3b8c5842 = True
    try:
        value_11 = local_t2p_l4931_9f3a8d1eba_0
        value_12 = local_t2p_l4932_c7795d406e_1
        value_13 = local_t2p_l4933_c0887b1807_2
        value_14 = local_t2p_l4934_b0ef8b0e14_3
        value_15 = local_t2p_l4935_12912bcad8_4
        value_16 = local_t2p_l4936_958a568ca7_5
        value_17 = local_t2p_l4940_213d253ea4_9
        value_18 = _Cell(value_17)
        value_19 = local_t2p_l4937_4acfc0083f_6
        value_20 = _Cell(value_19)
        value_21 = local_t2p_l4938_5862412e80_7
        value_22 = _Cell(value_21)
        value_23 = local_t2p_l4939_77e7104d5c_8
        value_24 = _Cell(value_23)
        value_25 = local_t2p_l4940_213d253ea4_9
        value_26 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_25, 0.0, True)
        value_27 = _Cell(value_26)
        value_28 = local_t2p_l4940_213d253ea4_9
        value_29 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_28, 1.0, True)
        value_30 = local_t2p_l4940_213d253ea4_9
        value_31 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_30, 2.0, True)
        value_32 = _Cell(value_31)
        value_33 = unit_dcc64b32c345.fn_chunk_react_dom_client_mjs_t2p_fn_77794__d4af0e194d(state, value_11, value_12, value_13, value_14, value_15, value_16, value_18, value_20, value_22, value_24, value_27, value_29, value_32, True)
        return value_33
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_dom_client_mjs_t2p_call_7881_5df842facb = False
def fn_chunk_react_dom_client_mjs_t2p_call_7881_5df842facb(state, local_t2p_l5001_df877f9226_0, local_t2p_l5002_d499ec5f53_1, local_t2p_l5003_fab849d378_2, local_t2p_l5004_4ebd239472_3, local_t2p_l5005_823c40f64e_4, local_t2p_l5006_6928824cb9_5, local_t2p_l5007_d9cdfafe1f_6, local_t2p_l5008_55e0f246c4_7, local_t2p_l5009_ad4d669024_8, local_t2p_l5010_0cf52266be_9, local_t2p_l5011_2b5bc73e3e_10, local_t2p_l5012_227c044196_11, local_t2p_l5013_7840464934_12, _by_value=False):
    "Generated function: fn_chunk_react_dom_client_mjs_t2p_call_7881_5df842facb"
    if not _by_value:
        local_t2p_l5001_df877f9226_0 = local_t2p_l5001_df877f9226_0._value if not local_t2p_l5001_df877f9226_0._state else local_t2p_l5001_df877f9226_0.get()
        local_t2p_l5002_d499ec5f53_1 = local_t2p_l5002_d499ec5f53_1._value if not local_t2p_l5002_d499ec5f53_1._state else local_t2p_l5002_d499ec5f53_1.get()
        local_t2p_l5003_fab849d378_2 = local_t2p_l5003_fab849d378_2._value if not local_t2p_l5003_fab849d378_2._state else local_t2p_l5003_fab849d378_2.get()
        local_t2p_l5004_4ebd239472_3 = local_t2p_l5004_4ebd239472_3._value if not local_t2p_l5004_4ebd239472_3._state else local_t2p_l5004_4ebd239472_3.get()
        local_t2p_l5005_823c40f64e_4 = local_t2p_l5005_823c40f64e_4._value if not local_t2p_l5005_823c40f64e_4._state else local_t2p_l5005_823c40f64e_4.get()
        local_t2p_l5006_6928824cb9_5 = local_t2p_l5006_6928824cb9_5._value if not local_t2p_l5006_6928824cb9_5._state else local_t2p_l5006_6928824cb9_5.get()
        local_t2p_l5007_d9cdfafe1f_6 = local_t2p_l5007_d9cdfafe1f_6._value if not local_t2p_l5007_d9cdfafe1f_6._state else local_t2p_l5007_d9cdfafe1f_6.get()
        local_t2p_l5008_55e0f246c4_7 = local_t2p_l5008_55e0f246c4_7._value if not local_t2p_l5008_55e0f246c4_7._state else local_t2p_l5008_55e0f246c4_7.get()
        local_t2p_l5009_ad4d669024_8 = local_t2p_l5009_ad4d669024_8._value if not local_t2p_l5009_ad4d669024_8._state else local_t2p_l5009_ad4d669024_8.get()
        local_t2p_l5010_0cf52266be_9 = local_t2p_l5010_0cf52266be_9._value if not local_t2p_l5010_0cf52266be_9._state else local_t2p_l5010_0cf52266be_9.get()
        local_t2p_l5011_2b5bc73e3e_10 = local_t2p_l5011_2b5bc73e3e_10._value if not local_t2p_l5011_2b5bc73e3e_10._state else local_t2p_l5011_2b5bc73e3e_10.get()
        local_t2p_l5012_227c044196_11 = local_t2p_l5012_227c044196_11._value if not local_t2p_l5012_227c044196_11._state else local_t2p_l5012_227c044196_11.get()
        local_t2p_l5013_7840464934_12 = local_t2p_l5013_7840464934_12._value if not local_t2p_l5013_7840464934_12._state else local_t2p_l5013_7840464934_12.get()
    global _linked_fn_chunk_react_dom_client_mjs_t2p_call_7881_5df842facb, unit_51fda80c043a, unit_ad57357c5add
    if not _linked_fn_chunk_react_dom_client_mjs_t2p_call_7881_5df842facb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.apps.web.bootstrap.chunk_react_dom_client_9b75e67564.functions import part_c as unit_ad57357c5add
        _linked_fn_chunk_react_dom_client_mjs_t2p_call_7881_5df842facb = True
    try:
        value_14 = local_t2p_l5001_df877f9226_0
        value_15 = local_t2p_l5002_d499ec5f53_1
        value_16 = local_t2p_l5003_fab849d378_2
        value_17 = local_t2p_l5004_4ebd239472_3
        value_18 = local_t2p_l5005_823c40f64e_4
        value_19 = local_t2p_l5006_6928824cb9_5
        value_20 = local_t2p_l5007_d9cdfafe1f_6
        value_21 = local_t2p_l5008_55e0f246c4_7
        value_22 = local_t2p_l5009_ad4d669024_8
        value_23 = local_t2p_l5013_7840464934_12
        value_24 = _Cell(value_23)
        value_25 = local_t2p_l5010_0cf52266be_9
        value_26 = _Cell(value_25)
        value_27 = local_t2p_l5011_2b5bc73e3e_10
        value_28 = _Cell(value_27)
        value_29 = local_t2p_l5012_227c044196_11
        value_30 = _Cell(value_29)
        value_31 = local_t2p_l5013_7840464934_12
        value_32 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_31, 0.0, True)
        value_33 = unit_ad57357c5add.fn_chunk_react_dom_client_mjs_t2p_fn_78816__aa72058ddc(state, value_14, value_15, value_16, value_17, value_18, value_19, value_20, value_21, value_22, value_24, value_26, value_28, value_30, value_32, True)
        return value_33
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_dom_client_mjs_t2p_call_9240_e43114cab4 = False
def fn_chunk_react_dom_client_mjs_t2p_call_9240_e43114cab4(state, local_t2p_l5873_8304b07c79_0, local_t2p_l5874_6cbe9d484c_1, local_t2p_l5875_5d744c53c6_2, local_t2p_l5876_5554a05eec_3, local_t2p_l5877_6b78de0577_4, local_t2p_l5878_1b3ed7a252_5, _by_value=False):
    "Generated function: fn_chunk_react_dom_client_mjs_t2p_call_9240_e43114cab4"
    if not _by_value:
        local_t2p_l5873_8304b07c79_0 = local_t2p_l5873_8304b07c79_0._value if not local_t2p_l5873_8304b07c79_0._state else local_t2p_l5873_8304b07c79_0.get()
        local_t2p_l5874_6cbe9d484c_1 = local_t2p_l5874_6cbe9d484c_1._value if not local_t2p_l5874_6cbe9d484c_1._state else local_t2p_l5874_6cbe9d484c_1.get()
        local_t2p_l5875_5d744c53c6_2 = local_t2p_l5875_5d744c53c6_2._value if not local_t2p_l5875_5d744c53c6_2._state else local_t2p_l5875_5d744c53c6_2.get()
        local_t2p_l5876_5554a05eec_3 = local_t2p_l5876_5554a05eec_3._value if not local_t2p_l5876_5554a05eec_3._state else local_t2p_l5876_5554a05eec_3.get()
        local_t2p_l5877_6b78de0577_4 = local_t2p_l5877_6b78de0577_4._value if not local_t2p_l5877_6b78de0577_4._state else local_t2p_l5877_6b78de0577_4.get()
        local_t2p_l5878_1b3ed7a252_5 = local_t2p_l5878_1b3ed7a252_5._value if not local_t2p_l5878_1b3ed7a252_5._state else local_t2p_l5878_1b3ed7a252_5.get()
    global _linked_fn_chunk_react_dom_client_mjs_t2p_call_9240_e43114cab4, unit_40a76b65e193, unit_51fda80c043a
    if not _linked_fn_chunk_react_dom_client_mjs_t2p_call_9240_e43114cab4:
        from harness._translated.units.apps.web.bootstrap.chunk_react_dom_client_9b75e67564.functions import part_9 as unit_40a76b65e193
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_chunk_react_dom_client_mjs_t2p_call_9240_e43114cab4 = True
    try:
        value_7 = local_t2p_l5873_8304b07c79_0
        value_8 = local_t2p_l5874_6cbe9d484c_1
        value_9 = local_t2p_l5878_1b3ed7a252_5
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l5875_5d744c53c6_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l5876_5554a05eec_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l5877_6b78de0577_4
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l5878_1b3ed7a252_5
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 0.0, True)
        value_19 = _Cell(value_18)
        value_20 = local_t2p_l5878_1b3ed7a252_5
        value_21 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_20, 1.0, True)
        value_22 = unit_40a76b65e193.fn_chunk_react_dom_client_mjs_t2p_fn_92405__7d6b7d65eb(state, value_7, value_8, value_10, value_12, value_14, value_16, value_19, value_21, True)
        return value_22
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_dom_client_mjs_t2p_fn_94752__6548491bbd = False
def fn_chunk_react_dom_client_mjs_t2p_fn_94752__6548491bbd(state, local_t2p_l6039_2b0d17b5c0_0, local_t2p_l6040_5b1d069aed_1, local_t2p_l6041_7e7b364420_2, local_t2p_l6042_eb916d41a5_3, local_t2p_l6043_f9f05d9176_4, local_t2p_l6044_1503857eee_5, local_t2p_l6045_a1665afebd_6, local_t2p_l6046_04b42af016_7, _by_value=False):
    "Generated function: fn_chunk_react_dom_client_mjs_t2p_fn_94752__6548491bbd"
    if not _by_value:
        local_t2p_l6039_2b0d17b5c0_0 = local_t2p_l6039_2b0d17b5c0_0._value if not local_t2p_l6039_2b0d17b5c0_0._state else local_t2p_l6039_2b0d17b5c0_0.get()
        local_t2p_l6040_5b1d069aed_1 = local_t2p_l6040_5b1d069aed_1._value if not local_t2p_l6040_5b1d069aed_1._state else local_t2p_l6040_5b1d069aed_1.get()
        local_t2p_l6041_7e7b364420_2 = local_t2p_l6041_7e7b364420_2._value if not local_t2p_l6041_7e7b364420_2._state else local_t2p_l6041_7e7b364420_2.get()
        local_t2p_l6046_04b42af016_7 = local_t2p_l6046_04b42af016_7._value if not local_t2p_l6046_04b42af016_7._state else local_t2p_l6046_04b42af016_7.get()
    global _linked_fn_chunk_react_dom_client_mjs_t2p_fn_94752__6548491bbd, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_chunk_react_dom_client_mjs_t2p_fn_94752__6548491bbd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_chunk_react_dom_client_mjs_t2p_fn_94752__6548491bbd = True
    try:
        value_9 = local_t2p_l6046_04b42af016_7
        value_10 = local_t2p_l6040_5b1d069aed_1
        value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_10, True)
        value_12 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_9, value_11, True)
        value_13 = value_12
        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_13,))
        local_t2p_l6047_6058ace34a_14 = value_14
        value_16 = local_t2p_l6047_6058ace34a_14
        value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_16, True)
        if value_17:
            value_19 = local_t2p_l6047_6058ace34a_14
            value_18 = value_19
        else:
            value_20 = local_t2p_l6046_04b42af016_7
            value_21 = local_t2p_l6041_7e7b364420_2
            value_22 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_21, True)
            value_23 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_20, value_22, True)
            value_24 = value_23
            value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_24,))
            value_18 = value_25
        value_26 = value_18
        value_27 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_26, True)
        if value_27:
            value_28 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Error", True, True)
            value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_30 = local_t2p_l6039_2b0d17b5c0_0
            value_31 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_30, True)
            value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_33 = 483.0
            value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_33,))
            value_35 = _Cell(value_34)
            value_36 = _Vector([value_35], 1)
            local_t2p_l6048_163a5f30d1_36 = _Cell(value_36)
            value_38 = local_t2p_l6048_163a5f30d1_36
            value_39 = value_38
            value_40 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_31, value_32, value_39, "formatProdErrorMessage", True, True)
            value_41 = _Cell(value_40)
            value_42 = _Vector([value_41], 1)
            local_t2p_l6049_38bd0eb97f_42 = _Cell(value_42)
            value_44 = local_t2p_l6049_38bd0eb97f_42
            value_45 = value_44
            value_46 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_28, value_29, value_45, "Error", True, True)
            raise _Thrown("_exception_e18b50ad06c684", value_46, True)
        else:
            pass
        value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_47)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_dom_client_mjs_t2p_fn_97372__b2c76a8d10 = False
def fn_chunk_react_dom_client_mjs_t2p_fn_97372__b2c76a8d10(state, local_t2p_l6278_897d098ed9_0, local_t2p_l6279_eeee04fa30_1, local_t2p_l6280_e230f6eb28_2, local_t2p_l6281_8fe8bfd3fc_3, local_t2p_l6282_ca34643374_4, local_t2p_l6283_4de626f69c_5, local_t2p_l6284_854b227eef_6, local_t2p_l6285_d94e8ba894_7, local_t2p_l6286_51ba1f6bdd_8, local_t2p_l6287_d438ed0ec5_9, local_t2p_l6288_01495e9663_10, local_t2p_l6289_04892ac0ba_11, local_t2p_l6290_f32b233d85_12, local_t2p_l6291_139f745d81_13, local_t2p_l6292_6715c85d68_14, _by_value=False):
    "Generated function: fn_chunk_react_dom_client_mjs_t2p_fn_97372__b2c76a8d10"
    if not _by_value:
        local_t2p_l6278_897d098ed9_0 = local_t2p_l6278_897d098ed9_0._value if not local_t2p_l6278_897d098ed9_0._state else local_t2p_l6278_897d098ed9_0.get()
        local_t2p_l6279_eeee04fa30_1 = local_t2p_l6279_eeee04fa30_1._value if not local_t2p_l6279_eeee04fa30_1._state else local_t2p_l6279_eeee04fa30_1.get()
        local_t2p_l6280_e230f6eb28_2 = local_t2p_l6280_e230f6eb28_2._value if not local_t2p_l6280_e230f6eb28_2._state else local_t2p_l6280_e230f6eb28_2.get()
        local_t2p_l6281_8fe8bfd3fc_3 = local_t2p_l6281_8fe8bfd3fc_3._value if not local_t2p_l6281_8fe8bfd3fc_3._state else local_t2p_l6281_8fe8bfd3fc_3.get()
        local_t2p_l6282_ca34643374_4 = local_t2p_l6282_ca34643374_4._value if not local_t2p_l6282_ca34643374_4._state else local_t2p_l6282_ca34643374_4.get()
        local_t2p_l6283_4de626f69c_5 = local_t2p_l6283_4de626f69c_5._value if not local_t2p_l6283_4de626f69c_5._state else local_t2p_l6283_4de626f69c_5.get()
        local_t2p_l6284_854b227eef_6 = local_t2p_l6284_854b227eef_6._value if not local_t2p_l6284_854b227eef_6._state else local_t2p_l6284_854b227eef_6.get()
        local_t2p_l6291_139f745d81_13 = local_t2p_l6291_139f745d81_13._value if not local_t2p_l6291_139f745d81_13._state else local_t2p_l6291_139f745d81_13.get()
        local_t2p_l6292_6715c85d68_14 = local_t2p_l6292_6715c85d68_14._value if not local_t2p_l6292_6715c85d68_14._state else local_t2p_l6292_6715c85d68_14.get()
    global _linked_fn_chunk_react_dom_client_mjs_t2p_fn_97372__b2c76a8d10, unit_4d89f1d7a209, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_fa6768f26563
    if not _linked_fn_chunk_react_dom_client_mjs_t2p_fn_97372__b2c76a8d10:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_chunk_react_dom_client_mjs_t2p_fn_97372__b2c76a8d10 = True
    try:
        value_16 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "elementType", True, True)
        local_t2p_l6293_03afce3ee5_16 = value_16
        value_18 = local_t2p_l6293_03afce3ee5_16
        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_20 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_18, value_19, True)
        value_21 = local_t2p_l6293_03afce3ee5_16
        value_22 = local_t2p_l6291_139f745d81_13
        value_23 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_22, "type", True)
        value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_21, value_23, True)
        value_25 = local_t2p_l6293_03afce3ee5_16
        value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_25, True)
        value_27 = local_t2p_l6278_897d098ed9_0
        value_28 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_27, True)
        value_29 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_26, value_28, True)
        value_30 = value_29
        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_30,))
        value_32 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_31, True)
        if value_32:
            value_33 = local_t2p_l6284_854b227eef_6
            value_34 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_33, True)
            value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_36 = local_t2p_l6289_04892ac0ba_11._value if not local_t2p_l6289_04892ac0ba_11._state else local_t2p_l6289_04892ac0ba_11.get()
            value_37 = _Cell(value_36)
            value_38 = local_t2p_l6290_f32b233d85_12._value if not local_t2p_l6290_f32b233d85_12._state else local_t2p_l6290_f32b233d85_12.get()
            value_39 = _Cell(value_38)
            value_40 = local_t2p_l6291_139f745d81_13
            value_41 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_40, "props", True)
            value_42 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_41, "children", True)
            value_43 = _Cell(value_42)
            value_44 = local_t2p_l6292_6715c85d68_14
            value_45 = _Cell(value_44)
            value_46 = local_t2p_l6291_139f745d81_13
            value_47 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_46, "key", True)
            value_48 = _Cell(value_47)
            value_49 = _Vector([value_37, value_39, value_43, value_45, value_48], 5)
            local_t2p_l6294_138ff861ce_49 = _Cell(value_49)
            value_51 = local_t2p_l6294_138ff861ce_49
            value_52 = value_51
            value_53 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_34, value_35, value_52, "updateFragment", True, True)
            local_t2p_l6295_f19bc6184d_53 = value_53
            value_55 = local_t2p_l6295_f19bc6184d_53
            local_t2p_l6289_04892ac0ba_11._value = value_55
            local_t2p_l6289_04892ac0ba_11._state = 0
            value_56 = local_t2p_l6295_f19bc6184d_53
            value_57 = value_56
            value_58 = value_57
            value_59 = local_t2p_l6282_ca34643374_4
            value_60 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_59, True)
            value_61 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_62 = local_t2p_l6289_04892ac0ba_11._value if not local_t2p_l6289_04892ac0ba_11._state else local_t2p_l6289_04892ac0ba_11.get()
            value_63 = _Cell(value_62)
            value_64 = local_t2p_l6291_139f745d81_13
            value_65 = _Cell(value_64)
            value_66 = _Vector([value_63, value_65], 2)
            local_t2p_l6296_4b21e88361_66 = _Cell(value_66)
            value_68 = local_t2p_l6296_4b21e88361_66
            value_69 = value_68
            value_70 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_60, value_61, value_69, "coerceRef", True, True)
            value_71 = local_t2p_l6289_04892ac0ba_11._value if not local_t2p_l6289_04892ac0ba_11._state else local_t2p_l6289_04892ac0ba_11.get()
            value_72 = value_71
            return value_72
        else:
            pass
        value_73 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        value_74 = local_t2p_l6290_f32b233d85_12._value if not local_t2p_l6290_f32b233d85_12._state else local_t2p_l6290_f32b233d85_12.get()
        value_75 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_73, value_74, True)
        value_76 = not (value_75)
        value_77 = value_76
        value_78 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_77,))
        local_t2p_l6297_46b0f957a3_78 = value_78
        value_80 = local_t2p_l6297_46b0f957a3_78
        value_81 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_80, True)
        if value_81:
            value_83 = local_t2p_l6290_f32b233d85_12._value if not local_t2p_l6290_f32b233d85_12._state else local_t2p_l6290_f32b233d85_12.get()
            value_84 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_83, "elementType", True)
            value_85 = local_t2p_l6293_03afce3ee5_16
            value_86 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_85, True)
            value_87 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_84, value_86, True)
            value_88 = value_87
            value_89 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_88,))
            local_t2p_l6298_a5fed31144_89 = value_89
            value_91 = local_t2p_l6298_a5fed31144_89
            value_92 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_91, True)
            if value_92:
                value_94 = local_t2p_l6298_a5fed31144_89
                value_93 = value_94
            else:
                value_95 = "object"
                value_96 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_95,))
                value_97 = local_t2p_l6293_03afce3ee5_16
                value_98 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_97, True)
                value_99 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_98, True)
                value_100 = value_99
                value_101 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_100,))
                value_102 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_96, value_101, True)
                value_103 = value_102
                value_104 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_103,))
                local_t2p_l6299_5a566a98c9_104 = _Cell(value_104)
                while True:
                    value_106 = True
                    if not value_106:
                        break
                    try:
                        value_107 = local_t2p_l6299_5a566a98c9_104._value if not local_t2p_l6299_5a566a98c9_104._state else local_t2p_l6299_5a566a98c9_104.get()
                        value_108 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_107, True)
                        if value_108:
                            value_109 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                            value_110 = local_t2p_l6293_03afce3ee5_16
                            value_111 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_110, True)
                            value_112 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_109, value_111, True)
                            value_113 = not (value_112)
                            value_114 = value_113
                            value_115 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_114,))
                            local_t2p_l6299_5a566a98c9_104._value = value_115
                            local_t2p_l6299_5a566a98c9_104._state = 0
                        else:
                            raise _Break()
                        value_116 = local_t2p_l6299_5a566a98c9_104._value if not local_t2p_l6299_5a566a98c9_104._state else local_t2p_l6299_5a566a98c9_104.get()
                        value_117 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_116, True)
                        if value_117:
                            value_118 = local_t2p_l6293_03afce3ee5_16
                            value_119 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_118, True)
                            value_120 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_119, "$$typeof", True)
                            value_121 = local_t2p_l6279_eeee04fa30_1
                            value_122 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_121, True)
                            value_123 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_120, value_122, True)
                            value_124 = value_123
                            value_125 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_124,))
                            local_t2p_l6299_5a566a98c9_104._value = value_125
                            local_t2p_l6299_5a566a98c9_104._state = 0
                        else:
                            raise _Break()
                        value_126 = local_t2p_l6299_5a566a98c9_104._value if not local_t2p_l6299_5a566a98c9_104._state else local_t2p_l6299_5a566a98c9_104.get()
                        value_127 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_126, True)
                        if value_127:
                            value_128 = local_t2p_l6281_8fe8bfd3fc_3
                            value_129 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_128, True)
                            value_130 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            value_131 = local_t2p_l6293_03afce3ee5_16
                            value_132 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_131, True)
                            value_133 = _Cell(value_132)
                            value_134 = _Vector([value_133], 1)
                            local_t2p_l6300_ddaf82ab3c_134 = _Cell(value_134)
                            value_136 = local_t2p_l6300_ddaf82ab3c_134
                            value_137 = value_136
                            value_138 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_129, value_130, value_137, "resolveLazy", True, True)
                            value_139 = local_t2p_l6290_f32b233d85_12._value if not local_t2p_l6290_f32b233d85_12._state else local_t2p_l6290_f32b233d85_12.get()
                            value_140 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_139, "type", True)
                            value_141 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_138, value_140, True)
                            value_142 = value_141
                            value_143 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_142,))
                            local_t2p_l6299_5a566a98c9_104._value = value_143
                            local_t2p_l6299_5a566a98c9_104._state = 0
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
                value_144 = local_t2p_l6299_5a566a98c9_104._value if not local_t2p_l6299_5a566a98c9_104._state else local_t2p_l6299_5a566a98c9_104.get()
                value_145 = value_144
                value_93 = value_145
            value_146 = value_93
            value_82 = value_146
        else:
            value_147 = local_t2p_l6297_46b0f957a3_78
            value_82 = value_147
        value_148 = value_82
        value_149 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_148, True)
        if value_149:
            value_150 = local_t2p_l6283_4de626f69c_5
            value_151 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_150, True)
            value_152 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_153 = local_t2p_l6290_f32b233d85_12._value if not local_t2p_l6290_f32b233d85_12._state else local_t2p_l6290_f32b233d85_12.get()
            value_154 = _Cell(value_153)
            value_155 = local_t2p_l6291_139f745d81_13
            value_156 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_155, "props", True)
            value_157 = _Cell(value_156)
            value_158 = _Vector([value_154, value_157], 2)
            local_t2p_l6301_baf9c6ab79_158 = _Cell(value_158)
            value_160 = local_t2p_l6301_baf9c6ab79_158
            value_161 = value_160
            value_162 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_151, value_152, value_161, "useFiber", True, True)
            local_t2p_l6302_ae1f1e7b35_162 = value_162
            value_164 = local_t2p_l6302_ae1f1e7b35_162
            local_t2p_l6290_f32b233d85_12._value = value_164
            local_t2p_l6290_f32b233d85_12._state = 0
            value_165 = local_t2p_l6302_ae1f1e7b35_162
            value_166 = value_165
            value_167 = value_166
            value_168 = local_t2p_l6282_ca34643374_4
            value_169 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_168, True)
            value_170 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_171 = local_t2p_l6290_f32b233d85_12._value if not local_t2p_l6290_f32b233d85_12._state else local_t2p_l6290_f32b233d85_12.get()
            value_172 = _Cell(value_171)
            value_173 = local_t2p_l6291_139f745d81_13
            value_174 = _Cell(value_173)
            value_175 = _Vector([value_172, value_174], 2)
            local_t2p_l6303_b0f01247aa_175 = _Cell(value_175)
            value_177 = local_t2p_l6303_b0f01247aa_175
            value_178 = value_177
            value_179 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_169, value_170, value_178, "coerceRef", True, True)
            value_180 = local_t2p_l6290_f32b233d85_12._value if not local_t2p_l6290_f32b233d85_12._state else local_t2p_l6290_f32b233d85_12.get()
            local_t2p_l6304_bd685ecbe9_180 = value_180
            value_182 = "return"
            value_183 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_182,))
            local_t2p_l6305_d92733d6ae_183 = value_183
            value_185 = local_t2p_l6289_04892ac0ba_11._value if not local_t2p_l6289_04892ac0ba_11._state else local_t2p_l6289_04892ac0ba_11.get()
            local_t2p_l6306_73d10854c7_185 = value_185
            value_187 = local_t2p_l6304_bd685ecbe9_180
            value_188 = local_t2p_l6305_d92733d6ae_183
            value_189 = local_t2p_l6306_73d10854c7_185
            value_190 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_187, value_188, value_189, True, True)
            value_191 = local_t2p_l6306_73d10854c7_185
            value_192 = value_191
            value_193 = value_192
            value_194 = local_t2p_l6290_f32b233d85_12._value if not local_t2p_l6290_f32b233d85_12._state else local_t2p_l6290_f32b233d85_12.get()
            value_195 = value_194
            return value_195
        else:
            pass
        value_196 = local_t2p_l6280_e230f6eb28_2
        value_197 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_196, True)
        value_198 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_199 = local_t2p_l6291_139f745d81_13
        value_200 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_199, "type", True)
        value_201 = _Cell(value_200)
        value_202 = local_t2p_l6291_139f745d81_13
        value_203 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_202, "key", True)
        value_204 = _Cell(value_203)
        value_205 = local_t2p_l6291_139f745d81_13
        value_206 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_205, "props", True)
        value_207 = _Cell(value_206)
        value_208 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        value_209 = _Cell(value_208)
        value_210 = local_t2p_l6289_04892ac0ba_11._value if not local_t2p_l6289_04892ac0ba_11._state else local_t2p_l6289_04892ac0ba_11.get()
        value_211 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_210, "mode", True)
        value_212 = _Cell(value_211)
        value_213 = local_t2p_l6292_6715c85d68_14
        value_214 = _Cell(value_213)
        value_215 = _Vector([value_201, value_204, value_207, value_209, value_212, value_214], 6)
        local_t2p_l6307_c0bfb22280_215 = _Cell(value_215)
        value_217 = local_t2p_l6307_c0bfb22280_215
        value_218 = value_217
        value_219 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_197, value_198, value_218, "createFiberFromTypeAndProps", True, True)
        local_t2p_l6308_c86a77679f_219 = value_219
        value_221 = local_t2p_l6308_c86a77679f_219
        local_t2p_l6290_f32b233d85_12._value = value_221
        local_t2p_l6290_f32b233d85_12._state = 0
        value_222 = local_t2p_l6308_c86a77679f_219
        value_223 = value_222
        value_224 = value_223
        value_225 = local_t2p_l6282_ca34643374_4
        value_226 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_225, True)
        value_227 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_228 = local_t2p_l6290_f32b233d85_12._value if not local_t2p_l6290_f32b233d85_12._state else local_t2p_l6290_f32b233d85_12.get()
        value_229 = _Cell(value_228)
        value_230 = local_t2p_l6291_139f745d81_13
        value_231 = _Cell(value_230)
        value_232 = _Vector([value_229, value_231], 2)
        local_t2p_l6309_01415672e3_232 = _Cell(value_232)
        value_234 = local_t2p_l6309_01415672e3_232
        value_235 = value_234
        value_236 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_226, value_227, value_235, "coerceRef", True, True)
        value_237 = local_t2p_l6290_f32b233d85_12._value if not local_t2p_l6290_f32b233d85_12._state else local_t2p_l6290_f32b233d85_12.get()
        local_t2p_l6310_21487db765_237 = value_237
        value_239 = "return"
        value_240 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_239,))
        local_t2p_l6311_ade531ba0e_240 = value_240
        value_242 = local_t2p_l6289_04892ac0ba_11._value if not local_t2p_l6289_04892ac0ba_11._state else local_t2p_l6289_04892ac0ba_11.get()
        local_t2p_l6312_9ff28a79b6_242 = value_242
        value_244 = local_t2p_l6310_21487db765_237
        value_245 = local_t2p_l6311_ade531ba0e_240
        value_246 = local_t2p_l6312_9ff28a79b6_242
        value_247 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_244, value_245, value_246, True, True)
        value_248 = local_t2p_l6312_9ff28a79b6_242
        value_249 = value_248
        value_250 = value_249
        value_251 = local_t2p_l6290_f32b233d85_12._value if not local_t2p_l6290_f32b233d85_12._state else local_t2p_l6290_f32b233d85_12.get()
        return value_251
        value_252 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_252
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_dom_client_mjs_t2p_call_9850_263acc67cf = False
def fn_chunk_react_dom_client_mjs_t2p_call_9850_263acc67cf(state, local_t2p_l6375_37e60cdd49_0, local_t2p_l6376_33e32325a6_1, local_t2p_l6377_ded2b0dc3f_2, local_t2p_l6378_b84c2c477a_3, local_t2p_l6379_5a67dba3d6_4, local_t2p_l6380_03d31c008e_5, _by_value=False):
    "Generated function: fn_chunk_react_dom_client_mjs_t2p_call_9850_263acc67cf"
    if not _by_value:
        local_t2p_l6375_37e60cdd49_0 = local_t2p_l6375_37e60cdd49_0._value if not local_t2p_l6375_37e60cdd49_0._state else local_t2p_l6375_37e60cdd49_0.get()
        local_t2p_l6376_33e32325a6_1 = local_t2p_l6376_33e32325a6_1._value if not local_t2p_l6376_33e32325a6_1._state else local_t2p_l6376_33e32325a6_1.get()
        local_t2p_l6377_ded2b0dc3f_2 = local_t2p_l6377_ded2b0dc3f_2._value if not local_t2p_l6377_ded2b0dc3f_2._state else local_t2p_l6377_ded2b0dc3f_2.get()
        local_t2p_l6378_b84c2c477a_3 = local_t2p_l6378_b84c2c477a_3._value if not local_t2p_l6378_b84c2c477a_3._state else local_t2p_l6378_b84c2c477a_3.get()
        local_t2p_l6379_5a67dba3d6_4 = local_t2p_l6379_5a67dba3d6_4._value if not local_t2p_l6379_5a67dba3d6_4._state else local_t2p_l6379_5a67dba3d6_4.get()
        local_t2p_l6380_03d31c008e_5 = local_t2p_l6380_03d31c008e_5._value if not local_t2p_l6380_03d31c008e_5._state else local_t2p_l6380_03d31c008e_5.get()
    global _linked_fn_chunk_react_dom_client_mjs_t2p_call_9850_263acc67cf, unit_51fda80c043a, unit_d31015af51aa
    if not _linked_fn_chunk_react_dom_client_mjs_t2p_call_9850_263acc67cf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.apps.web.bootstrap.chunk_react_dom_client_9b75e67564.functions import part_e as unit_d31015af51aa
        _linked_fn_chunk_react_dom_client_mjs_t2p_call_9850_263acc67cf = True
    try:
        value_7 = local_t2p_l6375_37e60cdd49_0
        value_8 = local_t2p_l6376_33e32325a6_1
        value_9 = local_t2p_l6380_03d31c008e_5
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l6377_ded2b0dc3f_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l6378_b84c2c477a_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l6379_5a67dba3d6_4
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l6380_03d31c008e_5
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 0.0, True)
        value_19 = local_t2p_l6380_03d31c008e_5
        value_20 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_19, 1.0, True)
        value_21 = _Cell(value_20)
        value_22 = local_t2p_l6380_03d31c008e_5
        value_23 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_22, 2.0, True)
        value_24 = local_t2p_l6380_03d31c008e_5
        value_25 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_24, 3.0, True)
        value_26 = local_t2p_l6380_03d31c008e_5
        value_27 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_26, 4.0, True)
        value_28 = unit_d31015af51aa.fn_chunk_react_dom_client_mjs_t2p_fn_98500__d6d00e53e3(state, value_7, value_8, value_10, value_12, value_14, value_16, value_18, value_21, value_23, value_25, value_27, True)
        return value_28
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_dom_client_mjs_t2p_call_1183_79ea839982 = False
def fn_chunk_react_dom_client_mjs_t2p_call_1183_79ea839982(state, local_t2p_l7669_f9c0c80355_0, local_t2p_l7670_f60ce33c0e_1, local_t2p_l7671_067c6c8100_2, local_t2p_l7672_f3b63d07c5_3, local_t2p_l7673_462af914dd_4, local_t2p_l7674_e914fd89d8_5, local_t2p_l7675_c69d61845e_6, _by_value=False):
    "Generated function: fn_chunk_react_dom_client_mjs_t2p_call_1183_79ea839982"
    if not _by_value:
        local_t2p_l7669_f9c0c80355_0 = local_t2p_l7669_f9c0c80355_0._value if not local_t2p_l7669_f9c0c80355_0._state else local_t2p_l7669_f9c0c80355_0.get()
        local_t2p_l7670_f60ce33c0e_1 = local_t2p_l7670_f60ce33c0e_1._value if not local_t2p_l7670_f60ce33c0e_1._state else local_t2p_l7670_f60ce33c0e_1.get()
        local_t2p_l7671_067c6c8100_2 = local_t2p_l7671_067c6c8100_2._value if not local_t2p_l7671_067c6c8100_2._state else local_t2p_l7671_067c6c8100_2.get()
        local_t2p_l7672_f3b63d07c5_3 = local_t2p_l7672_f3b63d07c5_3._value if not local_t2p_l7672_f3b63d07c5_3._state else local_t2p_l7672_f3b63d07c5_3.get()
        local_t2p_l7673_462af914dd_4 = local_t2p_l7673_462af914dd_4._value if not local_t2p_l7673_462af914dd_4._state else local_t2p_l7673_462af914dd_4.get()
        local_t2p_l7674_e914fd89d8_5 = local_t2p_l7674_e914fd89d8_5._value if not local_t2p_l7674_e914fd89d8_5._state else local_t2p_l7674_e914fd89d8_5.get()
        local_t2p_l7675_c69d61845e_6 = local_t2p_l7675_c69d61845e_6._value if not local_t2p_l7675_c69d61845e_6._state else local_t2p_l7675_c69d61845e_6.get()
    global _linked_fn_chunk_react_dom_client_mjs_t2p_call_1183_79ea839982, unit_7eff147d287d
    if not _linked_fn_chunk_react_dom_client_mjs_t2p_call_1183_79ea839982:
        from harness._translated.units.apps.web.bootstrap.chunk_react_dom_client_9b75e67564.functions import part_4 as unit_7eff147d287d
        _linked_fn_chunk_react_dom_client_mjs_t2p_call_1183_79ea839982 = True
    try:
        value_8 = local_t2p_l7669_f9c0c80355_0
        value_9 = local_t2p_l7670_f60ce33c0e_1
        value_10 = local_t2p_l7671_067c6c8100_2
        value_11 = local_t2p_l7675_c69d61845e_6
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l7672_f3b63d07c5_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l7673_462af914dd_4
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l7674_e914fd89d8_5
        value_18 = _Cell(value_17)
        value_19 = unit_7eff147d287d.fn_chunk_react_dom_client_mjs_t2p_fn_118327_94d6c44b3e(state, value_8, value_9, value_10, value_12, value_14, value_16, value_18, True)
        return value_19
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_dom_client_mjs_t2p_fn_124359_d7d9bc8e22 = False
def fn_chunk_react_dom_client_mjs_t2p_fn_124359_d7d9bc8e22(state, local_t2p_l8136_4ce396432e_0, local_t2p_l8137_d119f785cd_1, local_t2p_l8138_b3b4548175_2, local_t2p_l8139_93ede0801c_3):
    "Generated function: fn_chunk_react_dom_client_mjs_t2p_fn_124359_d7d9bc8e22"
    global _linked_fn_chunk_react_dom_client_mjs_t2p_fn_124359_d7d9bc8e22, unit_232313f05355, unit_7b3fe7ddb961, unit_d79bc5f7d0bd
    if not _linked_fn_chunk_react_dom_client_mjs_t2p_fn_124359_d7d9bc8e22:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_chunk_react_dom_client_mjs_t2p_fn_124359_d7d9bc8e22 = True
    try:
        value_5 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l8140_9c520951ad_5 = value_5
        value_7 = local_t2p_l8140_9c520951ad_5
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        value_9 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_7, "lastEffect", value_8, True)
        value_10 = local_t2p_l8140_9c520951ad_5
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_10, "events", value_11, True)
        value_13 = local_t2p_l8140_9c520951ad_5
        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        value_15 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_13, "stores", value_14, True)
        value_16 = local_t2p_l8140_9c520951ad_5
        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        value_18 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_16, "memoCache", value_17, True)
        value_19 = local_t2p_l8140_9c520951ad_5
        value_20 = value_19
        return value_20
        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_21
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_dom_client_mjs_t2p_fn_126043_5401790366 = False
def fn_chunk_react_dom_client_mjs_t2p_fn_126043_5401790366(state, local_t2p_l8283_0f840fac32_0, local_t2p_l8284_7ebb15881a_1, local_t2p_l8285_a4008fbf36_2, local_t2p_l8286_d980418465_3, local_t2p_l8287_05b8884359_4, local_t2p_l8288_c93310814b_5, _by_value=False):
    "Generated function: fn_chunk_react_dom_client_mjs_t2p_fn_126043_5401790366"
    if not _by_value:
        local_t2p_l8287_05b8884359_4 = local_t2p_l8287_05b8884359_4._value if not local_t2p_l8287_05b8884359_4._state else local_t2p_l8287_05b8884359_4.get()
        local_t2p_l8288_c93310814b_5 = local_t2p_l8288_c93310814b_5._value if not local_t2p_l8288_c93310814b_5._state else local_t2p_l8288_c93310814b_5.get()
    global _linked_fn_chunk_react_dom_client_mjs_t2p_fn_126043_5401790366, unit_978244ecfe9e, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_chunk_react_dom_client_mjs_t2p_fn_126043_5401790366:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_chunk_react_dom_client_mjs_t2p_fn_126043_5401790366 = True
    try:
        value_7 = "function"
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_7,))
        value_9 = local_t2p_l8288_c93310814b_5
        value_10 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_9, True)
        value_11 = value_10
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
        value_13 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_8, value_12, True)
        value_14 = value_13
        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_14,))
        value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_15, True)
        if value_16:
            value_18 = local_t2p_l8288_c93310814b_5
            value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_20 = local_t2p_l8287_05b8884359_4
            value_21 = _Cell(value_20)
            value_22 = _Vector([value_21], 1)
            local_t2p_l8289_b65e82293f_22 = _Cell(value_22)
            value_24 = local_t2p_l8289_b65e82293f_22
            value_25 = value_24
            value_26 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_18, value_19, value_25, "action", True, True)
            value_17 = value_26
        else:
            value_27 = local_t2p_l8288_c93310814b_5
            value_17 = value_27
        return value_17
        value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_28
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_dom_client_mjs_t2p_call_1261_7ab8860756 = False
def fn_chunk_react_dom_client_mjs_t2p_call_1261_7ab8860756(state, local_t2p_l8304_d892cfca38_0, local_t2p_l8305_48dedec651_1, local_t2p_l8306_74e1a4f7be_2, local_t2p_l8307_f5bd32d237_3, local_t2p_l8308_7c5e99fe4e_4, local_t2p_l8309_9565f4f5bf_5, local_t2p_l8310_df95cc3835_6, _by_value=False):
    "Generated function: fn_chunk_react_dom_client_mjs_t2p_call_1261_7ab8860756"
    if not _by_value:
        local_t2p_l8304_d892cfca38_0 = local_t2p_l8304_d892cfca38_0._value if not local_t2p_l8304_d892cfca38_0._state else local_t2p_l8304_d892cfca38_0.get()
        local_t2p_l8305_48dedec651_1 = local_t2p_l8305_48dedec651_1._value if not local_t2p_l8305_48dedec651_1._state else local_t2p_l8305_48dedec651_1.get()
        local_t2p_l8306_74e1a4f7be_2 = local_t2p_l8306_74e1a4f7be_2._value if not local_t2p_l8306_74e1a4f7be_2._state else local_t2p_l8306_74e1a4f7be_2.get()
        local_t2p_l8307_f5bd32d237_3 = local_t2p_l8307_f5bd32d237_3._value if not local_t2p_l8307_f5bd32d237_3._state else local_t2p_l8307_f5bd32d237_3.get()
        local_t2p_l8308_7c5e99fe4e_4 = local_t2p_l8308_7c5e99fe4e_4._value if not local_t2p_l8308_7c5e99fe4e_4._state else local_t2p_l8308_7c5e99fe4e_4.get()
        local_t2p_l8309_9565f4f5bf_5 = local_t2p_l8309_9565f4f5bf_5._value if not local_t2p_l8309_9565f4f5bf_5._state else local_t2p_l8309_9565f4f5bf_5.get()
        local_t2p_l8310_df95cc3835_6 = local_t2p_l8310_df95cc3835_6._value if not local_t2p_l8310_df95cc3835_6._state else local_t2p_l8310_df95cc3835_6.get()
    global _linked_fn_chunk_react_dom_client_mjs_t2p_call_1261_7ab8860756, unit_4372fc055a5f, unit_51fda80c043a
    if not _linked_fn_chunk_react_dom_client_mjs_t2p_call_1261_7ab8860756:
        from harness._translated.units.apps.web.bootstrap.chunk_react_dom_client_9b75e67564.functions import part_b as unit_4372fc055a5f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_chunk_react_dom_client_mjs_t2p_call_1261_7ab8860756 = True
    try:
        value_8 = local_t2p_l8304_d892cfca38_0
        value_9 = local_t2p_l8305_48dedec651_1
        value_10 = local_t2p_l8306_74e1a4f7be_2
        value_11 = local_t2p_l8310_df95cc3835_6
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l8307_f5bd32d237_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l8308_7c5e99fe4e_4
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l8309_9565f4f5bf_5
        value_18 = _Cell(value_17)
        value_19 = local_t2p_l8310_df95cc3835_6
        value_20 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_19, 0.0, True)
        value_21 = unit_4372fc055a5f.fn_chunk_react_dom_client_mjs_t2p_fn_126138_780d7913e0(state, value_8, value_9, value_10, value_12, value_14, value_16, value_18, value_20, True)
        return value_21
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_dom_client_mjs_t2p_fn_131535_8ec9ce3b65 = False
def fn_chunk_react_dom_client_mjs_t2p_fn_131535_8ec9ce3b65(state, local_t2p_l8685_d076e74253_0, local_t2p_l8686_7786e5ba05_1, local_t2p_l8687_8115c9b34a_2, local_t2p_l8688_3c4b655048_3, local_t2p_l8689_327d988a54_4, local_t2p_l8690_6255b5092b_5, _by_value=False):
    "Generated function: fn_chunk_react_dom_client_mjs_t2p_fn_131535_8ec9ce3b65"
    if not _by_value:
        local_t2p_l8685_d076e74253_0 = local_t2p_l8685_d076e74253_0._value if not local_t2p_l8685_d076e74253_0._state else local_t2p_l8685_d076e74253_0.get()
    global _linked_fn_chunk_react_dom_client_mjs_t2p_fn_131535_8ec9ce3b65, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_chunk_react_dom_client_mjs_t2p_fn_131535_8ec9ce3b65:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_chunk_react_dom_client_mjs_t2p_fn_131535_8ec9ce3b65 = True
    try:
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "latestGetSnapshot", True, True)
        local_t2p_l8691_62e7f74b7f_7 = value_7
        value_9 = local_t2p_l8691_62e7f74b7f_7
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_9, value_10, True)
        value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "nextValue", True, True)
        local_t2p_l8692_3a489c1c18_12 = value_12
        value_14 = local_t2p_l8692_3a489c1c18_12
        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_16 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_14, value_15, True)
        value_17 = local_t2p_l8691_62e7f74b7f_7
        value_18 = local_t2p_l8690_6255b5092b_5._value if not local_t2p_l8690_6255b5092b_5._state else local_t2p_l8690_6255b5092b_5.get()
        value_19 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_18, "getSnapshot", True)
        value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_17, value_19, True)
        value_21 = local_t2p_l8690_6255b5092b_5._value if not local_t2p_l8690_6255b5092b_5._state else local_t2p_l8690_6255b5092b_5.get()
        value_22 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_21, "value", True)
        local_t2p_l8693_6868e41c8a_22 = value_22
        value_24 = local_t2p_l8693_6868e41c8a_22
        local_t2p_l8690_6255b5092b_5._value = value_24
        local_t2p_l8690_6255b5092b_5._state = 0
        value_25 = local_t2p_l8693_6868e41c8a_22
        value_26 = value_25
        value_27 = value_26
        value_28 = None
        try:
            try:
                value_30 = local_t2p_l8692_3a489c1c18_12
                value_31 = local_t2p_l8691_62e7f74b7f_7
                value_32 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_31, True)
                value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                value_34 = _Vector([], 0)
                local_t2p_l8694_07ccf5dffe_34 = _Cell(value_34)
                value_36 = local_t2p_l8694_07ccf5dffe_34
                value_37 = value_36
                value_38 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_32, value_33, value_37, "latestGetSnapshot", True, True)
                value_39 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_30, value_38, True)
                value_40 = local_t2p_l8685_d076e74253_0
                value_41 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_40, True)
                value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                value_43 = local_t2p_l8690_6255b5092b_5._value if not local_t2p_l8690_6255b5092b_5._state else local_t2p_l8690_6255b5092b_5.get()
                value_44 = _Cell(value_43)
                value_45 = local_t2p_l8692_3a489c1c18_12
                value_46 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_45, True)
                value_47 = _Cell(value_46)
                value_48 = _Vector([value_44, value_47], 2)
                local_t2p_l8695_000974786d_48 = _Cell(value_48)
                value_50 = local_t2p_l8695_000974786d_48
                value_51 = value_50
                value_52 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_41, value_42, value_51, "objectIs", True, True)
                value_53 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_52, True)
                value_54 = not (value_53)
                value_55 = value_54
                value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_55,))
                raise _Return(value_56)
            except _Thrown as value_29:
                if value_29.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l8696_af7e592c4f_56 = _Cell(value_29.value)
                    value_58 = 0.0
                    value_59 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_58,))
                    value_60 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_59, True)
                    value_61 = not (value_60)
                    value_62 = value_61
                    value_63 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_62,))
                    raise _Return(value_63)
                else:
                    raise
        except BaseException as value_29:
            value_28 = value_29
        if not isinstance(value_28, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_28):
                    pass
            except BaseException as value_29:
                value_28 = value_29
        if value_28 is not None:
            raise value_28
        value_64 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_64)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_dom_client_mjs_t2p_fn_134925_5cc23ac73f = False
def fn_chunk_react_dom_client_mjs_t2p_fn_134925_5cc23ac73f(state, local_t2p_l8978_169e11ac19_0, local_t2p_l8979_68e80f2bde_1, local_t2p_l8980_aa313b158a_2, local_t2p_l8981_158537e77e_3, local_t2p_l8982_f42d8ad2c8_4, local_t2p_l8983_87911e8ea3_5, local_t2p_l8984_27f876b338_6, local_t2p_l8985_9af7dabf29_7, _by_value=False):
    "Generated function: fn_chunk_react_dom_client_mjs_t2p_fn_134925_5cc23ac73f"
    if not _by_value:
        local_t2p_l8978_169e11ac19_0 = local_t2p_l8978_169e11ac19_0._value if not local_t2p_l8978_169e11ac19_0._state else local_t2p_l8978_169e11ac19_0.get()
        local_t2p_l8983_87911e8ea3_5 = local_t2p_l8983_87911e8ea3_5._value if not local_t2p_l8983_87911e8ea3_5._state else local_t2p_l8983_87911e8ea3_5.get()
        local_t2p_l8985_9af7dabf29_7 = local_t2p_l8985_9af7dabf29_7._value if not local_t2p_l8985_9af7dabf29_7._state else local_t2p_l8985_9af7dabf29_7.get()
    global _linked_fn_chunk_react_dom_client_mjs_t2p_fn_134925_5cc23ac73f, unit_4d89f1d7a209, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_chunk_react_dom_client_mjs_t2p_fn_134925_5cc23ac73f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_chunk_react_dom_client_mjs_t2p_fn_134925_5cc23ac73f = True
    try:
        value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "last", True, True)
        local_t2p_l8986_9e1594119c_9 = value_9
        value_11 = local_t2p_l8986_9e1594119c_9
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_11, value_12, True)
        value_14 = local_t2p_l8986_9e1594119c_9
        value_15 = local_t2p_l8983_87911e8ea3_5
        value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_15, "pending", True)
        value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_14, value_16, True)
        value_18 = local_t2p_l8983_87911e8ea3_5
        local_t2p_l8987_7111f1d215_18 = value_18
        value_20 = "pending"
        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_20,))
        local_t2p_l8988_929a1b6b56_21 = value_21
        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        local_t2p_l8989_2bd89d2793_23 = value_23
        value_25 = local_t2p_l8987_7111f1d215_18
        value_26 = local_t2p_l8988_929a1b6b56_21
        value_27 = local_t2p_l8989_2bd89d2793_23
        value_28 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_25, value_26, value_27, True, True)
        value_29 = local_t2p_l8989_2bd89d2793_23
        value_30 = value_29
        value_31 = value_30
        value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        value_33 = local_t2p_l8986_9e1594119c_9
        value_34 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_33, True)
        value_35 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_32, value_34, True)
        value_36 = not (value_35)
        value_37 = value_36
        value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_37,))
        value_39 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_38, True)
        if value_39:
            value_40 = local_t2p_l8986_9e1594119c_9
            value_41 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_40, True)
            value_42 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_41, "next", True)
            local_t2p_l8990_bee7e11d3a_42 = value_42
            value_44 = local_t2p_l8986_9e1594119c_9
            value_45 = local_t2p_l8990_bee7e11d3a_42
            value_46 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_44, value_45, True)
            value_47 = local_t2p_l8990_bee7e11d3a_42
            value_48 = value_47
            value_49 = value_48
            local_t2p_l8991_72468b91fc_49 = True
            while True:
                value_51 = local_t2p_l8991_72468b91fc_49
                value_52 = value_51
                if not value_51:
                    value_53 = local_t2p_l8984_27f876b338_6._value if not local_t2p_l8984_27f876b338_6._state else local_t2p_l8984_27f876b338_6.get()
                    value_54 = local_t2p_l8986_9e1594119c_9
                    value_55 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_54, True)
                    value_56 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_53, value_55, True)
                    value_57 = not (value_56)
                    value_58 = value_57
                    value_59 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_58,))
                    value_60 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_59, True)
                    value_52 = value_60
                value_61 = value_52
                if not value_61:
                    break
                try:
                    local_t2p_l8991_72468b91fc_49 = False
                    value_62 = local_t2p_l8984_27f876b338_6._value if not local_t2p_l8984_27f876b338_6._state else local_t2p_l8984_27f876b338_6.get()
                    local_t2p_l8992_17b7f4b474_62 = value_62
                    value_64 = "status"
                    value_65 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_64,))
                    local_t2p_l8993_591b43704d_65 = value_65
                    value_67 = "rejected"
                    value_68 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_67,))
                    local_t2p_l8994_6036313b99_68 = value_68
                    value_70 = local_t2p_l8992_17b7f4b474_62
                    value_71 = local_t2p_l8993_591b43704d_65
                    value_72 = local_t2p_l8994_6036313b99_68
                    value_73 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_70, value_71, value_72, True, True)
                    value_74 = local_t2p_l8994_6036313b99_68
                    value_75 = value_74
                    value_76 = value_75
                    value_77 = local_t2p_l8984_27f876b338_6._value if not local_t2p_l8984_27f876b338_6._state else local_t2p_l8984_27f876b338_6.get()
                    local_t2p_l8995_65b2c6da0a_77 = value_77
                    value_79 = "reason"
                    value_80 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_79,))
                    local_t2p_l8996_2f3b82907c_80 = value_80
                    value_82 = local_t2p_l8985_9af7dabf29_7
                    local_t2p_l8997_f257793225_82 = value_82
                    value_84 = local_t2p_l8995_65b2c6da0a_77
                    value_85 = local_t2p_l8996_2f3b82907c_80
                    value_86 = local_t2p_l8997_f257793225_82
                    value_87 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_84, value_85, value_86, True, True)
                    value_88 = local_t2p_l8997_f257793225_82
                    value_89 = value_88
                    value_90 = value_89
                    value_91 = local_t2p_l8978_169e11ac19_0
                    value_92 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_91, True)
                    value_93 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    value_94 = local_t2p_l8984_27f876b338_6._value if not local_t2p_l8984_27f876b338_6._state else local_t2p_l8984_27f876b338_6.get()
                    value_95 = _Cell(value_94)
                    value_96 = _Vector([value_95], 1)
                    local_t2p_l8998_a0a3794f28_96 = _Cell(value_96)
                    value_98 = local_t2p_l8998_a0a3794f28_96
                    value_99 = value_98
                    value_100 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_92, value_93, value_99, "notifyActionListeners", True, True)
                    value_101 = local_t2p_l8984_27f876b338_6._value if not local_t2p_l8984_27f876b338_6._state else local_t2p_l8984_27f876b338_6.get()
                    value_102 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_101, "next", True)
                    local_t2p_l8999_d5be485633_102 = value_102
                    value_104 = local_t2p_l8999_d5be485633_102
                    local_t2p_l8984_27f876b338_6._value = value_104
                    local_t2p_l8984_27f876b338_6._state = 0
                    value_105 = local_t2p_l8999_d5be485633_102
                    value_106 = value_105
                    value_107 = value_106
                    value_108 = value_107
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
        value_109 = local_t2p_l8983_87911e8ea3_5
        local_t2p_l9000_9d99330696_109 = value_109
        value_111 = "action"
        value_112 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_111,))
        local_t2p_l9001_7febbc696b_112 = value_112
        value_114 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        local_t2p_l9002_78eb36ec59_114 = value_114
        value_116 = local_t2p_l9000_9d99330696_109
        value_117 = local_t2p_l9001_7febbc696b_112
        value_118 = local_t2p_l9002_78eb36ec59_114
        value_119 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_116, value_117, value_118, True, True)
        value_120 = local_t2p_l9002_78eb36ec59_114
        value_121 = value_120
        value_122 = value_121
        value_123 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_123
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_dom_client_mjs_t2p_call_1377_cceb9a4085 = False
def fn_chunk_react_dom_client_mjs_t2p_call_1377_cceb9a4085(state, local_t2p_l9195_6eee73c39e_0, local_t2p_l9196_823b990e43_1, local_t2p_l9197_3b2d3811ec_2, local_t2p_l9198_8b44da5866_3, local_t2p_l9199_758a1a35df_4, local_t2p_l9200_b5b741cffa_5, local_t2p_l9201_9191cd3c51_6, local_t2p_l9202_e4241bcdf9_7, local_t2p_l9203_4d4bd5fe7e_8, local_t2p_l9204_396033fbe9_9, local_t2p_l9205_dd642022c7_10, local_t2p_l9206_e58c0e8821_11, local_t2p_l9207_9220ef5ca9_12, local_t2p_l9208_bb8347f911_13, local_t2p_l9209_513bce0959_14, _by_value=False):
    "Generated function: fn_chunk_react_dom_client_mjs_t2p_call_1377_cceb9a4085"
    if not _by_value:
        local_t2p_l9195_6eee73c39e_0 = local_t2p_l9195_6eee73c39e_0._value if not local_t2p_l9195_6eee73c39e_0._state else local_t2p_l9195_6eee73c39e_0.get()
        local_t2p_l9196_823b990e43_1 = local_t2p_l9196_823b990e43_1._value if not local_t2p_l9196_823b990e43_1._state else local_t2p_l9196_823b990e43_1.get()
        local_t2p_l9197_3b2d3811ec_2 = local_t2p_l9197_3b2d3811ec_2._value if not local_t2p_l9197_3b2d3811ec_2._state else local_t2p_l9197_3b2d3811ec_2.get()
        local_t2p_l9198_8b44da5866_3 = local_t2p_l9198_8b44da5866_3._value if not local_t2p_l9198_8b44da5866_3._state else local_t2p_l9198_8b44da5866_3.get()
        local_t2p_l9199_758a1a35df_4 = local_t2p_l9199_758a1a35df_4._value if not local_t2p_l9199_758a1a35df_4._state else local_t2p_l9199_758a1a35df_4.get()
        local_t2p_l9200_b5b741cffa_5 = local_t2p_l9200_b5b741cffa_5._value if not local_t2p_l9200_b5b741cffa_5._state else local_t2p_l9200_b5b741cffa_5.get()
        local_t2p_l9201_9191cd3c51_6 = local_t2p_l9201_9191cd3c51_6._value if not local_t2p_l9201_9191cd3c51_6._state else local_t2p_l9201_9191cd3c51_6.get()
        local_t2p_l9202_e4241bcdf9_7 = local_t2p_l9202_e4241bcdf9_7._value if not local_t2p_l9202_e4241bcdf9_7._state else local_t2p_l9202_e4241bcdf9_7.get()
        local_t2p_l9203_4d4bd5fe7e_8 = local_t2p_l9203_4d4bd5fe7e_8._value if not local_t2p_l9203_4d4bd5fe7e_8._state else local_t2p_l9203_4d4bd5fe7e_8.get()
        local_t2p_l9204_396033fbe9_9 = local_t2p_l9204_396033fbe9_9._value if not local_t2p_l9204_396033fbe9_9._state else local_t2p_l9204_396033fbe9_9.get()
        local_t2p_l9205_dd642022c7_10 = local_t2p_l9205_dd642022c7_10._value if not local_t2p_l9205_dd642022c7_10._state else local_t2p_l9205_dd642022c7_10.get()
        local_t2p_l9206_e58c0e8821_11 = local_t2p_l9206_e58c0e8821_11._value if not local_t2p_l9206_e58c0e8821_11._state else local_t2p_l9206_e58c0e8821_11.get()
        local_t2p_l9207_9220ef5ca9_12 = local_t2p_l9207_9220ef5ca9_12._value if not local_t2p_l9207_9220ef5ca9_12._state else local_t2p_l9207_9220ef5ca9_12.get()
        local_t2p_l9208_bb8347f911_13 = local_t2p_l9208_bb8347f911_13._value if not local_t2p_l9208_bb8347f911_13._state else local_t2p_l9208_bb8347f911_13.get()
        local_t2p_l9209_513bce0959_14 = local_t2p_l9209_513bce0959_14._value if not local_t2p_l9209_513bce0959_14._state else local_t2p_l9209_513bce0959_14.get()
    global _linked_fn_chunk_react_dom_client_mjs_t2p_call_1377_cceb9a4085, unit_16cbb68aee06, unit_51fda80c043a
    if not _linked_fn_chunk_react_dom_client_mjs_t2p_call_1377_cceb9a4085:
        from harness._translated.units.apps.web.bootstrap.chunk_react_dom_client_9b75e67564.functions import part_6 as unit_16cbb68aee06
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_chunk_react_dom_client_mjs_t2p_call_1377_cceb9a4085 = True
    try:
        value_16 = local_t2p_l9195_6eee73c39e_0
        value_17 = local_t2p_l9196_823b990e43_1
        value_18 = local_t2p_l9197_3b2d3811ec_2
        value_19 = local_t2p_l9198_8b44da5866_3
        value_20 = local_t2p_l9199_758a1a35df_4
        value_21 = local_t2p_l9200_b5b741cffa_5
        value_22 = local_t2p_l9201_9191cd3c51_6
        value_23 = local_t2p_l9202_e4241bcdf9_7
        value_24 = local_t2p_l9203_4d4bd5fe7e_8
        value_25 = local_t2p_l9204_396033fbe9_9
        value_26 = local_t2p_l9205_dd642022c7_10
        value_27 = local_t2p_l9209_513bce0959_14
        value_28 = _Cell(value_27)
        value_29 = local_t2p_l9206_e58c0e8821_11
        value_30 = _Cell(value_29)
        value_31 = local_t2p_l9207_9220ef5ca9_12
        value_32 = _Cell(value_31)
        value_33 = local_t2p_l9208_bb8347f911_13
        value_34 = _Cell(value_33)
        value_35 = local_t2p_l9209_513bce0959_14
        value_36 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_35, 0.0, True)
        value_37 = _Cell(value_36)
        value_38 = local_t2p_l9209_513bce0959_14
        value_39 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_38, 1.0, True)
        value_40 = _Cell(value_39)
        value_41 = local_t2p_l9209_513bce0959_14
        value_42 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_41, 2.0, True)
        value_43 = unit_16cbb68aee06.fn_chunk_react_dom_client_mjs_t2p_fn_137787_4f2d2936ef(state, value_16, value_17, value_18, value_19, value_20, value_21, value_22, value_23, value_24, value_25, value_26, value_28, value_30, value_32, value_34, value_37, value_40, value_42, True)
        return value_43
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_dom_client_mjs_t2p_call_1426_f256c473a7 = False
def fn_chunk_react_dom_client_mjs_t2p_call_1426_f256c473a7(state, local_t2p_l9717_d072180e87_0, local_t2p_l9718_e189d08fd9_1, local_t2p_l9719_49cc60a26a_2, local_t2p_l9720_56f23eb6d1_3, local_t2p_l9721_3536af5863_4, local_t2p_l9722_7fc1bc3de0_5, local_t2p_l9723_4d0cbfbeab_6, local_t2p_l9724_f2eb4bfcc8_7, local_t2p_l9725_ef2ce5b6b1_8, local_t2p_l9726_08bf2b26a9_9, local_t2p_l9727_b953ab9487_10, local_t2p_l9728_827aaf292b_11, local_t2p_l9729_acd3e2fc73_12, _by_value=False):
    "Generated function: fn_chunk_react_dom_client_mjs_t2p_call_1426_f256c473a7"
    if not _by_value:
        local_t2p_l9717_d072180e87_0 = local_t2p_l9717_d072180e87_0._value if not local_t2p_l9717_d072180e87_0._state else local_t2p_l9717_d072180e87_0.get()
        local_t2p_l9718_e189d08fd9_1 = local_t2p_l9718_e189d08fd9_1._value if not local_t2p_l9718_e189d08fd9_1._state else local_t2p_l9718_e189d08fd9_1.get()
        local_t2p_l9719_49cc60a26a_2 = local_t2p_l9719_49cc60a26a_2._value if not local_t2p_l9719_49cc60a26a_2._state else local_t2p_l9719_49cc60a26a_2.get()
        local_t2p_l9720_56f23eb6d1_3 = local_t2p_l9720_56f23eb6d1_3._value if not local_t2p_l9720_56f23eb6d1_3._state else local_t2p_l9720_56f23eb6d1_3.get()
        local_t2p_l9721_3536af5863_4 = local_t2p_l9721_3536af5863_4._value if not local_t2p_l9721_3536af5863_4._state else local_t2p_l9721_3536af5863_4.get()
        local_t2p_l9722_7fc1bc3de0_5 = local_t2p_l9722_7fc1bc3de0_5._value if not local_t2p_l9722_7fc1bc3de0_5._state else local_t2p_l9722_7fc1bc3de0_5.get()
        local_t2p_l9723_4d0cbfbeab_6 = local_t2p_l9723_4d0cbfbeab_6._value if not local_t2p_l9723_4d0cbfbeab_6._state else local_t2p_l9723_4d0cbfbeab_6.get()
        local_t2p_l9724_f2eb4bfcc8_7 = local_t2p_l9724_f2eb4bfcc8_7._value if not local_t2p_l9724_f2eb4bfcc8_7._state else local_t2p_l9724_f2eb4bfcc8_7.get()
        local_t2p_l9725_ef2ce5b6b1_8 = local_t2p_l9725_ef2ce5b6b1_8._value if not local_t2p_l9725_ef2ce5b6b1_8._state else local_t2p_l9725_ef2ce5b6b1_8.get()
        local_t2p_l9726_08bf2b26a9_9 = local_t2p_l9726_08bf2b26a9_9._value if not local_t2p_l9726_08bf2b26a9_9._state else local_t2p_l9726_08bf2b26a9_9.get()
        local_t2p_l9727_b953ab9487_10 = local_t2p_l9727_b953ab9487_10._value if not local_t2p_l9727_b953ab9487_10._state else local_t2p_l9727_b953ab9487_10.get()
        local_t2p_l9728_827aaf292b_11 = local_t2p_l9728_827aaf292b_11._value if not local_t2p_l9728_827aaf292b_11._state else local_t2p_l9728_827aaf292b_11.get()
        local_t2p_l9729_acd3e2fc73_12 = local_t2p_l9729_acd3e2fc73_12._value if not local_t2p_l9729_acd3e2fc73_12._state else local_t2p_l9729_acd3e2fc73_12.get()
    global _linked_fn_chunk_react_dom_client_mjs_t2p_call_1426_f256c473a7, unit_51fda80c043a, unit_b4b7c03c12ae
    if not _linked_fn_chunk_react_dom_client_mjs_t2p_call_1426_f256c473a7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.apps.web.bootstrap.chunk_react_dom_client_9b75e67564.functions import part_7 as unit_b4b7c03c12ae
        _linked_fn_chunk_react_dom_client_mjs_t2p_call_1426_f256c473a7 = True
    try:
        value_14 = local_t2p_l9717_d072180e87_0
        value_15 = local_t2p_l9718_e189d08fd9_1
        value_16 = local_t2p_l9719_49cc60a26a_2
        value_17 = local_t2p_l9720_56f23eb6d1_3
        value_18 = local_t2p_l9721_3536af5863_4
        value_19 = local_t2p_l9722_7fc1bc3de0_5
        value_20 = local_t2p_l9723_4d0cbfbeab_6
        value_21 = local_t2p_l9724_f2eb4bfcc8_7
        value_22 = local_t2p_l9725_ef2ce5b6b1_8
        value_23 = local_t2p_l9729_acd3e2fc73_12
        value_24 = _Cell(value_23)
        value_25 = local_t2p_l9726_08bf2b26a9_9
        value_26 = _Cell(value_25)
        value_27 = local_t2p_l9727_b953ab9487_10
        value_28 = _Cell(value_27)
        value_29 = local_t2p_l9728_827aaf292b_11
        value_30 = _Cell(value_29)
        value_31 = local_t2p_l9729_acd3e2fc73_12
        value_32 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_31, 0.0, True)
        value_33 = _Cell(value_32)
        value_34 = local_t2p_l9729_acd3e2fc73_12
        value_35 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_34, 1.0, True)
        value_36 = local_t2p_l9729_acd3e2fc73_12
        value_37 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_36, 2.0, True)
        value_38 = local_t2p_l9729_acd3e2fc73_12
        value_39 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_38, 3.0, True)
        value_40 = unit_b4b7c03c12ae.fn_chunk_react_dom_client_mjs_t2p_fn_142647_060a524bed(state, value_14, value_15, value_16, value_17, value_18, value_19, value_20, value_21, value_22, value_24, value_26, value_28, value_30, value_33, value_35, value_37, value_39, True)
        return value_40
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_dom_client_mjs_t2p_call_1459_66127d73c3 = False
def fn_chunk_react_dom_client_mjs_t2p_call_1459_66127d73c3(state, local_t2p_l9942_f85e688bc3_0, local_t2p_l9943_a89b3c1ed4_1, local_t2p_l9944_c9cdcd4459_2, local_t2p_l9945_5d273e6678_3, local_t2p_l9946_c4e2b4363a_4, _by_value=False):
    "Generated function: fn_chunk_react_dom_client_mjs_t2p_call_1459_66127d73c3"
    if not _by_value:
        local_t2p_l9942_f85e688bc3_0 = local_t2p_l9942_f85e688bc3_0._value if not local_t2p_l9942_f85e688bc3_0._state else local_t2p_l9942_f85e688bc3_0.get()
        local_t2p_l9943_a89b3c1ed4_1 = local_t2p_l9943_a89b3c1ed4_1._value if not local_t2p_l9943_a89b3c1ed4_1._state else local_t2p_l9943_a89b3c1ed4_1.get()
        local_t2p_l9944_c9cdcd4459_2 = local_t2p_l9944_c9cdcd4459_2._value if not local_t2p_l9944_c9cdcd4459_2._state else local_t2p_l9944_c9cdcd4459_2.get()
        local_t2p_l9945_5d273e6678_3 = local_t2p_l9945_5d273e6678_3._value if not local_t2p_l9945_5d273e6678_3._state else local_t2p_l9945_5d273e6678_3.get()
        local_t2p_l9946_c4e2b4363a_4 = local_t2p_l9946_c4e2b4363a_4._value if not local_t2p_l9946_c4e2b4363a_4._state else local_t2p_l9946_c4e2b4363a_4.get()
    global _linked_fn_chunk_react_dom_client_mjs_t2p_call_1459_66127d73c3, unit_16cbb68aee06
    if not _linked_fn_chunk_react_dom_client_mjs_t2p_call_1459_66127d73c3:
        from harness._translated.units.apps.web.bootstrap.chunk_react_dom_client_9b75e67564.functions import part_6 as unit_16cbb68aee06
        _linked_fn_chunk_react_dom_client_mjs_t2p_call_1459_66127d73c3 = True
    try:
        value_6 = local_t2p_l9942_f85e688bc3_0
        value_7 = local_t2p_l9946_c4e2b4363a_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l9943_a89b3c1ed4_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l9944_c9cdcd4459_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l9945_5d273e6678_3
        value_14 = _Cell(value_13)
        value_15 = unit_16cbb68aee06.fn_chunk_react_dom_client_mjs_t2p_fn_145929_d6a4f2f77d(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_dom_client_mjs_t2p_call_1477_ca80ee4d1c = False
def fn_chunk_react_dom_client_mjs_t2p_call_1477_ca80ee4d1c(state, local_t2p_l10118_ec759eb0ac_0, local_t2p_l10119_eb852ef865_1, local_t2p_l10120_4ae6e877e4_2, local_t2p_l10121_5a0c806da9_3, local_t2p_l10122_50b9fbc216_4, local_t2p_l10123_4b7640a0c3_5, local_t2p_l10124_29b487df43_6, local_t2p_l10125_07da31d8e1_7, local_t2p_l10126_a4aed2b950_8, _by_value=False):
    "Generated function: fn_chunk_react_dom_client_mjs_t2p_call_1477_ca80ee4d1c"
    if not _by_value:
        local_t2p_l10118_ec759eb0ac_0 = local_t2p_l10118_ec759eb0ac_0._value if not local_t2p_l10118_ec759eb0ac_0._state else local_t2p_l10118_ec759eb0ac_0.get()
        local_t2p_l10119_eb852ef865_1 = local_t2p_l10119_eb852ef865_1._value if not local_t2p_l10119_eb852ef865_1._state else local_t2p_l10119_eb852ef865_1.get()
        local_t2p_l10120_4ae6e877e4_2 = local_t2p_l10120_4ae6e877e4_2._value if not local_t2p_l10120_4ae6e877e4_2._state else local_t2p_l10120_4ae6e877e4_2.get()
        local_t2p_l10121_5a0c806da9_3 = local_t2p_l10121_5a0c806da9_3._value if not local_t2p_l10121_5a0c806da9_3._state else local_t2p_l10121_5a0c806da9_3.get()
        local_t2p_l10122_50b9fbc216_4 = local_t2p_l10122_50b9fbc216_4._value if not local_t2p_l10122_50b9fbc216_4._state else local_t2p_l10122_50b9fbc216_4.get()
        local_t2p_l10123_4b7640a0c3_5 = local_t2p_l10123_4b7640a0c3_5._value if not local_t2p_l10123_4b7640a0c3_5._state else local_t2p_l10123_4b7640a0c3_5.get()
        local_t2p_l10124_29b487df43_6 = local_t2p_l10124_29b487df43_6._value if not local_t2p_l10124_29b487df43_6._state else local_t2p_l10124_29b487df43_6.get()
        local_t2p_l10125_07da31d8e1_7 = local_t2p_l10125_07da31d8e1_7._value if not local_t2p_l10125_07da31d8e1_7._state else local_t2p_l10125_07da31d8e1_7.get()
        local_t2p_l10126_a4aed2b950_8 = local_t2p_l10126_a4aed2b950_8._value if not local_t2p_l10126_a4aed2b950_8._state else local_t2p_l10126_a4aed2b950_8.get()
    global _linked_fn_chunk_react_dom_client_mjs_t2p_call_1477_ca80ee4d1c, unit_51fda80c043a, unit_6eccc1574345
    if not _linked_fn_chunk_react_dom_client_mjs_t2p_call_1477_ca80ee4d1c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.apps.web.bootstrap.chunk_react_dom_client_9b75e67564.functions import part_5 as unit_6eccc1574345
        _linked_fn_chunk_react_dom_client_mjs_t2p_call_1477_ca80ee4d1c = True
    try:
        value_10 = local_t2p_l10118_ec759eb0ac_0
        value_11 = local_t2p_l10119_eb852ef865_1
        value_12 = local_t2p_l10120_4ae6e877e4_2
        value_13 = local_t2p_l10121_5a0c806da9_3
        value_14 = local_t2p_l10122_50b9fbc216_4
        value_15 = local_t2p_l10126_a4aed2b950_8
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l10123_4b7640a0c3_5
        value_18 = _Cell(value_17)
        value_19 = local_t2p_l10124_29b487df43_6
        value_20 = _Cell(value_19)
        value_21 = local_t2p_l10125_07da31d8e1_7
        value_22 = _Cell(value_21)
        value_23 = local_t2p_l10126_a4aed2b950_8
        value_24 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_23, 0.0, True)
        value_25 = local_t2p_l10126_a4aed2b950_8
        value_26 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_25, 1.0, True)
        value_27 = _Cell(value_26)
        value_28 = local_t2p_l10126_a4aed2b950_8
        value_29 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_28, 2.0, True)
        value_30 = local_t2p_l10126_a4aed2b950_8
        value_31 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_30, 3.0, True)
        value_32 = _Cell(value_31)
        value_33 = unit_6eccc1574345.fn_chunk_react_dom_client_mjs_t2p_fn_147774_6e9d2f3d6a(state, value_10, value_11, value_12, value_13, value_14, value_16, value_18, value_20, value_22, value_24, value_27, value_29, value_32, True)
        return value_33
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_dom_client_mjs_t2p_fn_160124_8307e2b76b = False
def fn_chunk_react_dom_client_mjs_t2p_fn_160124_8307e2b76b(state, local_t2p_l10411_4c44d386e7_0, local_t2p_l10412_5f43685bd9_1, local_t2p_l10413_e02c12ac4a_2, local_t2p_l10414_31c774f799_3, local_t2p_l10415_077874bbf4_4, local_t2p_l10416_5f695f13c1_5, local_t2p_l10417_14b2db633b_6, local_t2p_l10418_ec4ad75681_7, local_t2p_l10419_5a3491dcdd_8, _by_value=False):
    "Generated function: fn_chunk_react_dom_client_mjs_t2p_fn_160124_8307e2b76b"
    if not _by_value:
        local_t2p_l10411_4c44d386e7_0 = local_t2p_l10411_4c44d386e7_0._value if not local_t2p_l10411_4c44d386e7_0._state else local_t2p_l10411_4c44d386e7_0.get()
        local_t2p_l10412_5f43685bd9_1 = local_t2p_l10412_5f43685bd9_1._value if not local_t2p_l10412_5f43685bd9_1._state else local_t2p_l10412_5f43685bd9_1.get()
        local_t2p_l10417_14b2db633b_6 = local_t2p_l10417_14b2db633b_6._value if not local_t2p_l10417_14b2db633b_6._state else local_t2p_l10417_14b2db633b_6.get()
        local_t2p_l10418_ec4ad75681_7 = local_t2p_l10418_ec4ad75681_7._value if not local_t2p_l10418_ec4ad75681_7._state else local_t2p_l10418_ec4ad75681_7.get()
    global _linked_fn_chunk_react_dom_client_mjs_t2p_fn_160124_8307e2b76b, unit_232313f05355, unit_4d89f1d7a209, unit_7b3fe7ddb961, unit_7c2967c98267, unit_978244ecfe9e, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_chunk_react_dom_client_mjs_t2p_fn_160124_8307e2b76b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from harness._translated.units.apps.web.bootstrap.chunk_react_dom_client_9b75e67564.functions import part_0 as unit_7c2967c98267
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_chunk_react_dom_client_mjs_t2p_fn_160124_8307e2b76b = True
    try:
        value_10 = local_t2p_l10411_4c44d386e7_0
        value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_10, True)
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_13 = local_t2p_l10419_5a3491dcdd_8._value if not local_t2p_l10419_5a3491dcdd_8._state else local_t2p_l10419_5a3491dcdd_8.get()
        value_14 = _Cell(value_13)
        value_15 = _Vector([value_14], 1)
        local_t2p_l10420_e6ff0cb48c_15 = _Cell(value_15)
        value_17 = local_t2p_l10420_e6ff0cb48c_15
        value_18 = value_17
        value_19 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_11, value_12, value_18, "createUpdate", True, True)
        local_t2p_l10421_701c3cd68c_19 = value_19
        value_21 = local_t2p_l10421_701c3cd68c_19
        local_t2p_l10419_5a3491dcdd_8._value = value_21
        local_t2p_l10419_5a3491dcdd_8._state = 0
        value_22 = local_t2p_l10421_701c3cd68c_19
        value_23 = value_22
        value_24 = value_23
        value_25 = local_t2p_l10419_5a3491dcdd_8._value if not local_t2p_l10419_5a3491dcdd_8._state else local_t2p_l10419_5a3491dcdd_8.get()
        local_t2p_l10422_6df1682e16_25 = value_25
        value_27 = "tag"
        value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_27,))
        local_t2p_l10423_f90c00af34_28 = value_28
        value_30 = 3.0
        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_30,))
        local_t2p_l10424_3e78e14657_31 = value_31
        value_33 = local_t2p_l10422_6df1682e16_25
        value_34 = local_t2p_l10423_f90c00af34_28
        value_35 = local_t2p_l10424_3e78e14657_31
        value_36 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_33, value_34, value_35, True, True)
        value_37 = local_t2p_l10424_3e78e14657_31
        value_38 = value_37
        value_39 = value_38
        value_40 = local_t2p_l10419_5a3491dcdd_8._value if not local_t2p_l10419_5a3491dcdd_8._state else local_t2p_l10419_5a3491dcdd_8.get()
        local_t2p_l10425_848d5c9601_40 = value_40
        value_42 = "payload"
        value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_42,))
        local_t2p_l10426_509dc4bf1b_43 = value_43
        value_45 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l10427_8bea8a8736_45 = value_45
        value_47 = local_t2p_l10427_8bea8a8736_45
        value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        value_49 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_47, "element", value_48, True)
        value_50 = local_t2p_l10427_8bea8a8736_45
        value_51 = value_50
        local_t2p_l10428_93b826fedc_51 = value_51
        value_53 = local_t2p_l10425_848d5c9601_40
        value_54 = local_t2p_l10426_509dc4bf1b_43
        value_55 = local_t2p_l10428_93b826fedc_51
        value_56 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_53, value_54, value_55, True, True)
        value_57 = local_t2p_l10428_93b826fedc_51
        value_58 = value_57
        value_59 = value_58
        value_60 = local_t2p_l10419_5a3491dcdd_8._value if not local_t2p_l10419_5a3491dcdd_8._state else local_t2p_l10419_5a3491dcdd_8.get()
        local_t2p_l10429_d9875622af_60 = value_60
        value_62 = "callback"
        value_63 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_62,))
        local_t2p_l10430_29e97db412_63 = value_63
        value_65 = local_t2p_l10412_5f43685bd9_1
        value_66 = _Cell(value_65)
        value_67 = local_t2p_l10417_14b2db633b_6
        value_68 = _Cell(value_67)
        value_69 = local_t2p_l10418_ec4ad75681_7
        value_70 = _Cell(value_69)
        def value_71(capture0, capture1, capture2):
            def invoke(argument3, argument4, argument5, argument6):
                return unit_7c2967c98267.fn_chunk_react_dom_client_mjs_t2p_call_1602_ef2d330503(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
            def clone():
                value_72 = capture0._value if not capture0._state else capture0.get()
                value_73 = _Cell(value_72)
                value_74 = capture1._value if not capture1._state else capture1.get()
                value_75 = _storage._copy_e18b50ad06c684(value_74, True)
                value_76 = _Cell(value_75)
                value_77 = capture2._value if not capture2._state else capture2.get()
                value_78 = _storage._copy_e18b50ad06c684(value_77, True)
                value_79 = _Cell(value_78)
                return value_71(value_73, value_76, value_79)
            return _Function(unit_7c2967c98267.fn_chunk_react_dom_client_mjs_t2p_call_1602_ef2d330503, invoke, clone, state._function_code(unit_7c2967c98267.fn_chunk_react_dom_client_mjs_t2p_call_1602_ef2d330503), (state, capture0, capture1, capture2,))
        value_80 = value_71(value_66, value_68, value_70)
        value_81 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 0.0, "function(){logUncaughtError(root,errorInfo)}", True, True, value_80, True)
        local_t2p_l10431_d7da1daef8_81 = value_81
        value_83 = local_t2p_l10429_d9875622af_60
        value_84 = local_t2p_l10430_29e97db412_63
        value_85 = local_t2p_l10431_d7da1daef8_81
        value_86 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_83, value_84, value_85, True, True)
        value_87 = local_t2p_l10431_d7da1daef8_81
        value_88 = value_87
        value_89 = value_88
        value_90 = local_t2p_l10419_5a3491dcdd_8._value if not local_t2p_l10419_5a3491dcdd_8._state else local_t2p_l10419_5a3491dcdd_8.get()
        return value_90
        value_91 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_91
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_dom_client_mjs_t2p_call_1611_e723ffdf52 = False
def fn_chunk_react_dom_client_mjs_t2p_call_1611_e723ffdf52(state, local_t2p_l10754_32638fb3bb_0, local_t2p_l10755_77fee1bd43_1, local_t2p_l10756_3a850b2112_2, local_t2p_l10757_ae4fd3b999_3, local_t2p_l10758_a00cc79720_4, local_t2p_l10759_aa668dc8b8_5, local_t2p_l10760_81f518b55a_6, local_t2p_l10761_f606c87af8_7, local_t2p_l10762_fef73e512c_8, local_t2p_l10763_74d2ef7dad_9, local_t2p_l10764_9578d75ab8_10, local_t2p_l10765_ad07df4782_11, local_t2p_l10766_df372de366_12, local_t2p_l10767_ff701160bf_13, local_t2p_l10768_c433d0fe7d_14, local_t2p_l10769_7a9f0e8f3e_15, local_t2p_l10770_6f019e1595_16, local_t2p_l10771_4016515032_17, local_t2p_l10772_45b1b63d31_18, local_t2p_l10773_01a4b27905_19, local_t2p_l10774_40d9553c2e_20, local_t2p_l10775_dd5f1204df_21, _by_value=False):
    "Generated function: fn_chunk_react_dom_client_mjs_t2p_call_1611_e723ffdf52"
    if not _by_value:
        local_t2p_l10754_32638fb3bb_0 = local_t2p_l10754_32638fb3bb_0._value if not local_t2p_l10754_32638fb3bb_0._state else local_t2p_l10754_32638fb3bb_0.get()
        local_t2p_l10755_77fee1bd43_1 = local_t2p_l10755_77fee1bd43_1._value if not local_t2p_l10755_77fee1bd43_1._state else local_t2p_l10755_77fee1bd43_1.get()
        local_t2p_l10756_3a850b2112_2 = local_t2p_l10756_3a850b2112_2._value if not local_t2p_l10756_3a850b2112_2._state else local_t2p_l10756_3a850b2112_2.get()
        local_t2p_l10757_ae4fd3b999_3 = local_t2p_l10757_ae4fd3b999_3._value if not local_t2p_l10757_ae4fd3b999_3._state else local_t2p_l10757_ae4fd3b999_3.get()
        local_t2p_l10758_a00cc79720_4 = local_t2p_l10758_a00cc79720_4._value if not local_t2p_l10758_a00cc79720_4._state else local_t2p_l10758_a00cc79720_4.get()
        local_t2p_l10759_aa668dc8b8_5 = local_t2p_l10759_aa668dc8b8_5._value if not local_t2p_l10759_aa668dc8b8_5._state else local_t2p_l10759_aa668dc8b8_5.get()
        local_t2p_l10760_81f518b55a_6 = local_t2p_l10760_81f518b55a_6._value if not local_t2p_l10760_81f518b55a_6._state else local_t2p_l10760_81f518b55a_6.get()
        local_t2p_l10761_f606c87af8_7 = local_t2p_l10761_f606c87af8_7._value if not local_t2p_l10761_f606c87af8_7._state else local_t2p_l10761_f606c87af8_7.get()
        local_t2p_l10762_fef73e512c_8 = local_t2p_l10762_fef73e512c_8._value if not local_t2p_l10762_fef73e512c_8._state else local_t2p_l10762_fef73e512c_8.get()
        local_t2p_l10763_74d2ef7dad_9 = local_t2p_l10763_74d2ef7dad_9._value if not local_t2p_l10763_74d2ef7dad_9._state else local_t2p_l10763_74d2ef7dad_9.get()
        local_t2p_l10764_9578d75ab8_10 = local_t2p_l10764_9578d75ab8_10._value if not local_t2p_l10764_9578d75ab8_10._state else local_t2p_l10764_9578d75ab8_10.get()
        local_t2p_l10765_ad07df4782_11 = local_t2p_l10765_ad07df4782_11._value if not local_t2p_l10765_ad07df4782_11._state else local_t2p_l10765_ad07df4782_11.get()
        local_t2p_l10766_df372de366_12 = local_t2p_l10766_df372de366_12._value if not local_t2p_l10766_df372de366_12._state else local_t2p_l10766_df372de366_12.get()
        local_t2p_l10767_ff701160bf_13 = local_t2p_l10767_ff701160bf_13._value if not local_t2p_l10767_ff701160bf_13._state else local_t2p_l10767_ff701160bf_13.get()
        local_t2p_l10768_c433d0fe7d_14 = local_t2p_l10768_c433d0fe7d_14._value if not local_t2p_l10768_c433d0fe7d_14._state else local_t2p_l10768_c433d0fe7d_14.get()
        local_t2p_l10769_7a9f0e8f3e_15 = local_t2p_l10769_7a9f0e8f3e_15._value if not local_t2p_l10769_7a9f0e8f3e_15._state else local_t2p_l10769_7a9f0e8f3e_15.get()
        local_t2p_l10770_6f019e1595_16 = local_t2p_l10770_6f019e1595_16._value if not local_t2p_l10770_6f019e1595_16._state else local_t2p_l10770_6f019e1595_16.get()
        local_t2p_l10771_4016515032_17 = local_t2p_l10771_4016515032_17._value if not local_t2p_l10771_4016515032_17._state else local_t2p_l10771_4016515032_17.get()
        local_t2p_l10772_45b1b63d31_18 = local_t2p_l10772_45b1b63d31_18._value if not local_t2p_l10772_45b1b63d31_18._state else local_t2p_l10772_45b1b63d31_18.get()
        local_t2p_l10773_01a4b27905_19 = local_t2p_l10773_01a4b27905_19._value if not local_t2p_l10773_01a4b27905_19._state else local_t2p_l10773_01a4b27905_19.get()
        local_t2p_l10774_40d9553c2e_20 = local_t2p_l10774_40d9553c2e_20._value if not local_t2p_l10774_40d9553c2e_20._state else local_t2p_l10774_40d9553c2e_20.get()
        local_t2p_l10775_dd5f1204df_21 = local_t2p_l10775_dd5f1204df_21._value if not local_t2p_l10775_dd5f1204df_21._state else local_t2p_l10775_dd5f1204df_21.get()
    global _linked_fn_chunk_react_dom_client_mjs_t2p_call_1611_e723ffdf52, unit_4372fc055a5f, unit_51fda80c043a
    if not _linked_fn_chunk_react_dom_client_mjs_t2p_call_1611_e723ffdf52:
        from harness._translated.units.apps.web.bootstrap.chunk_react_dom_client_9b75e67564.functions import part_b as unit_4372fc055a5f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_chunk_react_dom_client_mjs_t2p_call_1611_e723ffdf52 = True
    try:
        value_23 = local_t2p_l10754_32638fb3bb_0
        value_24 = local_t2p_l10755_77fee1bd43_1
        value_25 = local_t2p_l10756_3a850b2112_2
        value_26 = local_t2p_l10757_ae4fd3b999_3
        value_27 = local_t2p_l10758_a00cc79720_4
        value_28 = local_t2p_l10759_aa668dc8b8_5
        value_29 = local_t2p_l10760_81f518b55a_6
        value_30 = local_t2p_l10761_f606c87af8_7
        value_31 = local_t2p_l10762_fef73e512c_8
        value_32 = local_t2p_l10763_74d2ef7dad_9
        value_33 = local_t2p_l10764_9578d75ab8_10
        value_34 = local_t2p_l10765_ad07df4782_11
        value_35 = local_t2p_l10766_df372de366_12
        value_36 = local_t2p_l10767_ff701160bf_13
        value_37 = local_t2p_l10768_c433d0fe7d_14
        value_38 = local_t2p_l10769_7a9f0e8f3e_15
        value_39 = local_t2p_l10770_6f019e1595_16
        value_40 = local_t2p_l10771_4016515032_17
        value_41 = local_t2p_l10775_dd5f1204df_21
        value_42 = _Cell(value_41)
        value_43 = local_t2p_l10772_45b1b63d31_18
        value_44 = _Cell(value_43)
        value_45 = local_t2p_l10773_01a4b27905_19
        value_46 = _Cell(value_45)
        value_47 = local_t2p_l10774_40d9553c2e_20
        value_48 = _Cell(value_47)
        value_49 = local_t2p_l10775_dd5f1204df_21
        value_50 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_49, 0.0, True)
        value_51 = _Cell(value_50)
        value_52 = local_t2p_l10775_dd5f1204df_21
        value_53 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_52, 1.0, True)
        value_54 = _Cell(value_53)
        value_55 = local_t2p_l10775_dd5f1204df_21
        value_56 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_55, 2.0, True)
        value_57 = _Cell(value_56)
        value_58 = local_t2p_l10775_dd5f1204df_21
        value_59 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_58, 3.0, True)
        value_60 = _Cell(value_59)
        value_61 = local_t2p_l10775_dd5f1204df_21
        value_62 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_61, 4.0, True)
        value_63 = _Cell(value_62)
        value_64 = unit_4372fc055a5f.fn_chunk_react_dom_client_mjs_t2p_fn_161183_0f034f2058(state, value_23, value_24, value_25, value_26, value_27, value_28, value_29, value_30, value_31, value_32, value_33, value_34, value_35, value_36, value_37, value_38, value_39, value_40, value_42, value_44, value_46, value_48, value_51, value_54, value_57, value_60, value_63, True)
        return value_64
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_dom_client_mjs_t2p_fn_165351_07dfb2dade = False
def fn_chunk_react_dom_client_mjs_t2p_fn_165351_07dfb2dade(state, local_t2p_l10797_3b89676580_0, local_t2p_l10798_bba7860bc5_1, local_t2p_l10799_e88c6f92c7_2, local_t2p_l10800_638f0d6972_3, local_t2p_l10801_60f7a8d41d_4, local_t2p_l10802_b1d2111e08_5, local_t2p_l10803_a698cea140_6, local_t2p_l10804_ea957d7e39_7, local_t2p_l10805_210563e4f5_8, local_t2p_l10806_d43b4de812_9, local_t2p_l10807_71c8f9dc51_10, local_t2p_l10808_f6bc0c9df7_11, local_t2p_l10809_0acd7664fa_12, local_t2p_l10810_4a2d2282cd_13, local_t2p_l10811_a5854116ec_14, local_t2p_l10812_24d7c5932b_15, local_t2p_l10813_dfffc53ea2_16, local_t2p_l10814_b8b843a86c_17, _by_value=False):
    "Generated function: fn_chunk_react_dom_client_mjs_t2p_fn_165351_07dfb2dade"
    if not _by_value:
        local_t2p_l10797_3b89676580_0 = local_t2p_l10797_3b89676580_0._value if not local_t2p_l10797_3b89676580_0._state else local_t2p_l10797_3b89676580_0.get()
        local_t2p_l10798_bba7860bc5_1 = local_t2p_l10798_bba7860bc5_1._value if not local_t2p_l10798_bba7860bc5_1._state else local_t2p_l10798_bba7860bc5_1.get()
        local_t2p_l10799_e88c6f92c7_2 = local_t2p_l10799_e88c6f92c7_2._value if not local_t2p_l10799_e88c6f92c7_2._state else local_t2p_l10799_e88c6f92c7_2.get()
        local_t2p_l10800_638f0d6972_3 = local_t2p_l10800_638f0d6972_3._value if not local_t2p_l10800_638f0d6972_3._state else local_t2p_l10800_638f0d6972_3.get()
        local_t2p_l10801_60f7a8d41d_4 = local_t2p_l10801_60f7a8d41d_4._value if not local_t2p_l10801_60f7a8d41d_4._state else local_t2p_l10801_60f7a8d41d_4.get()
        local_t2p_l10802_b1d2111e08_5 = local_t2p_l10802_b1d2111e08_5._value if not local_t2p_l10802_b1d2111e08_5._state else local_t2p_l10802_b1d2111e08_5.get()
        local_t2p_l10803_a698cea140_6 = local_t2p_l10803_a698cea140_6._value if not local_t2p_l10803_a698cea140_6._state else local_t2p_l10803_a698cea140_6.get()
        local_t2p_l10804_ea957d7e39_7 = local_t2p_l10804_ea957d7e39_7._value if not local_t2p_l10804_ea957d7e39_7._state else local_t2p_l10804_ea957d7e39_7.get()
        local_t2p_l10805_210563e4f5_8 = local_t2p_l10805_210563e4f5_8._value if not local_t2p_l10805_210563e4f5_8._state else local_t2p_l10805_210563e4f5_8.get()
        local_t2p_l10810_4a2d2282cd_13 = local_t2p_l10810_4a2d2282cd_13._value if not local_t2p_l10810_4a2d2282cd_13._state else local_t2p_l10810_4a2d2282cd_13.get()
        local_t2p_l10811_a5854116ec_14 = local_t2p_l10811_a5854116ec_14._value if not local_t2p_l10811_a5854116ec_14._state else local_t2p_l10811_a5854116ec_14.get()
        local_t2p_l10814_b8b843a86c_17 = local_t2p_l10814_b8b843a86c_17._value if not local_t2p_l10814_b8b843a86c_17._state else local_t2p_l10814_b8b843a86c_17.get()
    global _linked_fn_chunk_react_dom_client_mjs_t2p_fn_165351_07dfb2dade, unit_232313f05355, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_58f9b655bc45, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_fa6768f26563
    if not _linked_fn_chunk_react_dom_client_mjs_t2p_fn_165351_07dfb2dade:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import bitwise_5023304fae as unit_58f9b655bc45
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_chunk_react_dom_client_mjs_t2p_fn_165351_07dfb2dade = True
    try:
        value_19 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "ref", True, True)
        local_t2p_l10815_46b32474c9_19 = value_19
        value_21 = local_t2p_l10815_46b32474c9_19
        value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_23 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_21, value_22, True)
        value_24 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "propsWithoutRef", True, True)
        local_t2p_l10816_84647d3330_24 = value_24
        value_26 = local_t2p_l10816_84647d3330_24
        value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_28 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_26, value_27, True)
        value_29 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "key", True, True)
        local_t2p_l10817_5445becd3e_29 = value_29
        value_31 = local_t2p_l10817_5445becd3e_29
        value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_33 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_31, value_32, True)
        value_34 = local_t2p_l10812_24d7c5932b_15._value if not local_t2p_l10812_24d7c5932b_15._state else local_t2p_l10812_24d7c5932b_15.get()
        value_35 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_34, "render", True)
        local_t2p_l10818_2243395a4b_35 = value_35
        value_37 = local_t2p_l10818_2243395a4b_35
        local_t2p_l10812_24d7c5932b_15._value = value_37
        local_t2p_l10812_24d7c5932b_15._state = 0
        value_38 = local_t2p_l10818_2243395a4b_35
        value_39 = value_38
        value_40 = value_39
        value_41 = local_t2p_l10815_46b32474c9_19
        value_42 = local_t2p_l10811_a5854116ec_14
        value_43 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_42, "ref", True)
        value_44 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_41, value_43, True)
        value_45 = local_t2p_l10813_dfffc53ea2_16._value if not local_t2p_l10813_dfffc53ea2_16._state else local_t2p_l10813_dfffc53ea2_16.get()
        value_46 = "ref"
        value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_46,))
        value_48 = unit_de618a50001c.fn_t2p_rt_core_ts_jsIn_399149____b5af548a2d(state, value_45, value_47, True)
        value_49 = value_48
        value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_49,))
        value_51 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_50, True)
        if value_51:
            value_52 = local_t2p_l10816_84647d3330_24
            value_53 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
            local_t2p_l10819_9f884b9fbf_53 = value_53
            value_55 = local_t2p_l10819_9f884b9fbf_53
            value_56 = value_55
            value_57 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_52, value_56, True)
            value_58 = local_t2p_l10813_dfffc53ea2_16._value if not local_t2p_l10813_dfffc53ea2_16._state else local_t2p_l10813_dfffc53ea2_16.get()
            value_59 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsForInStart_315618____9b34f5d60d(state, value_58, True)
            local_t2p_l10820_159e0e23f9_59 = value_59
            while True:
                value_61 = local_t2p_l10820_159e0e23f9_59
                value_62 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsForInNext_319420____b5da7105ac(state, value_61, True)
                value_63 = value_62
                if not value_63:
                    break
                try:
                    value_64 = local_t2p_l10817_5445becd3e_29
                    value_65 = local_t2p_l10820_159e0e23f9_59
                    value_66 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForInValue_319996____3dbe6c9bc2(state, value_65, True)
                    value_67 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_64, value_66, True)
                    value_68 = "ref"
                    value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_68,))
                    value_70 = local_t2p_l10817_5445becd3e_29
                    value_71 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_70, True)
                    value_72 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_69, value_71, True)
                    value_73 = not (value_72)
                    value_74 = value_73
                    value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_74,))
                    local_t2p_l10821_8e120d9242_75 = value_75
                    value_77 = local_t2p_l10821_8e120d9242_75
                    value_78 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_77, True)
                    if value_78:
                        value_80 = local_t2p_l10816_84647d3330_24
                        value_81 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_80, True)
                        local_t2p_l10822_c41f9e0281_81 = value_81
                        value_83 = local_t2p_l10817_5445becd3e_29
                        value_84 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_83, True)
                        local_t2p_l10823_a0b2cb8f7b_84 = value_84
                        value_86 = local_t2p_l10813_dfffc53ea2_16._value if not local_t2p_l10813_dfffc53ea2_16._state else local_t2p_l10813_dfffc53ea2_16.get()
                        value_87 = local_t2p_l10817_5445becd3e_29
                        value_88 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_87, True)
                        value_89 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_86, value_88, True)
                        local_t2p_l10824_192f45419e_89 = value_89
                        value_91 = local_t2p_l10822_c41f9e0281_81
                        value_92 = local_t2p_l10823_a0b2cb8f7b_84
                        value_93 = local_t2p_l10824_192f45419e_89
                        value_94 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_91, value_92, value_93, True, True)
                        value_95 = local_t2p_l10824_192f45419e_89
                        value_96 = value_95
                        value_97 = value_96
                        value_79 = value_97
                    else:
                        value_98 = local_t2p_l10821_8e120d9242_75
                        value_79 = value_98
                    value_99 = value_79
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
            value_100 = local_t2p_l10813_dfffc53ea2_16._value if not local_t2p_l10813_dfffc53ea2_16._state else local_t2p_l10813_dfffc53ea2_16.get()
            local_t2p_l10825_9e7af3a71b_100 = value_100
            value_102 = local_t2p_l10816_84647d3330_24
            value_103 = local_t2p_l10825_9e7af3a71b_100
            value_104 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_102, value_103, True)
            value_105 = local_t2p_l10825_9e7af3a71b_100
            value_106 = value_105
            value_107 = value_106
        value_108 = local_t2p_l10799_e88c6f92c7_2
        value_109 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_108, True)
        value_110 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_111 = local_t2p_l10811_a5854116ec_14
        value_112 = _Cell(value_111)
        value_113 = _Vector([value_112], 1)
        local_t2p_l10826_93e617a509_113 = _Cell(value_113)
        value_115 = local_t2p_l10826_93e617a509_113
        value_116 = value_115
        value_117 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_109, value_110, value_116, "prepareToReadContext", True, True)
        value_118 = local_t2p_l10800_638f0d6972_3
        value_119 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_118, True)
        value_120 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_121 = local_t2p_l10810_4a2d2282cd_13
        value_122 = _Cell(value_121)
        value_123 = local_t2p_l10811_a5854116ec_14
        value_124 = _Cell(value_123)
        value_125 = local_t2p_l10812_24d7c5932b_15._value if not local_t2p_l10812_24d7c5932b_15._state else local_t2p_l10812_24d7c5932b_15.get()
        value_126 = _Cell(value_125)
        value_127 = local_t2p_l10816_84647d3330_24
        value_128 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_127, True)
        value_129 = _Cell(value_128)
        value_130 = local_t2p_l10815_46b32474c9_19
        value_131 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_130, True)
        value_132 = _Cell(value_131)
        value_133 = local_t2p_l10814_b8b843a86c_17
        value_134 = _Cell(value_133)
        value_135 = _Vector([value_122, value_124, value_126, value_129, value_132, value_134], 6)
        local_t2p_l10827_5fc2089bfc_135 = _Cell(value_135)
        value_137 = local_t2p_l10827_5fc2089bfc_135
        value_138 = value_137
        value_139 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_119, value_120, value_138, "renderWithHooks", True, True)
        local_t2p_l10828_54b0df25ff_139 = value_139
        value_141 = local_t2p_l10828_54b0df25ff_139
        local_t2p_l10813_dfffc53ea2_16._value = value_141
        local_t2p_l10813_dfffc53ea2_16._state = 0
        value_142 = local_t2p_l10828_54b0df25ff_139
        value_143 = value_142
        value_144 = value_143
        value_145 = local_t2p_l10801_60f7a8d41d_4
        value_146 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_145, True)
        value_147 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_148 = _Vector([], 0)
        local_t2p_l10829_0fce69e97f_148 = _Cell(value_148)
        value_150 = local_t2p_l10829_0fce69e97f_148
        value_151 = value_150
        value_152 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_146, value_147, value_151, "checkDidRenderIdHook", True, True)
        local_t2p_l10830_bc43b5d3c6_152 = value_152
        value_154 = local_t2p_l10817_5445becd3e_29
        value_155 = local_t2p_l10830_bc43b5d3c6_152
        value_156 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_154, value_155, True)
        value_157 = local_t2p_l10830_bc43b5d3c6_152
        value_158 = value_157
        value_159 = value_158
        value_160 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        value_161 = local_t2p_l10810_4a2d2282cd_13
        value_162 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_160, value_161, True)
        value_163 = not (value_162)
        value_164 = value_163
        value_165 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_164,))
        local_t2p_l10831_e8f7b14f69_165 = value_165
        value_167 = local_t2p_l10831_e8f7b14f69_165
        value_168 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_167, True)
        if value_168:
            value_170 = local_t2p_l10803_a698cea140_6
            value_171 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_170, True)
            value_172 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_171, True)
            value_173 = not (value_172)
            value_174 = value_173
            value_175 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_174,))
            value_169 = value_175
        else:
            value_176 = local_t2p_l10831_e8f7b14f69_165
            value_169 = value_176
        value_177 = value_169
        value_178 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_177, True)
        if value_178:
            value_179 = local_t2p_l10802_b1d2111e08_5
            value_180 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_179, True)
            value_181 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_182 = local_t2p_l10810_4a2d2282cd_13
            value_183 = _Cell(value_182)
            value_184 = local_t2p_l10811_a5854116ec_14
            value_185 = _Cell(value_184)
            value_186 = local_t2p_l10814_b8b843a86c_17
            value_187 = _Cell(value_186)
            value_188 = _Vector([value_183, value_185, value_187], 3)
            local_t2p_l10832_b58fff1944_188 = _Cell(value_188)
            value_190 = local_t2p_l10832_b58fff1944_188
            value_191 = value_190
            value_192 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_180, value_181, value_191, "bailoutHooks", True, True)
            value_193 = local_t2p_l10805_210563e4f5_8
            value_194 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_193, True)
            value_195 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_196 = local_t2p_l10810_4a2d2282cd_13
            value_197 = _Cell(value_196)
            value_198 = local_t2p_l10811_a5854116ec_14
            value_199 = _Cell(value_198)
            value_200 = local_t2p_l10814_b8b843a86c_17
            value_201 = _Cell(value_200)
            value_202 = _Vector([value_197, value_199, value_201], 3)
            local_t2p_l10833_6cfb666f48_202 = _Cell(value_202)
            value_204 = local_t2p_l10833_6cfb666f48_202
            value_205 = value_204
            value_206 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_194, value_195, value_205, "bailoutOnAlreadyFinishedWork", True, True)
            value_207 = value_206
            return value_207
        else:
            pass
        value_208 = local_t2p_l10798_bba7860bc5_1
        value_209 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_208, True)
        local_t2p_l10834_ffed60aac9_209 = _Cell(value_209)
        while True:
            value_211 = True
            if not value_211:
                break
            try:
                value_212 = local_t2p_l10834_ffed60aac9_209._value if not local_t2p_l10834_ffed60aac9_209._state else local_t2p_l10834_ffed60aac9_209.get()
                value_213 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_212, True)
                if value_213:
                    value_214 = local_t2p_l10817_5445becd3e_29
                    value_215 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_214, True)
                    local_t2p_l10834_ffed60aac9_209._value = value_215
                    local_t2p_l10834_ffed60aac9_209._state = 0
                else:
                    raise _Break()
                value_216 = local_t2p_l10834_ffed60aac9_209._value if not local_t2p_l10834_ffed60aac9_209._state else local_t2p_l10834_ffed60aac9_209.get()
                value_217 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_216, True)
                if value_217:
                    value_218 = local_t2p_l10797_3b89676580_0
                    value_219 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_218, True)
                    value_220 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    value_221 = local_t2p_l10811_a5854116ec_14
                    value_222 = _Cell(value_221)
                    value_223 = _Vector([value_222], 1)
                    local_t2p_l10835_2b3570eda3_223 = _Cell(value_223)
                    value_225 = local_t2p_l10835_2b3570eda3_223
                    value_226 = value_225
                    value_227 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_219, value_220, value_226, "pushMaterializedTreeId", True, True)
                    local_t2p_l10834_ffed60aac9_209._value = value_227
                    local_t2p_l10834_ffed60aac9_209._state = 0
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
        value_228 = local_t2p_l10834_ffed60aac9_209._value if not local_t2p_l10834_ffed60aac9_209._state else local_t2p_l10834_ffed60aac9_209.get()
        value_229 = value_228
        value_230 = local_t2p_l10811_a5854116ec_14
        local_t2p_l10836_349da2ffbe_230 = value_230
        value_232 = "flags"
        value_233 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_232,))
        local_t2p_l10837_792074255f_233 = value_233
        value_235 = local_t2p_l10836_349da2ffbe_230
        value_236 = local_t2p_l10837_792074255f_233
        value_237 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_235, value_236, True)
        local_t2p_l10838_b57b411389_237 = value_237
        value_239 = local_t2p_l10838_b57b411389_237
        value_240 = 1.0
        value_241 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_240,))
        value_242 = unit_58f9b655bc45.fn_t2p_rt_bitwise_ts_jsBitOr_1703____205d549434(state, value_239, value_241, True)
        local_t2p_l10839_ceb79fd81a_242 = value_242
        value_244 = local_t2p_l10836_349da2ffbe_230
        value_245 = local_t2p_l10837_792074255f_233
        value_246 = local_t2p_l10839_ceb79fd81a_242
        value_247 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_244, value_245, value_246, True, True)
        value_248 = local_t2p_l10839_ceb79fd81a_242
        value_249 = value_248
        value_250 = value_249
        value_251 = value_250
        value_252 = local_t2p_l10804_ea957d7e39_7
        value_253 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_252, True)
        value_254 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_255 = local_t2p_l10810_4a2d2282cd_13
        value_256 = _Cell(value_255)
        value_257 = local_t2p_l10811_a5854116ec_14
        value_258 = _Cell(value_257)
        value_259 = local_t2p_l10813_dfffc53ea2_16._value if not local_t2p_l10813_dfffc53ea2_16._state else local_t2p_l10813_dfffc53ea2_16.get()
        value_260 = _Cell(value_259)
        value_261 = local_t2p_l10814_b8b843a86c_17
        value_262 = _Cell(value_261)
        value_263 = _Vector([value_256, value_258, value_260, value_262], 4)
        local_t2p_l10840_8090ead7e8_263 = _Cell(value_263)
        value_265 = local_t2p_l10840_8090ead7e8_263
        value_266 = value_265
        value_267 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_253, value_254, value_266, "reconcileChildren", True, True)
        value_268 = local_t2p_l10811_a5854116ec_14
        value_269 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_268, "child", True)
        return value_269
        value_270 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_270
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_dom_client_mjs_t2p_call_1921_7f7704c05e = False
def fn_chunk_react_dom_client_mjs_t2p_call_1921_7f7704c05e(state, local_t2p_l12351_645ca3e48a_0, local_t2p_l12352_22dbd55214_1, local_t2p_l12353_282b287ce6_2, local_t2p_l12354_76c78f8b2a_3, local_t2p_l12355_f63432de71_4, _by_value=False):
    "Generated function: fn_chunk_react_dom_client_mjs_t2p_call_1921_7f7704c05e"
    if not _by_value:
        local_t2p_l12351_645ca3e48a_0 = local_t2p_l12351_645ca3e48a_0._value if not local_t2p_l12351_645ca3e48a_0._state else local_t2p_l12351_645ca3e48a_0.get()
        local_t2p_l12352_22dbd55214_1 = local_t2p_l12352_22dbd55214_1._value if not local_t2p_l12352_22dbd55214_1._state else local_t2p_l12352_22dbd55214_1.get()
        local_t2p_l12353_282b287ce6_2 = local_t2p_l12353_282b287ce6_2._value if not local_t2p_l12353_282b287ce6_2._state else local_t2p_l12353_282b287ce6_2.get()
        local_t2p_l12354_76c78f8b2a_3 = local_t2p_l12354_76c78f8b2a_3._value if not local_t2p_l12354_76c78f8b2a_3._state else local_t2p_l12354_76c78f8b2a_3.get()
        local_t2p_l12355_f63432de71_4 = local_t2p_l12355_f63432de71_4._value if not local_t2p_l12355_f63432de71_4._state else local_t2p_l12355_f63432de71_4.get()
    global _linked_fn_chunk_react_dom_client_mjs_t2p_call_1921_7f7704c05e, unit_51fda80c043a, unit_6eccc1574345
    if not _linked_fn_chunk_react_dom_client_mjs_t2p_call_1921_7f7704c05e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.apps.web.bootstrap.chunk_react_dom_client_9b75e67564.functions import part_5 as unit_6eccc1574345
        _linked_fn_chunk_react_dom_client_mjs_t2p_call_1921_7f7704c05e = True
    try:
        value_6 = local_t2p_l12351_645ca3e48a_0
        value_7 = local_t2p_l12355_f63432de71_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l12352_22dbd55214_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l12353_282b287ce6_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l12354_76c78f8b2a_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l12355_f63432de71_4
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 0.0, True)
        value_17 = local_t2p_l12355_f63432de71_4
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 1.0, True)
        value_19 = local_t2p_l12355_f63432de71_4
        value_20 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_19, 2.0, True)
        value_21 = unit_6eccc1574345.fn_chunk_react_dom_client_mjs_t2p_fn_192126_4b3ffcddf9(state, value_6, value_8, value_10, value_12, value_14, value_16, value_18, value_20, True)
        return value_21
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_dom_client_mjs_t2p_call_2099_90066ea456 = False
def fn_chunk_react_dom_client_mjs_t2p_call_2099_90066ea456(state, local_t2p_l13205_014eea88fb_0, local_t2p_l13206_b5ac584154_1, local_t2p_l13207_03d2a602da_2, local_t2p_l13208_39b26aacac_3, _by_value=False):
    "Generated function: fn_chunk_react_dom_client_mjs_t2p_call_2099_90066ea456"
    if not _by_value:
        local_t2p_l13205_014eea88fb_0 = local_t2p_l13205_014eea88fb_0._value if not local_t2p_l13205_014eea88fb_0._state else local_t2p_l13205_014eea88fb_0.get()
        local_t2p_l13206_b5ac584154_1 = local_t2p_l13206_b5ac584154_1._value if not local_t2p_l13206_b5ac584154_1._state else local_t2p_l13206_b5ac584154_1.get()
        local_t2p_l13207_03d2a602da_2 = local_t2p_l13207_03d2a602da_2._value if not local_t2p_l13207_03d2a602da_2._state else local_t2p_l13207_03d2a602da_2.get()
        local_t2p_l13208_39b26aacac_3 = local_t2p_l13208_39b26aacac_3._value if not local_t2p_l13208_39b26aacac_3._state else local_t2p_l13208_39b26aacac_3.get()
    global _linked_fn_chunk_react_dom_client_mjs_t2p_call_2099_90066ea456, unit_51fda80c043a, unit_7c2967c98267
    if not _linked_fn_chunk_react_dom_client_mjs_t2p_call_2099_90066ea456:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.apps.web.bootstrap.chunk_react_dom_client_9b75e67564.functions import part_0 as unit_7c2967c98267
        _linked_fn_chunk_react_dom_client_mjs_t2p_call_2099_90066ea456 = True
    try:
        value_5 = local_t2p_l13208_39b26aacac_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l13205_014eea88fb_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l13206_b5ac584154_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l13207_03d2a602da_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l13208_39b26aacac_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
        value_15 = unit_7c2967c98267.fn_chunk_react_dom_client_mjs_t2p_fn_209968_d8dd457932(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_dom_client_mjs_t2p_fn_236550_77b2099b6a = False
def fn_chunk_react_dom_client_mjs_t2p_fn_236550_77b2099b6a(state, local_t2p_l14677_f458e4f277_0, local_t2p_l14678_9f640d0d73_1, local_t2p_l14679_c54f1dea5d_2, local_t2p_l14680_963bd5edb6_3, local_t2p_l14681_23ee47d1fc_4, local_t2p_l14682_5ad4b0e3e0_5, _by_value=False):
    "Generated function: fn_chunk_react_dom_client_mjs_t2p_fn_236550_77b2099b6a"
    if not _by_value:
        local_t2p_l14677_f458e4f277_0 = local_t2p_l14677_f458e4f277_0._value if not local_t2p_l14677_f458e4f277_0._state else local_t2p_l14677_f458e4f277_0.get()
        local_t2p_l14682_5ad4b0e3e0_5 = local_t2p_l14682_5ad4b0e3e0_5._value if not local_t2p_l14682_5ad4b0e3e0_5._state else local_t2p_l14682_5ad4b0e3e0_5.get()
    global _linked_fn_chunk_react_dom_client_mjs_t2p_fn_236550_77b2099b6a, unit_58f9b655bc45, unit_a28d0c353178, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_chunk_react_dom_client_mjs_t2p_fn_236550_77b2099b6a:
        from pcc_js.runtime.units.runtime_source import bitwise_5023304fae as unit_58f9b655bc45
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_chunk_react_dom_client_mjs_t2p_fn_236550_77b2099b6a = True
    try:
        value_7 = 30.0
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_7,))
        value_9 = local_t2p_l14682_5ad4b0e3e0_5
        value_10 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_9, "tag", True)
        value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_8, value_10, True)
        value_12 = value_11
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_12,))
        local_t2p_l14683_85a8ee7f9d_13 = value_13
        value_15 = local_t2p_l14683_85a8ee7f9d_13
        value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_15, True)
        if value_16:
            value_18 = local_t2p_l14683_85a8ee7f9d_13
            value_17 = value_18
        else:
            value_19 = 0.0
            value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_19,))
            value_21 = local_t2p_l14682_5ad4b0e3e0_5
            value_22 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_21, "subtreeFlags", True)
            value_23 = 33554432.0
            value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_23,))
            value_25 = unit_58f9b655bc45.fn_t2p_rt_bitwise_ts_jsBitAnd_1337____61b94accd7(state, value_22, value_24, True)
            value_26 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_20, value_25, True)
            value_27 = not (value_26)
            value_28 = value_27
            value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_28,))
            value_17 = value_29
        value_30 = value_17
        value_31 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_30, True)
        if value_31:
            value_32 = 0.0
            value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_32,))
            value_34 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_33, True)
            value_35 = not (value_34)
            value_36 = value_35
            value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_36,))
            local_t2p_l14684_ac123bb202_37 = value_37
            value_39 = local_t2p_l14677_f458e4f277_0
            value_40 = local_t2p_l14684_ac123bb202_37
            value_41 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_39, value_40, True)
            value_42 = local_t2p_l14684_ac123bb202_37
            value_43 = value_42
            value_44 = value_43
        else:
            pass
        value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_45
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_dom_client_mjs_t2p_call_2365_de8acc3a75 = False
def fn_chunk_react_dom_client_mjs_t2p_call_2365_de8acc3a75(state, local_t2p_l14685_669d01446d_0, local_t2p_l14686_8d4e1a404d_1, local_t2p_l14687_e13570c581_2, local_t2p_l14688_01f835ed1a_3, local_t2p_l14689_c162ee1779_4, _by_value=False):
    "Generated function: fn_chunk_react_dom_client_mjs_t2p_call_2365_de8acc3a75"
    if not _by_value:
        local_t2p_l14685_669d01446d_0 = local_t2p_l14685_669d01446d_0._value if not local_t2p_l14685_669d01446d_0._state else local_t2p_l14685_669d01446d_0.get()
        local_t2p_l14686_8d4e1a404d_1 = local_t2p_l14686_8d4e1a404d_1._value if not local_t2p_l14686_8d4e1a404d_1._state else local_t2p_l14686_8d4e1a404d_1.get()
        local_t2p_l14687_e13570c581_2 = local_t2p_l14687_e13570c581_2._value if not local_t2p_l14687_e13570c581_2._state else local_t2p_l14687_e13570c581_2.get()
        local_t2p_l14688_01f835ed1a_3 = local_t2p_l14688_01f835ed1a_3._value if not local_t2p_l14688_01f835ed1a_3._state else local_t2p_l14688_01f835ed1a_3.get()
        local_t2p_l14689_c162ee1779_4 = local_t2p_l14689_c162ee1779_4._value if not local_t2p_l14689_c162ee1779_4._state else local_t2p_l14689_c162ee1779_4.get()
    global _linked_fn_chunk_react_dom_client_mjs_t2p_call_2365_de8acc3a75, unit_51fda80c043a
    if not _linked_fn_chunk_react_dom_client_mjs_t2p_call_2365_de8acc3a75:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_chunk_react_dom_client_mjs_t2p_call_2365_de8acc3a75 = True
    try:
        value_6 = local_t2p_l14685_669d01446d_0
        value_7 = local_t2p_l14689_c162ee1779_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l14686_8d4e1a404d_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l14687_e13570c581_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l14688_01f835ed1a_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l14689_c162ee1779_4
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 0.0, True)
        value_17 = fn_chunk_react_dom_client_mjs_t2p_fn_236550_77b2099b6a(state, value_6, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_dom_client_mjs_t2p_call_2614_0b9980479e = False
def fn_chunk_react_dom_client_mjs_t2p_call_2614_0b9980479e(state, local_t2p_l15889_088b1daae7_0, local_t2p_l15890_bd702f485b_1, local_t2p_l15891_97b459d5cb_2, local_t2p_l15892_a06623627e_3, local_t2p_l15893_ca58a1423a_4, local_t2p_l15894_844eda5eb3_5, _by_value=False):
    "Generated function: fn_chunk_react_dom_client_mjs_t2p_call_2614_0b9980479e"
    if not _by_value:
        local_t2p_l15889_088b1daae7_0 = local_t2p_l15889_088b1daae7_0._value if not local_t2p_l15889_088b1daae7_0._state else local_t2p_l15889_088b1daae7_0.get()
        local_t2p_l15890_bd702f485b_1 = local_t2p_l15890_bd702f485b_1._value if not local_t2p_l15890_bd702f485b_1._state else local_t2p_l15890_bd702f485b_1.get()
        local_t2p_l15891_97b459d5cb_2 = local_t2p_l15891_97b459d5cb_2._value if not local_t2p_l15891_97b459d5cb_2._state else local_t2p_l15891_97b459d5cb_2.get()
        local_t2p_l15892_a06623627e_3 = local_t2p_l15892_a06623627e_3._value if not local_t2p_l15892_a06623627e_3._state else local_t2p_l15892_a06623627e_3.get()
        local_t2p_l15893_ca58a1423a_4 = local_t2p_l15893_ca58a1423a_4._value if not local_t2p_l15893_ca58a1423a_4._state else local_t2p_l15893_ca58a1423a_4.get()
        local_t2p_l15894_844eda5eb3_5 = local_t2p_l15894_844eda5eb3_5._value if not local_t2p_l15894_844eda5eb3_5._state else local_t2p_l15894_844eda5eb3_5.get()
    global _linked_fn_chunk_react_dom_client_mjs_t2p_call_2614_0b9980479e, unit_51fda80c043a, unit_e26e31e85699
    if not _linked_fn_chunk_react_dom_client_mjs_t2p_call_2614_0b9980479e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.apps.web.bootstrap.chunk_react_dom_client_9b75e67564.functions import part_8 as unit_e26e31e85699
        _linked_fn_chunk_react_dom_client_mjs_t2p_call_2614_0b9980479e = True
    try:
        value_7 = local_t2p_l15889_088b1daae7_0
        value_8 = local_t2p_l15890_bd702f485b_1
        value_9 = local_t2p_l15894_844eda5eb3_5
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l15891_97b459d5cb_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l15892_a06623627e_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l15893_ca58a1423a_4
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l15894_844eda5eb3_5
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 0.0, True)
        value_19 = _Cell(value_18)
        value_20 = local_t2p_l15894_844eda5eb3_5
        value_21 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_20, 1.0, True)
        value_22 = unit_e26e31e85699.fn_chunk_react_dom_client_mjs_t2p_fn_261424_9dc31da046(state, value_7, value_8, value_10, value_12, value_14, value_16, value_19, value_21, True)
        return value_22
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_dom_client_mjs_t2p_fn_262664_168c5d8d8c = False
def fn_chunk_react_dom_client_mjs_t2p_fn_262664_168c5d8d8c(state, local_t2p_l15983_a79c2fa4c9_0, local_t2p_l15984_ac93449ebd_1, local_t2p_l15985_b2c3f40dd5_2, local_t2p_l15986_924f03557a_3, local_t2p_l15987_647d61b1b4_4, local_t2p_l15988_d33d73a16a_5, local_t2p_l15989_a7a1faf3e8_6, local_t2p_l15990_0b35b5fc9d_7, _by_value=False):
    "Generated function: fn_chunk_react_dom_client_mjs_t2p_fn_262664_168c5d8d8c"
    if not _by_value:
        local_t2p_l15983_a79c2fa4c9_0 = local_t2p_l15983_a79c2fa4c9_0._value if not local_t2p_l15983_a79c2fa4c9_0._state else local_t2p_l15983_a79c2fa4c9_0.get()
        local_t2p_l15984_ac93449ebd_1 = local_t2p_l15984_ac93449ebd_1._value if not local_t2p_l15984_ac93449ebd_1._state else local_t2p_l15984_ac93449ebd_1.get()
        local_t2p_l15989_a7a1faf3e8_6 = local_t2p_l15989_a7a1faf3e8_6._value if not local_t2p_l15989_a7a1faf3e8_6._state else local_t2p_l15989_a7a1faf3e8_6.get()
        local_t2p_l15990_0b35b5fc9d_7 = local_t2p_l15990_0b35b5fc9d_7._value if not local_t2p_l15990_0b35b5fc9d_7._state else local_t2p_l15990_0b35b5fc9d_7.get()
    global _linked_fn_chunk_react_dom_client_mjs_t2p_fn_262664_168c5d8d8c, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_ac2a4879f67a, unit_b4b7c03c12ae, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_chunk_react_dom_client_mjs_t2p_fn_262664_168c5d8d8c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from harness._translated.units.apps.web.bootstrap.chunk_react_dom_client_9b75e67564.functions import part_7 as unit_b4b7c03c12ae
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_chunk_react_dom_client_mjs_t2p_fn_262664_168c5d8d8c = True
    try:
        value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "retryCache", True, True)
        local_t2p_l15991_78c92788e8_9 = value_9
        value_11 = local_t2p_l15991_78c92788e8_9
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_11, value_12, True)
        value_14 = local_t2p_l15991_78c92788e8_9
        value_15 = local_t2p_l15983_a79c2fa4c9_0
        value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_15, True)
        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_18 = local_t2p_l15989_a7a1faf3e8_6
        value_19 = _Cell(value_18)
        value_20 = _Vector([value_19], 1)
        local_t2p_l15992_bceae4efed_20 = _Cell(value_20)
        value_22 = local_t2p_l15992_bceae4efed_20
        value_23 = value_22
        value_24 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_16, value_17, value_23, "getRetryCache", True, True)
        value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_14, value_24, True)
        value_26 = local_t2p_l15990_0b35b5fc9d_7
        local_t2p_l15993_eee09ccee1_26 = value_26
        value_28 = local_t2p_l15993_eee09ccee1_26
        value_29 = "forEach"
        value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_29,))
        value_31 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_28, value_30, True)
        local_t2p_l15994_0697162ed3_31 = value_31
        value_33 = local_t2p_l15993_eee09ccee1_26
        value_34 = local_t2p_l15994_0697162ed3_31
        value_35 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_33, value_34, True)
        local_t2p_l15995_b158920ec2_35 = value_35
        value_37 = local_t2p_l15995_b158920ec2_35
        value_38 = local_t2p_l15993_eee09ccee1_26
        value_39 = local_t2p_l15994_0697162ed3_31
        value_40 = local_t2p_l15989_a7a1faf3e8_6
        value_41 = _Cell(value_40)
        value_42 = local_t2p_l15991_78c92788e8_9
        value_43 = _Cell(value_42)
        value_44 = local_t2p_l15984_ac93449ebd_1
        value_45 = _Cell(value_44)
        def value_46(capture0, capture1, capture2):
            def invoke(argument3, argument4, argument5, argument6):
                return unit_b4b7c03c12ae.fn_chunk_react_dom_client_mjs_t2p_call_2627_3dae1c8b12(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
            def clone():
                value_47 = capture0._value if not capture0._state else capture0.get()
                value_48 = _storage._copy_e18b50ad06c684(value_47, True)
                value_49 = _Cell(value_48)
                value_50 = capture1._value if not capture1._state else capture1.get()
                value_51 = _Cell(value_50)
                value_52 = capture2._value if not capture2._state else capture2.get()
                value_53 = _Cell(value_52)
                return value_46(value_49, value_51, value_53)
            return _Function(unit_b4b7c03c12ae.fn_chunk_react_dom_client_mjs_t2p_call_2627_3dae1c8b12, invoke, clone, state._function_code(unit_b4b7c03c12ae.fn_chunk_react_dom_client_mjs_t2p_call_2627_3dae1c8b12), (state, capture0, capture1, capture2,))
        value_54 = value_46(value_41, value_43, value_45)
        value_55 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "function(wakeable){if(!retryCache.has(wakeable)){retryCache.add(wakeable);var retry=resolveRetryWakeable.bind(null,finishedWork,wakeable);wakeable.then(retry,retry)}}", True, True, value_54, True)
        value_56 = _Cell(value_55)
        value_57 = _Vector([value_56], 1)
        local_t2p_l15996_5358bcdb32_57 = _Cell(value_57)
        value_59 = local_t2p_l15996_5358bcdb32_57
        value_60 = value_59
        value_61 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_37, value_38, value_39, value_60, True)
        value_62 = value_61
        value_63 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_63
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_dom_client_mjs_t2p_call_2765_acb8297d5a = False
def fn_chunk_react_dom_client_mjs_t2p_call_2765_acb8297d5a(state, local_t2p_l16774_cdcf199a70_0, local_t2p_l16775_59b7886860_1, local_t2p_l16776_1867d1f955_2, local_t2p_l16777_7db691f3ff_3, local_t2p_l16778_1ae25f8ced_4, local_t2p_l16779_90c1a458d8_5, local_t2p_l16780_f0b31da4fd_6, local_t2p_l16781_fb7495fb40_7, local_t2p_l16782_e29030869c_8, local_t2p_l16783_22958b74e7_9, local_t2p_l16784_89597693d8_10, local_t2p_l16785_48a1c6132b_11, local_t2p_l16786_2e5c7180f5_12, local_t2p_l16787_95cbb2e479_13, local_t2p_l16788_4e8f79503a_14, local_t2p_l16789_656aab1341_15, local_t2p_l16790_3a8b9d01af_16, _by_value=False):
    "Generated function: fn_chunk_react_dom_client_mjs_t2p_call_2765_acb8297d5a"
    if not _by_value:
        local_t2p_l16774_cdcf199a70_0 = local_t2p_l16774_cdcf199a70_0._value if not local_t2p_l16774_cdcf199a70_0._state else local_t2p_l16774_cdcf199a70_0.get()
        local_t2p_l16775_59b7886860_1 = local_t2p_l16775_59b7886860_1._value if not local_t2p_l16775_59b7886860_1._state else local_t2p_l16775_59b7886860_1.get()
        local_t2p_l16776_1867d1f955_2 = local_t2p_l16776_1867d1f955_2._value if not local_t2p_l16776_1867d1f955_2._state else local_t2p_l16776_1867d1f955_2.get()
        local_t2p_l16777_7db691f3ff_3 = local_t2p_l16777_7db691f3ff_3._value if not local_t2p_l16777_7db691f3ff_3._state else local_t2p_l16777_7db691f3ff_3.get()
        local_t2p_l16778_1ae25f8ced_4 = local_t2p_l16778_1ae25f8ced_4._value if not local_t2p_l16778_1ae25f8ced_4._state else local_t2p_l16778_1ae25f8ced_4.get()
        local_t2p_l16779_90c1a458d8_5 = local_t2p_l16779_90c1a458d8_5._value if not local_t2p_l16779_90c1a458d8_5._state else local_t2p_l16779_90c1a458d8_5.get()
        local_t2p_l16780_f0b31da4fd_6 = local_t2p_l16780_f0b31da4fd_6._value if not local_t2p_l16780_f0b31da4fd_6._state else local_t2p_l16780_f0b31da4fd_6.get()
        local_t2p_l16781_fb7495fb40_7 = local_t2p_l16781_fb7495fb40_7._value if not local_t2p_l16781_fb7495fb40_7._state else local_t2p_l16781_fb7495fb40_7.get()
        local_t2p_l16782_e29030869c_8 = local_t2p_l16782_e29030869c_8._value if not local_t2p_l16782_e29030869c_8._state else local_t2p_l16782_e29030869c_8.get()
        local_t2p_l16783_22958b74e7_9 = local_t2p_l16783_22958b74e7_9._value if not local_t2p_l16783_22958b74e7_9._state else local_t2p_l16783_22958b74e7_9.get()
        local_t2p_l16784_89597693d8_10 = local_t2p_l16784_89597693d8_10._value if not local_t2p_l16784_89597693d8_10._state else local_t2p_l16784_89597693d8_10.get()
        local_t2p_l16785_48a1c6132b_11 = local_t2p_l16785_48a1c6132b_11._value if not local_t2p_l16785_48a1c6132b_11._state else local_t2p_l16785_48a1c6132b_11.get()
        local_t2p_l16786_2e5c7180f5_12 = local_t2p_l16786_2e5c7180f5_12._value if not local_t2p_l16786_2e5c7180f5_12._state else local_t2p_l16786_2e5c7180f5_12.get()
        local_t2p_l16787_95cbb2e479_13 = local_t2p_l16787_95cbb2e479_13._value if not local_t2p_l16787_95cbb2e479_13._state else local_t2p_l16787_95cbb2e479_13.get()
        local_t2p_l16788_4e8f79503a_14 = local_t2p_l16788_4e8f79503a_14._value if not local_t2p_l16788_4e8f79503a_14._state else local_t2p_l16788_4e8f79503a_14.get()
        local_t2p_l16789_656aab1341_15 = local_t2p_l16789_656aab1341_15._value if not local_t2p_l16789_656aab1341_15._state else local_t2p_l16789_656aab1341_15.get()
        local_t2p_l16790_3a8b9d01af_16 = local_t2p_l16790_3a8b9d01af_16._value if not local_t2p_l16790_3a8b9d01af_16._state else local_t2p_l16790_3a8b9d01af_16.get()
    global _linked_fn_chunk_react_dom_client_mjs_t2p_call_2765_acb8297d5a, unit_51fda80c043a, unit_dcc64b32c345
    if not _linked_fn_chunk_react_dom_client_mjs_t2p_call_2765_acb8297d5a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.apps.web.bootstrap.chunk_react_dom_client_9b75e67564.functions import part_2 as unit_dcc64b32c345
        _linked_fn_chunk_react_dom_client_mjs_t2p_call_2765_acb8297d5a = True
    try:
        value_18 = local_t2p_l16774_cdcf199a70_0
        value_19 = local_t2p_l16775_59b7886860_1
        value_20 = local_t2p_l16776_1867d1f955_2
        value_21 = local_t2p_l16777_7db691f3ff_3
        value_22 = local_t2p_l16778_1ae25f8ced_4
        value_23 = local_t2p_l16779_90c1a458d8_5
        value_24 = local_t2p_l16780_f0b31da4fd_6
        value_25 = local_t2p_l16781_fb7495fb40_7
        value_26 = local_t2p_l16782_e29030869c_8
        value_27 = local_t2p_l16783_22958b74e7_9
        value_28 = local_t2p_l16784_89597693d8_10
        value_29 = local_t2p_l16785_48a1c6132b_11
        value_30 = local_t2p_l16786_2e5c7180f5_12
        value_31 = local_t2p_l16790_3a8b9d01af_16
        value_32 = _Cell(value_31)
        value_33 = local_t2p_l16787_95cbb2e479_13
        value_34 = _Cell(value_33)
        value_35 = local_t2p_l16788_4e8f79503a_14
        value_36 = _Cell(value_35)
        value_37 = local_t2p_l16789_656aab1341_15
        value_38 = _Cell(value_37)
        value_39 = local_t2p_l16790_3a8b9d01af_16
        value_40 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_39, 0.0, True)
        value_41 = _Cell(value_40)
        value_42 = local_t2p_l16790_3a8b9d01af_16
        value_43 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_42, 1.0, True)
        value_44 = _Cell(value_43)
        value_45 = unit_dcc64b32c345.fn_chunk_react_dom_client_mjs_t2p_fn_276588_d5bb058704(state, value_18, value_19, value_20, value_21, value_22, value_23, value_24, value_25, value_26, value_27, value_28, value_29, value_30, value_32, value_34, value_36, value_38, value_41, value_44, True)
        return value_45
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_dom_client_mjs_t2p_fn_300768_b3dbdd7864 = False
def fn_chunk_react_dom_client_mjs_t2p_fn_300768_b3dbdd7864(state, local_t2p_l17551_6273dc073b_0, local_t2p_l17552_e5c25b9617_1, local_t2p_l17553_c74db7ba7f_2, local_t2p_l17554_765ca3089d_3, local_t2p_l17555_f3b91861af_4, local_t2p_l17556_535251b300_5, local_t2p_l17557_c1f8f3785b_6, local_t2p_l17558_f381f11a46_7, local_t2p_l17559_c802b991dc_8, _by_value=False):
    "Generated function: fn_chunk_react_dom_client_mjs_t2p_fn_300768_b3dbdd7864"
    if not _by_value:
        local_t2p_l17551_6273dc073b_0 = local_t2p_l17551_6273dc073b_0._value if not local_t2p_l17551_6273dc073b_0._state else local_t2p_l17551_6273dc073b_0.get()
        local_t2p_l17552_e5c25b9617_1 = local_t2p_l17552_e5c25b9617_1._value if not local_t2p_l17552_e5c25b9617_1._state else local_t2p_l17552_e5c25b9617_1.get()
        local_t2p_l17553_c74db7ba7f_2 = local_t2p_l17553_c74db7ba7f_2._value if not local_t2p_l17553_c74db7ba7f_2._state else local_t2p_l17553_c74db7ba7f_2.get()
        local_t2p_l17558_f381f11a46_7 = local_t2p_l17558_f381f11a46_7._value if not local_t2p_l17558_f381f11a46_7._state else local_t2p_l17558_f381f11a46_7.get()
        local_t2p_l17559_c802b991dc_8 = local_t2p_l17559_c802b991dc_8._value if not local_t2p_l17559_c802b991dc_8._state else local_t2p_l17559_c802b991dc_8.get()
    global _linked_fn_chunk_react_dom_client_mjs_t2p_fn_300768_b3dbdd7864, unit_4d89f1d7a209, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_chunk_react_dom_client_mjs_t2p_fn_300768_b3dbdd7864:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_chunk_react_dom_client_mjs_t2p_fn_300768_b3dbdd7864 = True
    try:
        value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "state", True, True)
        local_t2p_l17560_9cfdca5c3d_10 = value_10
        value_12 = local_t2p_l17560_9cfdca5c3d_10
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_12, value_13, True)
        value_15 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "instance", True, True)
        local_t2p_l17561_36e17bc53a_15 = value_15
        value_17 = local_t2p_l17561_36e17bc53a_15
        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_19 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_17, value_18, True)
        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        value_21 = _Cell(value_20)
        value_22 = local_t2p_l17559_c802b991dc_8
        value_23 = _Cell(value_22)
        value_24 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsLooseEqual_118140____381cfa57de(state, value_21, value_23)
        value_25 = not (value_24)
        value_26 = value_25
        value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_26,))
        value_28 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_27, True)
        if value_28:
            value_29 = local_t2p_l17560_9cfdca5c3d_10
            value_30 = local_t2p_l17558_f381f11a46_7
            value_31 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_30, "stateNode", True)
            value_32 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_29, value_31, True)
            value_33 = local_t2p_l17561_36e17bc53a_15
            value_34 = local_t2p_l17560_9cfdca5c3d_10
            value_35 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_34, True)
            value_36 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_35, "ref", True)
            value_37 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_33, value_36, True)
            value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
            value_39 = local_t2p_l17561_36e17bc53a_15
            value_40 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_39, True)
            value_41 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_38, value_40, True)
            value_42 = value_41
            value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_42,))
            local_t2p_l17562_0db93e0416_43 = value_43
            value_45 = local_t2p_l17562_0db93e0416_43
            value_46 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_45, True)
            if value_46:
                value_48 = local_t2p_l17560_9cfdca5c3d_10
                value_49 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_48, True)
                local_t2p_l17563_1c8d945073_49 = value_49
                value_51 = "ref"
                value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_51,))
                local_t2p_l17564_a2fa8082b6_52 = value_52
                value_54 = local_t2p_l17553_c74db7ba7f_2
                value_55 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_54, True)
                value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                value_57 = local_t2p_l17551_6273dc073b_0
                value_58 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_57, True)
                value_59 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                def value_60():
                    nonlocal local_t2p_l17551_6273dc073b_0, local_t2p_l17552_e5c25b9617_1, local_t2p_l17553_c74db7ba7f_2, local_t2p_l17558_f381f11a46_7, local_t2p_l17559_c802b991dc_8
                    value_61 = local_t2p_l17558_f381f11a46_7
                    value_62 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_61, "memoizedProps", True)
                    value_63 = _Cell(value_62)
                    value_64 = local_t2p_l17560_9cfdca5c3d_10
                    value_65 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_64, True)
                    value_66 = _Cell(value_65)
                    value_67 = _Vector([value_63, value_66], 2)
                    local_t2p_l17565_1337a3fa15_67 = _Cell(value_67)
                    value_69 = local_t2p_l17565_1337a3fa15_67
                    value_70 = value_69
                    return value_70
                value_71 = value_60()
                value_72 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_58, value_59, value_71, "getViewTransitionName", True, True)
                value_73 = _Cell(value_72)
                value_74 = _Vector([value_73], 1)
                local_t2p_l17566_460160cdf1_74 = _Cell(value_74)
                value_76 = local_t2p_l17566_460160cdf1_74
                value_77 = value_76
                value_78 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_55, value_56, value_77, "createViewTransitionInstance", True, True)
                local_t2p_l17567_9d56aba10a_78 = value_78
                value_80 = local_t2p_l17563_1c8d945073_49
                value_81 = local_t2p_l17564_a2fa8082b6_52
                value_82 = local_t2p_l17567_9d56aba10a_78
                value_83 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_80, value_81, value_82, True, True)
                value_84 = local_t2p_l17567_9d56aba10a_78
                value_85 = value_84
                value_86 = value_85
                local_t2p_l17568_7c32c30597_86 = value_86
                value_88 = local_t2p_l17561_36e17bc53a_15
                value_89 = local_t2p_l17568_7c32c30597_86
                value_90 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_88, value_89, True)
                value_91 = local_t2p_l17568_7c32c30597_86
                value_92 = value_91
                value_93 = value_92
                value_47 = value_93
            else:
                value_94 = local_t2p_l17562_0db93e0416_43
                value_47 = value_94
            value_95 = value_47
            value_96 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
            value_97 = local_t2p_l17552_e5c25b9617_1
            value_98 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_97, True)
            value_99 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_96, value_98, True)
            value_100 = value_99
            value_101 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_100,))
            local_t2p_l17569_14bb0e7515_101 = value_101
            value_103 = local_t2p_l17569_14bb0e7515_101
            value_104 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_103, True)
            if value_104:
                value_106 = _Vector([], 0)
                local_t2p_l17570_32ac42dfb3_106 = _Cell(value_106)
                value_108 = local_t2p_l17570_32ac42dfb3_106
                value_109 = value_108
                value_110 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_109, True)
                local_t2p_l17571_beac22655a_110 = value_110
                value_112 = local_t2p_l17552_e5c25b9617_1
                value_113 = local_t2p_l17571_beac22655a_110
                value_114 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_112, value_113, True)
                value_115 = local_t2p_l17571_beac22655a_110
                value_116 = value_115
                value_117 = value_116
                value_105 = value_117
            else:
                value_118 = local_t2p_l17569_14bb0e7515_101
                value_105 = value_118
            value_119 = value_105
            value_120 = local_t2p_l17552_e5c25b9617_1
            value_121 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_120, True)
            local_t2p_l17572_227dee05bd_121 = value_121
            value_123 = local_t2p_l17572_227dee05bd_121
            value_124 = "push"
            value_125 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_124,))
            value_126 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_123, value_125, True)
            local_t2p_l17573_3bee01c025_126 = value_126
            value_128 = local_t2p_l17572_227dee05bd_121
            value_129 = local_t2p_l17573_3bee01c025_126
            value_130 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_128, value_129, True)
            local_t2p_l17574_b116a31118_130 = value_130
            value_132 = local_t2p_l17574_b116a31118_130
            value_133 = local_t2p_l17572_227dee05bd_121
            value_134 = local_t2p_l17573_3bee01c025_126
            value_135 = local_t2p_l17559_c802b991dc_8
            local_t2p_l17575_d2f439fe78_135 = value_135
            value_137 = local_t2p_l17575_d2f439fe78_135
            value_138 = "bind"
            value_139 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_138,))
            value_140 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_137, value_139, True)
            local_t2p_l17576_c469d2f803_140 = value_140
            value_142 = local_t2p_l17575_d2f439fe78_135
            value_143 = local_t2p_l17576_c469d2f803_140
            value_144 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_142, value_143, True)
            local_t2p_l17577_fdd822839e_144 = value_144
            value_146 = local_t2p_l17577_fdd822839e_144
            value_147 = local_t2p_l17575_d2f439fe78_135
            value_148 = local_t2p_l17576_c469d2f803_140
            value_149 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
            value_150 = _Cell(value_149)
            value_151 = local_t2p_l17561_36e17bc53a_15
            value_152 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_151, True)
            value_153 = _Cell(value_152)
            value_154 = _Vector([value_150, value_153], 2)
            local_t2p_l17578_de4c9f072b_154 = _Cell(value_154)
            value_156 = local_t2p_l17578_de4c9f072b_154
            value_157 = value_156
            value_158 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_146, value_147, value_148, value_157, True)
            value_159 = value_158
            value_160 = _Cell(value_159)
            value_161 = _Vector([value_160], 1)
            local_t2p_l17579_9a3066efea_161 = _Cell(value_161)
            value_163 = local_t2p_l17579_9a3066efea_161
            value_164 = value_163
            value_165 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_132, value_133, value_134, value_164, True)
            value_166 = value_165
        else:
            pass
        value_167 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_167
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_dom_client_mjs_t2p_fn_308866_208849de2a = False
def fn_chunk_react_dom_client_mjs_t2p_fn_308866_208849de2a(state, local_t2p_l17966_929acdaf18_0, local_t2p_l17967_2f97d00efc_1, local_t2p_l17968_2d9cdc63c0_2, local_t2p_l17969_f207a9e8ee_3, local_t2p_l17970_602f3ffd30_4, local_t2p_l17971_a9292b8a01_5, _by_value=False):
    "Generated function: fn_chunk_react_dom_client_mjs_t2p_fn_308866_208849de2a"
    if not _by_value:
        local_t2p_l17966_929acdaf18_0 = local_t2p_l17966_929acdaf18_0._value if not local_t2p_l17966_929acdaf18_0._state else local_t2p_l17966_929acdaf18_0.get()
        local_t2p_l17967_2f97d00efc_1 = local_t2p_l17967_2f97d00efc_1._value if not local_t2p_l17967_2f97d00efc_1._state else local_t2p_l17967_2f97d00efc_1.get()
    global _linked_fn_chunk_react_dom_client_mjs_t2p_fn_308866_208849de2a, unit_58f9b655bc45, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_chunk_react_dom_client_mjs_t2p_fn_308866_208849de2a:
        from pcc_js.runtime.units.runtime_source import bitwise_5023304fae as unit_58f9b655bc45
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_chunk_react_dom_client_mjs_t2p_fn_308866_208849de2a = True
    try:
        value_7 = 0.0
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_7,))
        value_9 = local_t2p_l17966_929acdaf18_0
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_9, True)
        value_11 = 6.0
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_11,))
        value_13 = unit_58f9b655bc45.fn_t2p_rt_bitwise_ts_jsBitAnd_1337____61b94accd7(state, value_10, value_12, True)
        value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_8, value_13, True)
        value_15 = value_14
        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_15,))
        value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_16, True)
        if value_17:
            value_19 = local_t2p_l17967_2f97d00efc_1
            value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_19, True)
            value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_22 = 0.0
            value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_22,))
            value_24 = _Cell(value_23)
            value_25 = 1.0
            value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_25,))
            value_27 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_26, True)
            value_28 = not (value_27)
            value_29 = value_28
            value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_29,))
            value_31 = _Cell(value_30)
            value_32 = _Vector([value_24, value_31], 2)
            local_t2p_l17972_017c046cbe_32 = _Cell(value_32)
            value_34 = local_t2p_l17972_017c046cbe_32
            value_35 = value_34
            value_36 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_20, value_21, value_35, "flushSyncWorkAcrossRoots_impl", True, True)
            value_37 = 1.0
            value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_37,))
            value_39 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_38, True)
            value_40 = not (value_39)
            value_41 = value_40
            value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_41,))
            value_43 = value_42
            value_18 = value_43
        else:
            value_44 = 0.0
            value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_44,))
            value_46 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_45, True)
            value_47 = not (value_46)
            value_48 = value_47
            value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_48,))
            value_18 = value_49
        return value_18
        value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_50
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_dom_client_mjs_t2p_fn_309466_87eb983b8c = False
def fn_chunk_react_dom_client_mjs_t2p_fn_309466_87eb983b8c(state, local_t2p_l18014_66abcebb1f_0, local_t2p_l18015_658ca75f1c_1, local_t2p_l18016_d225884564_2, local_t2p_l18017_b809561324_3, local_t2p_l18018_7b163d510d_4, local_t2p_l18019_db1aa399d2_5, local_t2p_l18020_0422cfbec8_6, local_t2p_l18021_e26ee57d82_7, local_t2p_l18022_0757f8f1b2_8, local_t2p_l18023_6bb8c44616_9, local_t2p_l18024_a94f615ac2_10, local_t2p_l18025_1c05bcd258_11, local_t2p_l18026_9195a405f8_12, local_t2p_l18027_12f09cecdc_13, local_t2p_l18028_338e81770b_14, local_t2p_l18029_3c6ca42e5c_15, local_t2p_l18030_e2293ab9a6_16, local_t2p_l18031_47640e4be5_17, local_t2p_l18032_dbc0eace59_18, local_t2p_l18033_07fe6439dc_19, local_t2p_l18034_d59ddb4422_20, local_t2p_l18035_08d7417f17_21, local_t2p_l18036_8a969151a7_22, local_t2p_l18037_2dea9e3c35_23, local_t2p_l18038_f3b9581bee_24, local_t2p_l18039_2e53011acf_25, local_t2p_l18040_1382eab100_26, local_t2p_l18041_0a04673623_27, local_t2p_l18042_e1392c1976_28, local_t2p_l18043_50dde6de51_29, local_t2p_l18044_88ef603d95_30, _by_value=False):
    "Generated function: fn_chunk_react_dom_client_mjs_t2p_fn_309466_87eb983b8c"
    if not _by_value:
        local_t2p_l18014_66abcebb1f_0 = local_t2p_l18014_66abcebb1f_0._value if not local_t2p_l18014_66abcebb1f_0._state else local_t2p_l18014_66abcebb1f_0.get()
        local_t2p_l18015_658ca75f1c_1 = local_t2p_l18015_658ca75f1c_1._value if not local_t2p_l18015_658ca75f1c_1._state else local_t2p_l18015_658ca75f1c_1.get()
        local_t2p_l18016_d225884564_2 = local_t2p_l18016_d225884564_2._value if not local_t2p_l18016_d225884564_2._state else local_t2p_l18016_d225884564_2.get()
        local_t2p_l18017_b809561324_3 = local_t2p_l18017_b809561324_3._value if not local_t2p_l18017_b809561324_3._state else local_t2p_l18017_b809561324_3.get()
        local_t2p_l18018_7b163d510d_4 = local_t2p_l18018_7b163d510d_4._value if not local_t2p_l18018_7b163d510d_4._state else local_t2p_l18018_7b163d510d_4.get()
        local_t2p_l18019_db1aa399d2_5 = local_t2p_l18019_db1aa399d2_5._value if not local_t2p_l18019_db1aa399d2_5._state else local_t2p_l18019_db1aa399d2_5.get()
        local_t2p_l18020_0422cfbec8_6 = local_t2p_l18020_0422cfbec8_6._value if not local_t2p_l18020_0422cfbec8_6._state else local_t2p_l18020_0422cfbec8_6.get()
        local_t2p_l18021_e26ee57d82_7 = local_t2p_l18021_e26ee57d82_7._value if not local_t2p_l18021_e26ee57d82_7._state else local_t2p_l18021_e26ee57d82_7.get()
        local_t2p_l18022_0757f8f1b2_8 = local_t2p_l18022_0757f8f1b2_8._value if not local_t2p_l18022_0757f8f1b2_8._state else local_t2p_l18022_0757f8f1b2_8.get()
        local_t2p_l18023_6bb8c44616_9 = local_t2p_l18023_6bb8c44616_9._value if not local_t2p_l18023_6bb8c44616_9._state else local_t2p_l18023_6bb8c44616_9.get()
        local_t2p_l18024_a94f615ac2_10 = local_t2p_l18024_a94f615ac2_10._value if not local_t2p_l18024_a94f615ac2_10._state else local_t2p_l18024_a94f615ac2_10.get()
        local_t2p_l18025_1c05bcd258_11 = local_t2p_l18025_1c05bcd258_11._value if not local_t2p_l18025_1c05bcd258_11._state else local_t2p_l18025_1c05bcd258_11.get()
        local_t2p_l18026_9195a405f8_12 = local_t2p_l18026_9195a405f8_12._value if not local_t2p_l18026_9195a405f8_12._state else local_t2p_l18026_9195a405f8_12.get()
        local_t2p_l18027_12f09cecdc_13 = local_t2p_l18027_12f09cecdc_13._value if not local_t2p_l18027_12f09cecdc_13._state else local_t2p_l18027_12f09cecdc_13.get()
        local_t2p_l18028_338e81770b_14 = local_t2p_l18028_338e81770b_14._value if not local_t2p_l18028_338e81770b_14._state else local_t2p_l18028_338e81770b_14.get()
        local_t2p_l18029_3c6ca42e5c_15 = local_t2p_l18029_3c6ca42e5c_15._value if not local_t2p_l18029_3c6ca42e5c_15._state else local_t2p_l18029_3c6ca42e5c_15.get()
        local_t2p_l18030_e2293ab9a6_16 = local_t2p_l18030_e2293ab9a6_16._value if not local_t2p_l18030_e2293ab9a6_16._state else local_t2p_l18030_e2293ab9a6_16.get()
        local_t2p_l18031_47640e4be5_17 = local_t2p_l18031_47640e4be5_17._value if not local_t2p_l18031_47640e4be5_17._state else local_t2p_l18031_47640e4be5_17.get()
        local_t2p_l18032_dbc0eace59_18 = local_t2p_l18032_dbc0eace59_18._value if not local_t2p_l18032_dbc0eace59_18._state else local_t2p_l18032_dbc0eace59_18.get()
        local_t2p_l18033_07fe6439dc_19 = local_t2p_l18033_07fe6439dc_19._value if not local_t2p_l18033_07fe6439dc_19._state else local_t2p_l18033_07fe6439dc_19.get()
        local_t2p_l18034_d59ddb4422_20 = local_t2p_l18034_d59ddb4422_20._value if not local_t2p_l18034_d59ddb4422_20._state else local_t2p_l18034_d59ddb4422_20.get()
        local_t2p_l18035_08d7417f17_21 = local_t2p_l18035_08d7417f17_21._value if not local_t2p_l18035_08d7417f17_21._state else local_t2p_l18035_08d7417f17_21.get()
        local_t2p_l18036_8a969151a7_22 = local_t2p_l18036_8a969151a7_22._value if not local_t2p_l18036_8a969151a7_22._state else local_t2p_l18036_8a969151a7_22.get()
        local_t2p_l18037_2dea9e3c35_23 = local_t2p_l18037_2dea9e3c35_23._value if not local_t2p_l18037_2dea9e3c35_23._state else local_t2p_l18037_2dea9e3c35_23.get()
        local_t2p_l18038_f3b9581bee_24 = local_t2p_l18038_f3b9581bee_24._value if not local_t2p_l18038_f3b9581bee_24._state else local_t2p_l18038_f3b9581bee_24.get()
        local_t2p_l18043_50dde6de51_29 = local_t2p_l18043_50dde6de51_29._value if not local_t2p_l18043_50dde6de51_29._state else local_t2p_l18043_50dde6de51_29.get()
        local_t2p_l18044_88ef603d95_30 = local_t2p_l18044_88ef603d95_30._value if not local_t2p_l18044_88ef603d95_30._state else local_t2p_l18044_88ef603d95_30.get()
    global _linked_fn_chunk_react_dom_client_mjs_t2p_fn_309466_87eb983b8c, unit_4d89f1d7a209, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_fa6768f26563
    if not _linked_fn_chunk_react_dom_client_mjs_t2p_fn_309466_87eb983b8c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_chunk_react_dom_client_mjs_t2p_fn_309466_87eb983b8c = True
    try:
        value_32 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "timeoutHandle", True, True)
        local_t2p_l18045_511e684ecf_32 = value_32
        value_34 = local_t2p_l18045_511e684ecf_32
        value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_36 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_34, value_35, True)
        value_37 = local_t2p_l18045_511e684ecf_32
        value_38 = local_t2p_l18043_50dde6de51_29
        value_39 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_38, "timeoutHandle", True)
        value_40 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_37, value_39, True)
        value_41 = 1.0
        value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_41,))
        value_43 = unit_de618a50001c.fn_t2p_rt_core_ts_jsNegate_157033____b480cfc7b5(state, value_42, True)
        value_44 = local_t2p_l18045_511e684ecf_32
        value_45 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_44, True)
        value_46 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_43, value_45, True)
        value_47 = not (value_46)
        value_48 = value_47
        value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_48,))
        local_t2p_l18046_ba943e76bd_49 = value_49
        value_51 = local_t2p_l18046_ba943e76bd_49
        value_52 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_51, True)
        if value_52:
            value_54 = local_t2p_l18043_50dde6de51_29
            local_t2p_l18047_8a33d9fb30_54 = value_54
            value_56 = "timeoutHandle"
            value_57 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_56,))
            local_t2p_l18048_2a16029acd_57 = value_57
            value_59 = 1.0
            value_60 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_59,))
            value_61 = unit_de618a50001c.fn_t2p_rt_core_ts_jsNegate_157033____b480cfc7b5(state, value_60, True)
            local_t2p_l18049_4d032395f0_61 = value_61
            value_63 = local_t2p_l18047_8a33d9fb30_54
            value_64 = local_t2p_l18048_2a16029acd_57
            value_65 = local_t2p_l18049_4d032395f0_61
            value_66 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_63, value_64, value_65, True, True)
            value_67 = local_t2p_l18049_4d032395f0_61
            value_68 = value_67
            value_69 = value_68
            value_70 = local_t2p_l18038_f3b9581bee_24
            value_71 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_70, True)
            value_72 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_73 = local_t2p_l18045_511e684ecf_32
            value_74 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_73, True)
            value_75 = _Cell(value_74)
            value_76 = _Vector([value_75], 1)
            local_t2p_l18050_cade0ed22b_76 = _Cell(value_76)
            value_78 = local_t2p_l18050_cade0ed22b_76
            value_79 = value_78
            value_80 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_71, value_72, value_79, "cancelTimeout", True, True)
            value_81 = value_80
            value_53 = value_81
        else:
            value_82 = local_t2p_l18046_ba943e76bd_49
            value_53 = value_82
        value_83 = value_53
        value_84 = local_t2p_l18043_50dde6de51_29
        value_85 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_84, "cancelPendingCommit", True)
        local_t2p_l18051_367b3be621_85 = value_85
        value_87 = local_t2p_l18045_511e684ecf_32
        value_88 = local_t2p_l18051_367b3be621_85
        value_89 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_87, value_88, True)
        value_90 = local_t2p_l18051_367b3be621_85
        value_91 = value_90
        value_92 = value_91
        value_93 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        value_94 = local_t2p_l18045_511e684ecf_32
        value_95 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_94, True)
        value_96 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_93, value_95, True)
        value_97 = not (value_96)
        value_98 = value_97
        value_99 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_98,))
        local_t2p_l18052_2ceb19aa81_99 = value_99
        value_101 = local_t2p_l18052_2ceb19aa81_99
        value_102 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_101, True)
        if value_102:
            value_104 = local_t2p_l18043_50dde6de51_29
            local_t2p_l18053_337bcf6f20_104 = value_104
            value_106 = "cancelPendingCommit"
            value_107 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_106,))
            local_t2p_l18054_ea45e7faeb_107 = value_107
            value_109 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
            local_t2p_l18055_f9c93e254c_109 = value_109
            value_111 = local_t2p_l18053_337bcf6f20_104
            value_112 = local_t2p_l18054_ea45e7faeb_107
            value_113 = local_t2p_l18055_f9c93e254c_109
            value_114 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_111, value_112, value_113, True, True)
            value_115 = local_t2p_l18055_f9c93e254c_109
            value_116 = value_115
            value_117 = value_116
            value_118 = local_t2p_l18045_511e684ecf_32
            value_119 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_118, True)
            value_120 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_121 = _Vector([], 0)
            local_t2p_l18056_72a7691dd2_121 = _Cell(value_121)
            value_123 = local_t2p_l18056_72a7691dd2_121
            value_124 = value_123
            value_125 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_119, value_120, value_124, "timeoutHandle", True, True)
            value_126 = value_125
            value_103 = value_126
        else:
            value_127 = local_t2p_l18052_2ceb19aa81_99
            value_103 = value_127
        value_128 = value_103
        value_129 = 0.0
        value_130 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_129,))
        local_t2p_l18057_6606de52c1_130 = value_130
        value_132 = local_t2p_l18036_8a969151a7_22
        value_133 = local_t2p_l18057_6606de52c1_130
        value_134 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_132, value_133, True)
        value_135 = local_t2p_l18057_6606de52c1_130
        value_136 = value_135
        value_137 = value_136
        value_138 = local_t2p_l18037_2dea9e3c35_23
        value_139 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_138, True)
        value_140 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_141 = _Vector([], 0)
        local_t2p_l18058_4bc7399196_141 = _Cell(value_141)
        value_143 = local_t2p_l18058_4bc7399196_141
        value_144 = value_143
        value_145 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_139, value_140, value_144, "resetWorkInProgressStack", True, True)
        value_146 = local_t2p_l18043_50dde6de51_29
        local_t2p_l18059_38f33f0803_146 = value_146
        value_148 = local_t2p_l18018_7b163d510d_4
        value_149 = local_t2p_l18059_38f33f0803_146
        value_150 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_148, value_149, True)
        value_151 = local_t2p_l18059_38f33f0803_146
        value_152 = value_151
        value_153 = value_152
        value_154 = local_t2p_l18017_b809561324_3
        value_155 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_154, True)
        value_156 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_157 = local_t2p_l18043_50dde6de51_29
        value_158 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_157, "current", True)
        value_159 = _Cell(value_158)
        value_160 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        value_161 = _Cell(value_160)
        value_162 = _Vector([value_159, value_161], 2)
        local_t2p_l18060_e2e8138e6f_162 = _Cell(value_162)
        value_164 = local_t2p_l18060_e2e8138e6f_162
        value_165 = value_164
        value_166 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_155, value_156, value_165, "createWorkInProgress", True, True)
        local_t2p_l18061_4d8ad47603_166 = value_166
        value_168 = local_t2p_l18045_511e684ecf_32
        value_169 = local_t2p_l18061_4d8ad47603_166
        value_170 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_168, value_169, True)
        value_171 = local_t2p_l18061_4d8ad47603_166
        value_172 = value_171
        value_173 = value_172
        local_t2p_l18062_38117737e4_173 = value_173
        value_175 = local_t2p_l18019_db1aa399d2_5
        value_176 = local_t2p_l18062_38117737e4_173
        value_177 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_175, value_176, True)
        value_178 = local_t2p_l18062_38117737e4_173
        value_179 = value_178
        value_180 = value_179
        value_181 = local_t2p_l18044_88ef603d95_30
        local_t2p_l18063_561ebfc313_181 = value_181
        value_183 = local_t2p_l18020_0422cfbec8_6
        value_184 = local_t2p_l18063_561ebfc313_181
        value_185 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_183, value_184, True)
        value_186 = local_t2p_l18063_561ebfc313_181
        value_187 = value_186
        value_188 = value_187
        value_189 = 0.0
        value_190 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_189,))
        local_t2p_l18064_9f93a36df9_190 = value_190
        value_192 = local_t2p_l18021_e26ee57d82_7
        value_193 = local_t2p_l18064_9f93a36df9_190
        value_194 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_192, value_193, True)
        value_195 = local_t2p_l18064_9f93a36df9_190
        value_196 = value_195
        value_197 = value_196
        value_198 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        local_t2p_l18065_0f14a7e728_198 = value_198
        value_200 = local_t2p_l18022_0757f8f1b2_8
        value_201 = local_t2p_l18065_0f14a7e728_198
        value_202 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_200, value_201, True)
        value_203 = local_t2p_l18065_0f14a7e728_198
        value_204 = value_203
        value_205 = value_204
        value_206 = 1.0
        value_207 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_206,))
        value_208 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_207, True)
        value_209 = not (value_208)
        value_210 = value_209
        value_211 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_210,))
        local_t2p_l18066_22ba24cc4c_211 = value_211
        value_213 = local_t2p_l18023_6bb8c44616_9
        value_214 = local_t2p_l18066_22ba24cc4c_211
        value_215 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_213, value_214, True)
        value_216 = local_t2p_l18066_22ba24cc4c_211
        value_217 = value_216
        value_218 = value_217
        value_219 = local_t2p_l18014_66abcebb1f_0
        value_220 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_219, True)
        value_221 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_222 = local_t2p_l18043_50dde6de51_29
        value_223 = _Cell(value_222)
        value_224 = local_t2p_l18044_88ef603d95_30
        value_225 = _Cell(value_224)
        value_226 = _Vector([value_223, value_225], 2)
        local_t2p_l18067_0174eb2de1_226 = _Cell(value_226)
        value_228 = local_t2p_l18067_0174eb2de1_226
        value_229 = value_228
        value_230 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_220, value_221, value_229, "checkIfRootIsPrerendering", True, True)
        local_t2p_l18068_c5b9e7d535_230 = value_230
        value_232 = local_t2p_l18024_a94f615ac2_10
        value_233 = local_t2p_l18068_c5b9e7d535_230
        value_234 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_232, value_233, True)
        value_235 = local_t2p_l18068_c5b9e7d535_230
        value_236 = value_235
        value_237 = value_236
        value_238 = 1.0
        value_239 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_238,))
        value_240 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_239, True)
        value_241 = not (value_240)
        value_242 = value_241
        value_243 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_242,))
        local_t2p_l18069_85f6fdc838_243 = value_243
        value_245 = local_t2p_l18025_1c05bcd258_11
        value_246 = local_t2p_l18069_85f6fdc838_243
        value_247 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_245, value_246, True)
        value_248 = local_t2p_l18069_85f6fdc838_243
        value_249 = value_248
        value_250 = value_249
        def value_251():
            nonlocal local_t2p_l18014_66abcebb1f_0, local_t2p_l18015_658ca75f1c_1, local_t2p_l18016_d225884564_2, local_t2p_l18017_b809561324_3, local_t2p_l18018_7b163d510d_4, local_t2p_l18019_db1aa399d2_5, local_t2p_l18020_0422cfbec8_6, local_t2p_l18021_e26ee57d82_7, local_t2p_l18022_0757f8f1b2_8, local_t2p_l18023_6bb8c44616_9, local_t2p_l18024_a94f615ac2_10, local_t2p_l18025_1c05bcd258_11, local_t2p_l18026_9195a405f8_12, local_t2p_l18027_12f09cecdc_13, local_t2p_l18028_338e81770b_14, local_t2p_l18029_3c6ca42e5c_15, local_t2p_l18030_e2293ab9a6_16, local_t2p_l18031_47640e4be5_17, local_t2p_l18032_dbc0eace59_18, local_t2p_l18033_07fe6439dc_19, local_t2p_l18034_d59ddb4422_20, local_t2p_l18035_08d7417f17_21, local_t2p_l18036_8a969151a7_22, local_t2p_l18037_2dea9e3c35_23, local_t2p_l18038_f3b9581bee_24, local_t2p_l18043_50dde6de51_29, local_t2p_l18044_88ef603d95_30
            value_252 = 0.0
            value_253 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_252,))
            local_t2p_l18070_a26183c86f_253 = value_253
            value_255 = local_t2p_l18027_12f09cecdc_13
            value_256 = local_t2p_l18070_a26183c86f_253
            value_257 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_255, value_256, True)
            value_258 = local_t2p_l18070_a26183c86f_253
            value_259 = value_258
            value_260 = value_259
            local_t2p_l18071_f135e016d4_260 = value_260
            value_262 = local_t2p_l18028_338e81770b_14
            value_263 = local_t2p_l18071_f135e016d4_260
            value_264 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_262, value_263, True)
            value_265 = local_t2p_l18071_f135e016d4_260
            value_266 = value_265
            value_267 = value_266
            return value_267
        value_268 = value_251()
        local_t2p_l18072_9ee2849592_268 = value_268
        value_270 = local_t2p_l18029_3c6ca42e5c_15
        value_271 = local_t2p_l18072_9ee2849592_268
        value_272 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_270, value_271, True)
        value_273 = local_t2p_l18072_9ee2849592_268
        value_274 = value_273
        value_275 = value_274
        local_t2p_l18073_19db14b818_275 = value_275
        value_277 = local_t2p_l18030_e2293ab9a6_16
        value_278 = local_t2p_l18073_19db14b818_275
        value_279 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_277, value_278, True)
        value_280 = local_t2p_l18073_19db14b818_275
        value_281 = value_280
        value_282 = value_281
        local_t2p_l18074_87c16ade1e_282 = value_282
        value_284 = local_t2p_l18031_47640e4be5_17
        value_285 = local_t2p_l18074_87c16ade1e_282
        value_286 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_284, value_285, True)
        value_287 = local_t2p_l18074_87c16ade1e_282
        value_288 = value_287
        value_289 = value_288
        local_t2p_l18075_3fbbc0bf08_289 = value_289
        value_291 = local_t2p_l18032_dbc0eace59_18
        value_292 = local_t2p_l18075_3fbbc0bf08_289
        value_293 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_291, value_292, True)
        value_294 = local_t2p_l18075_3fbbc0bf08_289
        value_295 = value_294
        value_296 = value_295
        value_297 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        local_t2p_l18076_f8f680fe6c_297 = value_297
        value_299 = local_t2p_l18033_07fe6439dc_19
        value_300 = local_t2p_l18076_f8f680fe6c_297
        value_301 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_299, value_300, True)
        value_302 = local_t2p_l18076_f8f680fe6c_297
        value_303 = value_302
        value_304 = value_303
        local_t2p_l18077_0489a28b01_304 = value_304
        value_306 = local_t2p_l18034_d59ddb4422_20
        value_307 = local_t2p_l18077_0489a28b01_304
        value_308 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_306, value_307, True)
        value_309 = local_t2p_l18077_0489a28b01_304
        value_310 = value_309
        value_311 = value_310
        value_312 = 1.0
        value_313 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_312,))
        value_314 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_313, True)
        value_315 = not (value_314)
        value_316 = value_315
        value_317 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_316,))
        local_t2p_l18078_69aa78931e_317 = value_317
        value_319 = local_t2p_l18035_08d7417f17_21
        value_320 = local_t2p_l18078_69aa78931e_317
        value_321 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_319, value_320, True)
        value_322 = local_t2p_l18078_69aa78931e_317
        value_323 = value_322
        value_324 = value_323
        value_325 = local_t2p_l18015_658ca75f1c_1
        value_326 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_325, True)
        value_327 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_328 = local_t2p_l18043_50dde6de51_29
        value_329 = _Cell(value_328)
        value_330 = local_t2p_l18044_88ef603d95_30
        value_331 = _Cell(value_330)
        value_332 = _Vector([value_329, value_331], 2)
        local_t2p_l18079_7057ceac02_332 = _Cell(value_332)
        value_334 = local_t2p_l18079_7057ceac02_332
        value_335 = value_334
        value_336 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_326, value_327, value_335, "getEntangledLanes", True, True)
        local_t2p_l18080_d28f57acaa_336 = value_336
        value_338 = local_t2p_l18026_9195a405f8_12
        value_339 = local_t2p_l18080_d28f57acaa_336
        value_340 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_338, value_339, True)
        value_341 = local_t2p_l18080_d28f57acaa_336
        value_342 = value_341
        value_343 = value_342
        value_344 = local_t2p_l18016_d225884564_2
        value_345 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_344, True)
        value_346 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_347 = _Vector([], 0)
        local_t2p_l18081_538ea4fb82_347 = _Cell(value_347)
        value_349 = local_t2p_l18081_538ea4fb82_347
        value_350 = value_349
        value_351 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_345, value_346, value_350, "finishQueueingConcurrentUpdates", True, True)
        value_352 = local_t2p_l18045_511e684ecf_32
        value_353 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_352, True)
        return value_353
        value_354 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_354
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_dom_client_mjs_t2p_call_3105_15a55f5427 = False
def fn_chunk_react_dom_client_mjs_t2p_call_3105_15a55f5427(state, local_t2p_l18149_389d884dc0_0, local_t2p_l18150_a381bbf0db_1, local_t2p_l18151_9f0790cb90_2, local_t2p_l18152_0521569cc1_3, local_t2p_l18153_db9774c798_4, local_t2p_l18154_27fd2a4d50_5, local_t2p_l18155_52f4431dd9_6, local_t2p_l18156_23af29ad92_7, local_t2p_l18157_ecb3e89147_8, local_t2p_l18158_16ec6c536b_9, local_t2p_l18159_8f40c82c31_10, local_t2p_l18160_ff1d8df5a4_11, local_t2p_l18161_e591ecae02_12, local_t2p_l18162_aefb3e9b9d_13, local_t2p_l18163_ce1591b916_14, local_t2p_l18164_06e3b711b4_15, local_t2p_l18165_4f75ecf185_16, local_t2p_l18166_8f6b2b372c_17, _by_value=False):
    "Generated function: fn_chunk_react_dom_client_mjs_t2p_call_3105_15a55f5427"
    if not _by_value:
        local_t2p_l18149_389d884dc0_0 = local_t2p_l18149_389d884dc0_0._value if not local_t2p_l18149_389d884dc0_0._state else local_t2p_l18149_389d884dc0_0.get()
        local_t2p_l18150_a381bbf0db_1 = local_t2p_l18150_a381bbf0db_1._value if not local_t2p_l18150_a381bbf0db_1._state else local_t2p_l18150_a381bbf0db_1.get()
        local_t2p_l18151_9f0790cb90_2 = local_t2p_l18151_9f0790cb90_2._value if not local_t2p_l18151_9f0790cb90_2._state else local_t2p_l18151_9f0790cb90_2.get()
        local_t2p_l18152_0521569cc1_3 = local_t2p_l18152_0521569cc1_3._value if not local_t2p_l18152_0521569cc1_3._state else local_t2p_l18152_0521569cc1_3.get()
        local_t2p_l18153_db9774c798_4 = local_t2p_l18153_db9774c798_4._value if not local_t2p_l18153_db9774c798_4._state else local_t2p_l18153_db9774c798_4.get()
        local_t2p_l18154_27fd2a4d50_5 = local_t2p_l18154_27fd2a4d50_5._value if not local_t2p_l18154_27fd2a4d50_5._state else local_t2p_l18154_27fd2a4d50_5.get()
        local_t2p_l18155_52f4431dd9_6 = local_t2p_l18155_52f4431dd9_6._value if not local_t2p_l18155_52f4431dd9_6._state else local_t2p_l18155_52f4431dd9_6.get()
        local_t2p_l18156_23af29ad92_7 = local_t2p_l18156_23af29ad92_7._value if not local_t2p_l18156_23af29ad92_7._state else local_t2p_l18156_23af29ad92_7.get()
        local_t2p_l18157_ecb3e89147_8 = local_t2p_l18157_ecb3e89147_8._value if not local_t2p_l18157_ecb3e89147_8._state else local_t2p_l18157_ecb3e89147_8.get()
        local_t2p_l18158_16ec6c536b_9 = local_t2p_l18158_16ec6c536b_9._value if not local_t2p_l18158_16ec6c536b_9._state else local_t2p_l18158_16ec6c536b_9.get()
        local_t2p_l18159_8f40c82c31_10 = local_t2p_l18159_8f40c82c31_10._value if not local_t2p_l18159_8f40c82c31_10._state else local_t2p_l18159_8f40c82c31_10.get()
        local_t2p_l18160_ff1d8df5a4_11 = local_t2p_l18160_ff1d8df5a4_11._value if not local_t2p_l18160_ff1d8df5a4_11._state else local_t2p_l18160_ff1d8df5a4_11.get()
        local_t2p_l18161_e591ecae02_12 = local_t2p_l18161_e591ecae02_12._value if not local_t2p_l18161_e591ecae02_12._state else local_t2p_l18161_e591ecae02_12.get()
        local_t2p_l18162_aefb3e9b9d_13 = local_t2p_l18162_aefb3e9b9d_13._value if not local_t2p_l18162_aefb3e9b9d_13._state else local_t2p_l18162_aefb3e9b9d_13.get()
        local_t2p_l18163_ce1591b916_14 = local_t2p_l18163_ce1591b916_14._value if not local_t2p_l18163_ce1591b916_14._state else local_t2p_l18163_ce1591b916_14.get()
        local_t2p_l18164_06e3b711b4_15 = local_t2p_l18164_06e3b711b4_15._value if not local_t2p_l18164_06e3b711b4_15._state else local_t2p_l18164_06e3b711b4_15.get()
        local_t2p_l18165_4f75ecf185_16 = local_t2p_l18165_4f75ecf185_16._value if not local_t2p_l18165_4f75ecf185_16._state else local_t2p_l18165_4f75ecf185_16.get()
        local_t2p_l18166_8f6b2b372c_17 = local_t2p_l18166_8f6b2b372c_17._value if not local_t2p_l18166_8f6b2b372c_17._state else local_t2p_l18166_8f6b2b372c_17.get()
    global _linked_fn_chunk_react_dom_client_mjs_t2p_call_3105_15a55f5427, unit_16cbb68aee06, unit_51fda80c043a
    if not _linked_fn_chunk_react_dom_client_mjs_t2p_call_3105_15a55f5427:
        from harness._translated.units.apps.web.bootstrap.chunk_react_dom_client_9b75e67564.functions import part_6 as unit_16cbb68aee06
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_chunk_react_dom_client_mjs_t2p_call_3105_15a55f5427 = True
    try:
        value_19 = local_t2p_l18149_389d884dc0_0
        value_20 = local_t2p_l18150_a381bbf0db_1
        value_21 = local_t2p_l18151_9f0790cb90_2
        value_22 = local_t2p_l18152_0521569cc1_3
        value_23 = local_t2p_l18153_db9774c798_4
        value_24 = local_t2p_l18154_27fd2a4d50_5
        value_25 = local_t2p_l18155_52f4431dd9_6
        value_26 = local_t2p_l18156_23af29ad92_7
        value_27 = local_t2p_l18157_ecb3e89147_8
        value_28 = local_t2p_l18158_16ec6c536b_9
        value_29 = local_t2p_l18159_8f40c82c31_10
        value_30 = local_t2p_l18160_ff1d8df5a4_11
        value_31 = local_t2p_l18161_e591ecae02_12
        value_32 = local_t2p_l18162_aefb3e9b9d_13
        value_33 = local_t2p_l18166_8f6b2b372c_17
        value_34 = _Cell(value_33)
        value_35 = local_t2p_l18163_ce1591b916_14
        value_36 = _Cell(value_35)
        value_37 = local_t2p_l18164_06e3b711b4_15
        value_38 = _Cell(value_37)
        value_39 = local_t2p_l18165_4f75ecf185_16
        value_40 = _Cell(value_39)
        value_41 = local_t2p_l18166_8f6b2b372c_17
        value_42 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_41, 0.0, True)
        value_43 = local_t2p_l18166_8f6b2b372c_17
        value_44 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_43, 1.0, True)
        value_45 = _Cell(value_44)
        value_46 = unit_16cbb68aee06.fn_chunk_react_dom_client_mjs_t2p_fn_310555_7a2d35489c(state, value_19, value_20, value_21, value_22, value_23, value_24, value_25, value_26, value_27, value_28, value_29, value_30, value_31, value_32, value_34, value_36, value_38, value_40, value_42, value_45, True)
        return value_46
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_dom_client_mjs_t2p_fn_311610_f7c3fa2b92 = False
def fn_chunk_react_dom_client_mjs_t2p_fn_311610_f7c3fa2b92(state, local_t2p_l18183_9614c9461d_0, local_t2p_l18184_758e7b2b45_1, local_t2p_l18185_d78636d86d_2, local_t2p_l18186_b0aac8032a_3, local_t2p_l18187_d19bd8c1d1_4, local_t2p_l18188_6491e729f8_5, _by_value=False):
    "Generated function: fn_chunk_react_dom_client_mjs_t2p_fn_311610_f7c3fa2b92"
    if not _by_value:
        local_t2p_l18183_9614c9461d_0 = local_t2p_l18183_9614c9461d_0._value if not local_t2p_l18183_9614c9461d_0._state else local_t2p_l18183_9614c9461d_0.get()
        local_t2p_l18184_758e7b2b45_1 = local_t2p_l18184_758e7b2b45_1._value if not local_t2p_l18184_758e7b2b45_1._state else local_t2p_l18184_758e7b2b45_1.get()
    global _linked_fn_chunk_react_dom_client_mjs_t2p_fn_311610_f7c3fa2b92, unit_4d89f1d7a209, unit_a28d0c353178, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_chunk_react_dom_client_mjs_t2p_fn_311610_f7c3fa2b92:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_chunk_react_dom_client_mjs_t2p_fn_311610_f7c3fa2b92 = True
    try:
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "prevDispatcher", True, True)
        local_t2p_l18189_eb6fa25b28_7 = value_7
        value_9 = local_t2p_l18189_eb6fa25b28_7
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_9, value_10, True)
        value_12 = local_t2p_l18189_eb6fa25b28_7
        value_13 = local_t2p_l18183_9614c9461d_0
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_13, True)
        value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_14, "H", True)
        value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_12, value_15, True)
        value_17 = local_t2p_l18183_9614c9461d_0
        value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_17, True)
        local_t2p_l18190_9bef3dd9e0_18 = value_18
        value_20 = "H"
        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_20,))
        local_t2p_l18191_f9332ace1d_21 = value_21
        value_23 = local_t2p_l18184_758e7b2b45_1
        value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_23, True)
        local_t2p_l18192_c89fc171bb_24 = value_24
        value_26 = local_t2p_l18190_9bef3dd9e0_18
        value_27 = local_t2p_l18191_f9332ace1d_21
        value_28 = local_t2p_l18192_c89fc171bb_24
        value_29 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_26, value_27, value_28, True, True)
        value_30 = local_t2p_l18192_c89fc171bb_24
        value_31 = value_30
        value_32 = value_31
        value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        value_34 = local_t2p_l18189_eb6fa25b28_7
        value_35 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_34, True)
        value_36 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_33, value_35, True)
        value_37 = value_36
        value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_37,))
        value_39 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_38, True)
        if value_39:
            value_41 = local_t2p_l18184_758e7b2b45_1
            value_42 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_41, True)
            value_40 = value_42
        else:
            value_43 = local_t2p_l18189_eb6fa25b28_7
            value_44 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_43, True)
            value_40 = value_44
        return value_40
        value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_45
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_dom_client_mjs_t2p_fn_312444_091c608340 = False
def fn_chunk_react_dom_client_mjs_t2p_fn_312444_091c608340(state, local_t2p_l18250_9beb79ca45_0, local_t2p_l18251_06da3b34df_1, local_t2p_l18252_10982a5227_2, local_t2p_l18253_42b54aa629_3, local_t2p_l18254_2a5bf01b42_4, local_t2p_l18255_4cb98e5787_5, local_t2p_l18256_26a497218f_6, local_t2p_l18257_fc73f7c55c_7, local_t2p_l18258_1e3dd2dfb7_8, local_t2p_l18259_d0878257f6_9, local_t2p_l18260_27bc17f3a5_10, local_t2p_l18261_97c3c4ec30_11, local_t2p_l18262_5041ca8dcd_12, local_t2p_l18263_7015ea1010_13, local_t2p_l18264_18b9a14937_14, local_t2p_l18265_866196ff0a_15, local_t2p_l18266_ffa4b1a002_16, local_t2p_l18267_bbe2a1e34d_17, local_t2p_l18268_34f7e98e4d_18, local_t2p_l18269_c70e0fb007_19, local_t2p_l18270_83478ab7be_20, local_t2p_l18271_fbaf3a06b2_21, local_t2p_l18272_bb7bff5be0_22, local_t2p_l18273_52325eeb35_23, local_t2p_l18274_a5196b1c86_24, local_t2p_l18275_720280bb67_25, local_t2p_l18276_b85d2c1d34_26, local_t2p_l18277_93bb4787bc_27, _by_value=False):
    "Generated function: fn_chunk_react_dom_client_mjs_t2p_fn_312444_091c608340"
    if not _by_value:
        local_t2p_l18250_9beb79ca45_0 = local_t2p_l18250_9beb79ca45_0._value if not local_t2p_l18250_9beb79ca45_0._state else local_t2p_l18250_9beb79ca45_0.get()
        local_t2p_l18251_06da3b34df_1 = local_t2p_l18251_06da3b34df_1._value if not local_t2p_l18251_06da3b34df_1._state else local_t2p_l18251_06da3b34df_1.get()
        local_t2p_l18252_10982a5227_2 = local_t2p_l18252_10982a5227_2._value if not local_t2p_l18252_10982a5227_2._state else local_t2p_l18252_10982a5227_2.get()
        local_t2p_l18253_42b54aa629_3 = local_t2p_l18253_42b54aa629_3._value if not local_t2p_l18253_42b54aa629_3._state else local_t2p_l18253_42b54aa629_3.get()
        local_t2p_l18254_2a5bf01b42_4 = local_t2p_l18254_2a5bf01b42_4._value if not local_t2p_l18254_2a5bf01b42_4._state else local_t2p_l18254_2a5bf01b42_4.get()
        local_t2p_l18255_4cb98e5787_5 = local_t2p_l18255_4cb98e5787_5._value if not local_t2p_l18255_4cb98e5787_5._state else local_t2p_l18255_4cb98e5787_5.get()
        local_t2p_l18256_26a497218f_6 = local_t2p_l18256_26a497218f_6._value if not local_t2p_l18256_26a497218f_6._state else local_t2p_l18256_26a497218f_6.get()
        local_t2p_l18257_fc73f7c55c_7 = local_t2p_l18257_fc73f7c55c_7._value if not local_t2p_l18257_fc73f7c55c_7._state else local_t2p_l18257_fc73f7c55c_7.get()
        local_t2p_l18258_1e3dd2dfb7_8 = local_t2p_l18258_1e3dd2dfb7_8._value if not local_t2p_l18258_1e3dd2dfb7_8._state else local_t2p_l18258_1e3dd2dfb7_8.get()
        local_t2p_l18259_d0878257f6_9 = local_t2p_l18259_d0878257f6_9._value if not local_t2p_l18259_d0878257f6_9._state else local_t2p_l18259_d0878257f6_9.get()
        local_t2p_l18260_27bc17f3a5_10 = local_t2p_l18260_27bc17f3a5_10._value if not local_t2p_l18260_27bc17f3a5_10._state else local_t2p_l18260_27bc17f3a5_10.get()
        local_t2p_l18261_97c3c4ec30_11 = local_t2p_l18261_97c3c4ec30_11._value if not local_t2p_l18261_97c3c4ec30_11._state else local_t2p_l18261_97c3c4ec30_11.get()
        local_t2p_l18262_5041ca8dcd_12 = local_t2p_l18262_5041ca8dcd_12._value if not local_t2p_l18262_5041ca8dcd_12._state else local_t2p_l18262_5041ca8dcd_12.get()
        local_t2p_l18263_7015ea1010_13 = local_t2p_l18263_7015ea1010_13._value if not local_t2p_l18263_7015ea1010_13._state else local_t2p_l18263_7015ea1010_13.get()
        local_t2p_l18264_18b9a14937_14 = local_t2p_l18264_18b9a14937_14._value if not local_t2p_l18264_18b9a14937_14._state else local_t2p_l18264_18b9a14937_14.get()
        local_t2p_l18265_866196ff0a_15 = local_t2p_l18265_866196ff0a_15._value if not local_t2p_l18265_866196ff0a_15._state else local_t2p_l18265_866196ff0a_15.get()
        local_t2p_l18266_ffa4b1a002_16 = local_t2p_l18266_ffa4b1a002_16._value if not local_t2p_l18266_ffa4b1a002_16._state else local_t2p_l18266_ffa4b1a002_16.get()
        local_t2p_l18267_bbe2a1e34d_17 = local_t2p_l18267_bbe2a1e34d_17._value if not local_t2p_l18267_bbe2a1e34d_17._state else local_t2p_l18267_bbe2a1e34d_17.get()
        local_t2p_l18268_34f7e98e4d_18 = local_t2p_l18268_34f7e98e4d_18._value if not local_t2p_l18268_34f7e98e4d_18._state else local_t2p_l18268_34f7e98e4d_18.get()
        local_t2p_l18269_c70e0fb007_19 = local_t2p_l18269_c70e0fb007_19._value if not local_t2p_l18269_c70e0fb007_19._state else local_t2p_l18269_c70e0fb007_19.get()
        local_t2p_l18270_83478ab7be_20 = local_t2p_l18270_83478ab7be_20._value if not local_t2p_l18270_83478ab7be_20._state else local_t2p_l18270_83478ab7be_20.get()
        local_t2p_l18275_720280bb67_25 = local_t2p_l18275_720280bb67_25._value if not local_t2p_l18275_720280bb67_25._state else local_t2p_l18275_720280bb67_25.get()
        local_t2p_l18277_93bb4787bc_27 = local_t2p_l18277_93bb4787bc_27._value if not local_t2p_l18277_93bb4787bc_27._state else local_t2p_l18277_93bb4787bc_27.get()
    global _linked_fn_chunk_react_dom_client_mjs_t2p_fn_312444_091c608340, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_58f9b655bc45, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_cffcc7664ef6, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_fa6768f26563
    if not _linked_fn_chunk_react_dom_client_mjs_t2p_fn_312444_091c608340:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import bitwise_5023304fae as unit_58f9b655bc45
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from harness._translated.units.apps.web.bootstrap.chunk_react_dom_client_9b75e67564 import types as unit_cffcc7664ef6
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_chunk_react_dom_client_mjs_t2p_fn_312444_091c608340 = True
    try:
        value_29 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "prevExecutionContext", True, True)
        local_t2p_l18278_49ae888526_29 = value_29
        value_31 = local_t2p_l18278_49ae888526_29
        value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_33 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_31, value_32, True)
        value_34 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "prevDispatcher", True, True)
        local_t2p_l18279_2534d18e1c_34 = value_34
        value_36 = local_t2p_l18279_2534d18e1c_34
        value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_38 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_36, value_37, True)
        value_39 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "prevAsyncDispatcher", True, True)
        local_t2p_l18280_0e32a27377_39 = value_39
        value_41 = local_t2p_l18280_0e32a27377_39
        value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_43 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_41, value_42, True)
        value_44 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "exitStatus", True, True)
        local_t2p_l18281_d65c498f48_44 = value_44
        value_46 = local_t2p_l18281_d65c498f48_44
        value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_48 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_46, value_47, True)
        value_49 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "unitOfWork", True, True)
        local_t2p_l18282_4fbf7a9105_49 = value_49
        value_51 = local_t2p_l18282_4fbf7a9105_49
        value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_53 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_51, value_52, True)
        value_54 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "thrownValue", True, True)
        local_t2p_l18283_1d2753e248_54 = value_54
        value_56 = local_t2p_l18283_1d2753e248_54
        value_57 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_58 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_56, value_57, True)
        value_59 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "reason", True, True)
        local_t2p_l18284_8f320cc9ef_59 = value_59
        value_61 = local_t2p_l18284_8f320cc9ef_59
        value_62 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_63 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_61, value_62, True)
        value_64 = local_t2p_l18278_49ae888526_29
        value_65 = local_t2p_l18255_4cb98e5787_5
        value_66 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_65, True)
        value_67 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_64, value_66, True)
        value_68 = local_t2p_l18255_4cb98e5787_5
        value_69 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_68, "executionContext", True)
        local_t2p_l18285_137d20106a_69 = value_69
        value_71 = local_t2p_l18285_137d20106a_69
        value_72 = 2.0
        value_73 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_72,))
        value_74 = unit_58f9b655bc45.fn_t2p_rt_bitwise_ts_jsBitOr_1703____205d549434(state, value_71, value_73, True)
        local_t2p_l18286_b965a19c52_74 = value_74
        value_76 = local_t2p_l18255_4cb98e5787_5
        value_77 = local_t2p_l18286_b965a19c52_74
        value_78 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_76, value_77, True)
        value_79 = local_t2p_l18286_b965a19c52_74
        value_80 = value_79
        value_81 = value_80
        value_82 = value_81
        value_83 = local_t2p_l18279_2534d18e1c_34
        value_84 = local_t2p_l18267_bbe2a1e34d_17
        value_85 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_84, True)
        value_86 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_87 = _Vector([], 0)
        local_t2p_l18287_998f30ee89_87 = _Cell(value_87)
        value_89 = local_t2p_l18287_998f30ee89_87
        value_90 = value_89
        value_91 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_85, value_86, value_90, "pushDispatcher", True, True)
        value_92 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_83, value_91, True)
        value_93 = local_t2p_l18280_0e32a27377_39
        value_94 = local_t2p_l18268_34f7e98e4d_18
        value_95 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_94, True)
        value_96 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_97 = _Vector([], 0)
        local_t2p_l18288_a13589e2a9_97 = _Cell(value_97)
        value_99 = local_t2p_l18288_a13589e2a9_97
        value_100 = value_99
        value_101 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_95, value_96, value_100, "pushAsyncDispatcher", True, True)
        value_102 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_93, value_101, True)
        value_103 = local_t2p_l18256_26a497218f_6
        value_104 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_103, True)
        value_105 = local_t2p_l18275_720280bb67_25
        value_106 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_104, value_105, True)
        value_107 = not (value_106)
        value_108 = value_107
        value_109 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_108,))
        local_t2p_l18289_9b0780deaa_109 = value_109
        value_111 = local_t2p_l18289_9b0780deaa_109
        value_112 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_111, True)
        if value_112:
            value_114 = local_t2p_l18289_9b0780deaa_109
            value_113 = value_114
        else:
            value_115 = local_t2p_l18258_1e3dd2dfb7_8
            value_116 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_115, True)
            value_117 = local_t2p_l18276_b85d2c1d34_26._value if not local_t2p_l18276_b85d2c1d34_26._state else local_t2p_l18276_b85d2c1d34_26.get()
            value_118 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_116, value_117, True)
            value_119 = not (value_118)
            value_120 = value_119
            value_121 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_120,))
            value_113 = value_121
        value_122 = value_113
        value_123 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_122, True)
        if value_123:
            value_124 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
            local_t2p_l18290_4fd507356a_124 = value_124
            value_126 = local_t2p_l18263_7015ea1010_13
            value_127 = local_t2p_l18290_4fd507356a_124
            value_128 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_126, value_127, True)
            value_129 = local_t2p_l18290_4fd507356a_124
            value_130 = value_129
            value_131 = value_130
            value_132 = local_t2p_l18265_866196ff0a_15
            value_133 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_132, True)
            value_134 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_135 = local_t2p_l18275_720280bb67_25
            value_136 = _Cell(value_135)
            value_137 = local_t2p_l18276_b85d2c1d34_26._value if not local_t2p_l18276_b85d2c1d34_26._state else local_t2p_l18276_b85d2c1d34_26.get()
            value_138 = _Cell(value_137)
            value_139 = _Vector([value_136, value_138], 2)
            local_t2p_l18291_3a14672315_139 = _Cell(value_139)
            value_141 = local_t2p_l18291_3a14672315_139
            value_142 = value_141
            value_143 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_133, value_134, value_142, "prepareFreshStack", True, True)
            value_144 = value_143
        else:
            pass
        value_145 = 1.0
        value_146 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_145,))
        value_147 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_146, True)
        value_148 = not (value_147)
        value_149 = value_148
        value_150 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_149,))
        local_t2p_l18292_afda89e539_150 = value_150
        value_152 = local_t2p_l18292_afda89e539_150
        local_t2p_l18276_b85d2c1d34_26._value = value_152
        local_t2p_l18276_b85d2c1d34_26._state = 0
        value_153 = local_t2p_l18292_afda89e539_150
        value_154 = value_153
        value_155 = value_154
        value_156 = local_t2p_l18281_d65c498f48_44
        value_157 = local_t2p_l18262_5041ca8dcd_12
        value_158 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_157, True)
        value_159 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_156, value_158, True)
        value_160 = None
        try:
            try:
                local_t2p_l18293_50c16070bc_161 = True
                while True:
                    value_163 = local_t2p_l18293_50c16070bc_161
                    value_164 = value_163
                    if not value_163:
                        value_165 = 1.0
                        value_166 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_165,))
                        value_167 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_166, True)
                        value_164 = value_167
                    value_168 = value_164
                    if not value_168:
                        break
                    try:
                        def value_169():
                            nonlocal local_t2p_l18250_9beb79ca45_0, local_t2p_l18251_06da3b34df_1, local_t2p_l18252_10982a5227_2, local_t2p_l18253_42b54aa629_3, local_t2p_l18254_2a5bf01b42_4, local_t2p_l18255_4cb98e5787_5, local_t2p_l18256_26a497218f_6, local_t2p_l18257_fc73f7c55c_7, local_t2p_l18258_1e3dd2dfb7_8, local_t2p_l18259_d0878257f6_9, local_t2p_l18260_27bc17f3a5_10, local_t2p_l18261_97c3c4ec30_11, local_t2p_l18262_5041ca8dcd_12, local_t2p_l18263_7015ea1010_13, local_t2p_l18264_18b9a14937_14, local_t2p_l18265_866196ff0a_15, local_t2p_l18266_ffa4b1a002_16, local_t2p_l18267_bbe2a1e34d_17, local_t2p_l18268_34f7e98e4d_18, local_t2p_l18269_c70e0fb007_19, local_t2p_l18270_83478ab7be_20, local_t2p_l18275_720280bb67_25, local_t2p_l18277_93bb4787bc_27, local_t2p_l18293_50c16070bc_161
                            local_t2p_l18293_50c16070bc_161 = False
                            value_170 = None
                            try:
                                try:
                                    value_172 = None
                                    try:
                                        try:
                                            value_174 = 0.0
                                            value_175 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_174,))
                                            value_176 = local_t2p_l18259_d0878257f6_9
                                            value_177 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_176, True)
                                            value_178 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_175, value_177, True)
                                            value_179 = not (value_178)
                                            value_180 = value_179
                                            value_181 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_180,))
                                            local_t2p_l18294_bd73bbdc57_181 = value_181
                                            value_183 = local_t2p_l18294_bd73bbdc57_181
                                            value_184 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_183, True)
                                            if value_184:
                                                value_186 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                                value_187 = local_t2p_l18257_fc73f7c55c_7
                                                value_188 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_187, True)
                                                value_189 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_186, value_188, True)
                                                value_190 = not (value_189)
                                                value_191 = value_190
                                                value_192 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_191,))
                                                value_185 = value_192
                                            else:
                                                value_193 = local_t2p_l18294_bd73bbdc57_181
                                                value_185 = value_193
                                            value_194 = value_185
                                            value_195 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_194, True)
                                            if value_195:
                                                value_196 = local_t2p_l18282_4fbf7a9105_49
                                                value_197 = local_t2p_l18257_fc73f7c55c_7
                                                value_198 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_197, True)
                                                value_199 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_196, value_198, True)
                                                value_200 = local_t2p_l18283_1d2753e248_54
                                                value_201 = local_t2p_l18260_27bc17f3a5_10
                                                value_202 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_201, True)
                                                value_203 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_200, value_202, True)
                                                value_204 = local_t2p_l18259_d0878257f6_9
                                                value_205 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_204, True)
                                                local_t2p_l18295_7e8690dc00_205 = value_205
                                                local_t2p_l18296_aeacba9994_206 = 6
                                                value_208 = None
                                                try:
                                                    try:
                                                        def value_210():
                                                            nonlocal local_t2p_l18250_9beb79ca45_0, local_t2p_l18251_06da3b34df_1, local_t2p_l18252_10982a5227_2, local_t2p_l18253_42b54aa629_3, local_t2p_l18254_2a5bf01b42_4, local_t2p_l18255_4cb98e5787_5, local_t2p_l18256_26a497218f_6, local_t2p_l18257_fc73f7c55c_7, local_t2p_l18258_1e3dd2dfb7_8, local_t2p_l18259_d0878257f6_9, local_t2p_l18260_27bc17f3a5_10, local_t2p_l18261_97c3c4ec30_11, local_t2p_l18262_5041ca8dcd_12, local_t2p_l18263_7015ea1010_13, local_t2p_l18264_18b9a14937_14, local_t2p_l18265_866196ff0a_15, local_t2p_l18266_ffa4b1a002_16, local_t2p_l18267_bbe2a1e34d_17, local_t2p_l18268_34f7e98e4d_18, local_t2p_l18269_c70e0fb007_19, local_t2p_l18270_83478ab7be_20, local_t2p_l18275_720280bb67_25, local_t2p_l18277_93bb4787bc_27, local_t2p_l18293_50c16070bc_161, local_t2p_l18296_aeacba9994_206
                                                            value_211 = local_t2p_l18296_aeacba9994_206
                                                            value_212 = value_211 == 6
                                                            value_213 = value_212
                                                            if value_212:
                                                                value_214 = local_t2p_l18295_7e8690dc00_205
                                                                value_215 = 8.0
                                                                value_216 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_215,))
                                                                value_217 = _storage._equal_e18b50ad06c684(value_214, value_216)
                                                                value_213 = value_217
                                                            if value_213:
                                                                local_t2p_l18296_aeacba9994_206 = 0
                                                            else:
                                                                pass
                                                            value_218 = local_t2p_l18296_aeacba9994_206
                                                            value_219 = value_218 == 6
                                                            value_220 = value_219
                                                            if value_219:
                                                                value_221 = local_t2p_l18295_7e8690dc00_205
                                                                value_222 = 3.0
                                                                value_223 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_222,))
                                                                value_224 = _storage._equal_e18b50ad06c684(value_221, value_223)
                                                                value_220 = value_224
                                                            if value_220:
                                                                local_t2p_l18296_aeacba9994_206 = 1
                                                            else:
                                                                pass
                                                            value_225 = local_t2p_l18296_aeacba9994_206
                                                            value_226 = value_225 == 6
                                                            value_227 = value_226
                                                            if value_226:
                                                                value_228 = local_t2p_l18295_7e8690dc00_205
                                                                value_229 = 2.0
                                                                value_230 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_229,))
                                                                value_231 = _storage._equal_e18b50ad06c684(value_228, value_230)
                                                                value_227 = value_231
                                                            if value_227:
                                                                local_t2p_l18296_aeacba9994_206 = 2
                                                            else:
                                                                pass
                                                            value_232 = local_t2p_l18296_aeacba9994_206
                                                            value_233 = value_232 == 6
                                                            value_234 = value_233
                                                            if value_233:
                                                                value_235 = local_t2p_l18295_7e8690dc00_205
                                                                value_236 = 9.0
                                                                value_237 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_236,))
                                                                value_238 = _storage._equal_e18b50ad06c684(value_235, value_237)
                                                                value_234 = value_238
                                                            if value_234:
                                                                local_t2p_l18296_aeacba9994_206 = 3
                                                            else:
                                                                pass
                                                            value_239 = local_t2p_l18296_aeacba9994_206
                                                            value_240 = value_239 == 6
                                                            value_241 = value_240
                                                            if value_240:
                                                                value_242 = local_t2p_l18295_7e8690dc00_205
                                                                value_243 = 6.0
                                                                value_244 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_243,))
                                                                value_245 = _storage._equal_e18b50ad06c684(value_242, value_244)
                                                                value_241 = value_245
                                                            if value_241:
                                                                local_t2p_l18296_aeacba9994_206 = 4
                                                            else:
                                                                pass
                                                            value_246 = local_t2p_l18296_aeacba9994_206
                                                            value_247 = value_246 == 6
                                                            if value_247:
                                                                local_t2p_l18296_aeacba9994_206 = 5
                                                            else:
                                                                pass
                                                            value_248 = local_t2p_l18296_aeacba9994_206
                                                            value_249 = value_248 <= 0
                                                            if value_249:
                                                                value_250 = local_t2p_l18264_18b9a14937_14
                                                                value_251 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_250, True)
                                                                value_252 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                value_253 = _Vector([], 0)
                                                                local_t2p_l18297_975d3dd209_253 = _Cell(value_253)
                                                                value_255 = local_t2p_l18297_975d3dd209_253
                                                                value_256 = value_255
                                                                value_257 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_251, value_252, value_256, "resetWorkInProgressStack", True, True)
                                                                value_258 = 6.0
                                                                value_259 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_258,))
                                                                local_t2p_l18298_4d93823346_259 = value_259
                                                                value_261 = local_t2p_l18281_d65c498f48_44
                                                                value_262 = local_t2p_l18298_4d93823346_259
                                                                value_263 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_261, value_262, True)
                                                                value_264 = local_t2p_l18298_4d93823346_259
                                                                value_265 = value_264
                                                                value_266 = value_265
                                                                value_267 = unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_label_bre_822642f1a9._empty_0
                                                                raise _Thrown("_exception_27c57838fc2586", value_267, True)
                                                            else:
                                                                pass
                                                            value_268 = local_t2p_l18296_aeacba9994_206
                                                            value_269 = value_268 <= 1
                                                            if value_269:
                                                                pass
                                                            else:
                                                                pass
                                                            value_270 = local_t2p_l18296_aeacba9994_206
                                                            value_271 = value_270 <= 2
                                                            if value_271:
                                                                pass
                                                            else:
                                                                pass
                                                            value_272 = local_t2p_l18296_aeacba9994_206
                                                            value_273 = value_272 <= 3
                                                            if value_273:
                                                                pass
                                                            else:
                                                                pass
                                                            value_274 = local_t2p_l18296_aeacba9994_206
                                                            value_275 = value_274 <= 4
                                                            if value_275:
                                                                value_276 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                                                value_277 = local_t2p_l18254_2a5bf01b42_4
                                                                value_278 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_277, True)
                                                                value_279 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_278, "current", True)
                                                                value_280 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_276, value_279, True)
                                                                value_281 = value_280
                                                                value_282 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_281,))
                                                                local_t2p_l18299_a8e073ad89_282 = value_282
                                                                value_284 = local_t2p_l18299_a8e073ad89_282
                                                                value_285 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_284, True)
                                                                if value_285:
                                                                    value_287 = 0.0
                                                                    value_288 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_287,))
                                                                    value_289 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_288, True)
                                                                    value_290 = not (value_289)
                                                                    value_291 = value_290
                                                                    value_292 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_291,))
                                                                    local_t2p_l18300_a4495b7fe8_292 = value_292
                                                                    value_294 = local_t2p_l18300_a4495b7fe8_292
                                                                    local_t2p_l18276_b85d2c1d34_26._value = value_294
                                                                    local_t2p_l18276_b85d2c1d34_26._state = 0
                                                                    value_295 = local_t2p_l18300_a4495b7fe8_292
                                                                    value_296 = value_295
                                                                    value_297 = value_296
                                                                    value_286 = value_297
                                                                else:
                                                                    value_298 = local_t2p_l18299_a8e073ad89_282
                                                                    value_286 = value_298
                                                                value_299 = value_286
                                                                value_300 = local_t2p_l18284_8f320cc9ef_59
                                                                value_301 = local_t2p_l18259_d0878257f6_9
                                                                value_302 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_301, True)
                                                                value_303 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_300, value_302, True)
                                                                value_304 = 0.0
                                                                value_305 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_304,))
                                                                local_t2p_l18301_e1082e067c_305 = value_305
                                                                value_307 = local_t2p_l18259_d0878257f6_9
                                                                value_308 = local_t2p_l18301_e1082e067c_305
                                                                value_309 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_307, value_308, True)
                                                                value_310 = local_t2p_l18301_e1082e067c_305
                                                                value_311 = value_310
                                                                value_312 = value_311
                                                                value_313 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                                                local_t2p_l18302_46ffd3ba6c_313 = value_313
                                                                value_315 = local_t2p_l18260_27bc17f3a5_10
                                                                value_316 = local_t2p_l18302_46ffd3ba6c_313
                                                                value_317 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_315, value_316, True)
                                                                value_318 = local_t2p_l18302_46ffd3ba6c_313
                                                                value_319 = value_318
                                                                value_320 = value_319
                                                                value_321 = local_t2p_l18270_83478ab7be_20
                                                                value_322 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_321, True)
                                                                value_323 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                value_324 = local_t2p_l18275_720280bb67_25
                                                                value_325 = _Cell(value_324)
                                                                value_326 = local_t2p_l18282_4fbf7a9105_49
                                                                value_327 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_326, True)
                                                                value_328 = _Cell(value_327)
                                                                value_329 = local_t2p_l18283_1d2753e248_54
                                                                value_330 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_329, True)
                                                                value_331 = _Cell(value_330)
                                                                value_332 = local_t2p_l18284_8f320cc9ef_59
                                                                value_333 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_332, True)
                                                                value_334 = _Cell(value_333)
                                                                value_335 = _Vector([value_325, value_328, value_331, value_334], 4)
                                                                local_t2p_l18303_00f8138c64_335 = _Cell(value_335)
                                                                value_337 = local_t2p_l18303_00f8138c64_335
                                                                value_338 = value_337
                                                                value_339 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_322, value_323, value_338, "throwAndUnwindWorkLoop", True, True)
                                                                value_340 = local_t2p_l18277_93bb4787bc_27
                                                                local_t2p_l18304_fbe8a159d4_340 = value_340
                                                                value_342 = local_t2p_l18304_fbe8a159d4_340
                                                                value_343 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_342, True)
                                                                if value_343:
                                                                    value_345 = local_t2p_l18261_97c3c4ec30_11
                                                                    value_346 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_345, True)
                                                                    value_344 = value_346
                                                                else:
                                                                    value_347 = local_t2p_l18304_fbe8a159d4_340
                                                                    value_344 = value_347
                                                                value_348 = value_344
                                                                value_349 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_348, True)
                                                                if value_349:
                                                                    value_350 = 0.0
                                                                    value_351 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_350,))
                                                                    local_t2p_l18305_dcfba43727_351 = value_351
                                                                    value_353 = local_t2p_l18281_d65c498f48_44
                                                                    value_354 = local_t2p_l18305_dcfba43727_351
                                                                    value_355 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_353, value_354, True)
                                                                    value_356 = local_t2p_l18305_dcfba43727_351
                                                                    value_357 = value_356
                                                                    value_358 = value_357
                                                                    value_359 = unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_label_bre_822642f1a9._empty_0
                                                                    raise _Thrown("_exception_27c57838fc2586", value_359, True)
                                                                else:
                                                                    pass
                                                                value_360 = unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_switch_br_f39d060c7d._empty_0
                                                                raise _Thrown("_exception_d6087d1f0d3d47", value_360, True)
                                                            else:
                                                                pass
                                                            value_361 = local_t2p_l18296_aeacba9994_206
                                                            value_362 = value_361 <= 5
                                                            if value_362:
                                                                value_363 = local_t2p_l18259_d0878257f6_9
                                                                value_364 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_363, True)
                                                                local_t2p_l18306_8ce8cfd822_364 = value_364
                                                                value_366 = local_t2p_l18284_8f320cc9ef_59
                                                                value_367 = local_t2p_l18306_8ce8cfd822_364
                                                                value_368 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_366, value_367, True)
                                                                value_369 = local_t2p_l18306_8ce8cfd822_364
                                                                value_370 = value_369
                                                                value_371 = value_370
                                                                value_372 = 0.0
                                                                value_373 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_372,))
                                                                local_t2p_l18307_fbf9582282_373 = value_373
                                                                value_375 = local_t2p_l18259_d0878257f6_9
                                                                value_376 = local_t2p_l18307_fbf9582282_373
                                                                value_377 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_375, value_376, True)
                                                                value_378 = local_t2p_l18307_fbf9582282_373
                                                                value_379 = value_378
                                                                value_380 = value_379
                                                                value_381 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                                                local_t2p_l18308_79fce95c3a_381 = value_381
                                                                value_383 = local_t2p_l18260_27bc17f3a5_10
                                                                value_384 = local_t2p_l18308_79fce95c3a_381
                                                                value_385 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_383, value_384, True)
                                                                value_386 = local_t2p_l18308_79fce95c3a_381
                                                                value_387 = value_386
                                                                value_388 = value_387
                                                                value_389 = local_t2p_l18270_83478ab7be_20
                                                                value_390 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_389, True)
                                                                value_391 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                value_392 = local_t2p_l18275_720280bb67_25
                                                                value_393 = _Cell(value_392)
                                                                value_394 = local_t2p_l18282_4fbf7a9105_49
                                                                value_395 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_394, True)
                                                                value_396 = _Cell(value_395)
                                                                value_397 = local_t2p_l18283_1d2753e248_54
                                                                value_398 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_397, True)
                                                                value_399 = _Cell(value_398)
                                                                value_400 = local_t2p_l18284_8f320cc9ef_59
                                                                value_401 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_400, True)
                                                                value_402 = _Cell(value_401)
                                                                value_403 = _Vector([value_393, value_396, value_399, value_402], 4)
                                                                local_t2p_l18309_f168c4da2b_403 = _Cell(value_403)
                                                                value_405 = local_t2p_l18309_f168c4da2b_403
                                                                value_406 = value_405
                                                                value_407 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_390, value_391, value_406, "throwAndUnwindWorkLoop", True, True)
                                                                value_408 = value_407
                                                            else:
                                                                pass
                                                        value_210()
                                                    except _Thrown as value_209:
                                                        if value_209.type_key == "_exception_d6087d1f0d3d47":
                                                            local_t2p_l18310_072dd3b672_408 = _Cell(value_209.value)
                                                        else:
                                                            raise
                                                except BaseException as value_209:
                                                    value_208 = value_209
                                                if not isinstance(value_208, (_Exit, _Abort)):
                                                    try:
                                                        with _Unwinding(state, value_208):
                                                            pass
                                                    except BaseException as value_209:
                                                        value_208 = value_209
                                                if value_208 is not None:
                                                    raise value_208
                                            else:
                                                pass
                                            value_410 = local_t2p_l18269_c70e0fb007_19
                                            value_411 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_410, True)
                                            value_412 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                            value_413 = _Vector([], 0)
                                            local_t2p_l18311_e9684c5730_413 = _Cell(value_413)
                                            value_415 = local_t2p_l18311_e9684c5730_413
                                            value_416 = value_415
                                            value_417 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_411, value_412, value_416, "workLoopSync", True, True)
                                            value_418 = local_t2p_l18262_5041ca8dcd_12
                                            value_419 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_418, True)
                                            local_t2p_l18312_7d20a91362_419 = value_419
                                            value_421 = local_t2p_l18281_d65c498f48_44
                                            value_422 = local_t2p_l18312_7d20a91362_419
                                            value_423 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_421, value_422, True)
                                            value_424 = local_t2p_l18312_7d20a91362_419
                                            value_425 = value_424
                                            value_426 = value_425
                                            raise _Break()
                                        except _Thrown as value_173:
                                            if value_173.type_key == "_exception_e18b50ad06c684":
                                                local_t2p_l18313_2e471e9129_426 = _Cell(value_173.value)
                                                value_428 = local_t2p_l18266_ffa4b1a002_16
                                                value_429 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_428, True)
                                                value_430 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                value_431 = local_t2p_l18275_720280bb67_25
                                                value_432 = _Cell(value_431)
                                                value_433 = local_t2p_l18313_2e471e9129_426._value if not local_t2p_l18313_2e471e9129_426._state else local_t2p_l18313_2e471e9129_426.get()
                                                value_434 = _Cell(value_433)
                                                value_435 = _Vector([value_432, value_434], 2)
                                                local_t2p_l18314_5062858465_435 = _Cell(value_435)
                                                value_437 = local_t2p_l18314_5062858465_435
                                                value_438 = value_437
                                                value_439 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_429, value_430, value_438, "handleThrow", True, True)
                                            else:
                                                raise
                                    except BaseException as value_173:
                                        value_172 = value_173
                                    if not isinstance(value_172, (_Exit, _Abort)):
                                        try:
                                            with _Unwinding(state, value_172):
                                                pass
                                        except BaseException as value_173:
                                            value_172 = value_173
                                    if value_172 is not None:
                                        raise value_172
                                except _Thrown as value_171:
                                    if value_171.type_key == "_exception_02380c2fcd5743":
                                        local_t2p_l18315_77fa3ac80e_439 = _Cell(value_171.value)
                                        raise _Continue()
                                    else:
                                        raise
                            except BaseException as value_171:
                                value_170 = value_171
                            if not isinstance(value_170, (_Exit, _Abort)):
                                try:
                                    with _Unwinding(state, value_170):
                                        pass
                                except BaseException as value_171:
                                    value_170 = value_171
                            if value_170 is not None:
                                raise value_170
                        value_169()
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
            except _Thrown as value_161:
                if value_161.type_key == "_exception_27c57838fc2586":
                    local_t2p_l18316_312723ecf2_440 = _Cell(value_161.value)
                else:
                    raise
        except BaseException as value_161:
            value_160 = value_161
        if not isinstance(value_160, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_160):
                    pass
            except BaseException as value_161:
                value_160 = value_161
        if value_160 is not None:
            raise value_160
        value_442 = local_t2p_l18276_b85d2c1d34_26._value if not local_t2p_l18276_b85d2c1d34_26._state else local_t2p_l18276_b85d2c1d34_26.get()
        local_t2p_l18317_643cee80fd_442 = value_442
        value_444 = local_t2p_l18317_643cee80fd_442
        value_445 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_444, True)
        if value_445:
            value_447 = local_t2p_l18275_720280bb67_25
            local_t2p_l18318_a3c7d2fe2f_447 = value_447
            value_449 = "shellSuspendCounter"
            value_450 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_449,))
            local_t2p_l18319_d030a97e14_450 = value_450
            value_452 = local_t2p_l18318_a3c7d2fe2f_447
            value_453 = local_t2p_l18319_d030a97e14_450
            value_454 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_452, value_453, True)
            value_455 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsToNumeric_156369____e775d3e885(state, value_454, True)
            local_t2p_l18320_251a49430b_455 = value_455
            value_457 = local_t2p_l18320_251a49430b_455
            value_458 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumericStep_157564____6ce8b6abcb(state, value_457, 1.0, True)
            local_t2p_l18321_6b85a31677_458 = value_458
            value_460 = local_t2p_l18318_a3c7d2fe2f_447
            value_461 = local_t2p_l18319_d030a97e14_450
            value_462 = local_t2p_l18321_6b85a31677_458
            value_463 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_460, value_461, value_462, True, True)
            value_464 = local_t2p_l18320_251a49430b_455
            value_465 = value_464
            value_446 = value_465
        else:
            value_466 = local_t2p_l18317_643cee80fd_442
            value_446 = value_466
        value_467 = value_446
        value_468 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        local_t2p_l18322_3ba936c31f_468 = value_468
        value_470 = local_t2p_l18252_10982a5227_2
        value_471 = local_t2p_l18322_3ba936c31f_468
        value_472 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_470, value_471, True)
        value_473 = local_t2p_l18322_3ba936c31f_468
        value_474 = value_473
        value_475 = value_474
        local_t2p_l18323_8651e8f277_475 = value_475
        value_477 = local_t2p_l18253_42b54aa629_3
        value_478 = local_t2p_l18323_8651e8f277_475
        value_479 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_477, value_478, True)
        value_480 = local_t2p_l18323_8651e8f277_475
        value_481 = value_480
        value_482 = value_481
        value_483 = local_t2p_l18278_49ae888526_29
        value_484 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_483, True)
        local_t2p_l18324_35cdbb3a01_484 = value_484
        value_486 = local_t2p_l18255_4cb98e5787_5
        value_487 = local_t2p_l18324_35cdbb3a01_484
        value_488 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_486, value_487, True)
        value_489 = local_t2p_l18324_35cdbb3a01_484
        value_490 = value_489
        value_491 = value_490
        value_492 = local_t2p_l18250_9beb79ca45_0
        value_493 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_492, True)
        local_t2p_l18325_6308701f44_493 = value_493
        value_495 = "H"
        value_496 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_495,))
        local_t2p_l18326_fdae3ba1d8_496 = value_496
        value_498 = local_t2p_l18279_2534d18e1c_34
        value_499 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_498, True)
        local_t2p_l18327_7e06926a82_499 = value_499
        value_501 = local_t2p_l18325_6308701f44_493
        value_502 = local_t2p_l18326_fdae3ba1d8_496
        value_503 = local_t2p_l18327_7e06926a82_499
        value_504 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_501, value_502, value_503, True, True)
        value_505 = local_t2p_l18327_7e06926a82_499
        value_506 = value_505
        value_507 = value_506
        value_508 = local_t2p_l18250_9beb79ca45_0
        value_509 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_508, True)
        local_t2p_l18328_9bb526223d_509 = value_509
        value_511 = "A"
        value_512 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_511,))
        local_t2p_l18329_c9a1620e58_512 = value_512
        value_514 = local_t2p_l18280_0e32a27377_39
        value_515 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_514, True)
        local_t2p_l18330_a05983dd12_515 = value_515
        value_517 = local_t2p_l18328_9bb526223d_509
        value_518 = local_t2p_l18329_c9a1620e58_512
        value_519 = local_t2p_l18330_a05983dd12_515
        value_520 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_517, value_518, value_519, True, True)
        value_521 = local_t2p_l18330_a05983dd12_515
        value_522 = value_521
        value_523 = value_522
        value_524 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        value_525 = local_t2p_l18257_fc73f7c55c_7
        value_526 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_525, True)
        value_527 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_524, value_526, True)
        value_528 = value_527
        value_529 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_528,))
        local_t2p_l18331_44b2cbf2cd_529 = value_529
        value_531 = local_t2p_l18331_44b2cbf2cd_529
        value_532 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_531, True)
        if value_532:
            value_534 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
            local_t2p_l18332_5a2cf44282_534 = value_534
            value_536 = local_t2p_l18256_26a497218f_6
            value_537 = local_t2p_l18332_5a2cf44282_534
            value_538 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_536, value_537, True)
            value_539 = local_t2p_l18332_5a2cf44282_534
            value_540 = value_539
            value_541 = value_540
            value_542 = 0.0
            value_543 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_542,))
            local_t2p_l18333_09a3cd160c_543 = value_543
            value_545 = local_t2p_l18258_1e3dd2dfb7_8
            value_546 = local_t2p_l18333_09a3cd160c_543
            value_547 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_545, value_546, True)
            value_548 = local_t2p_l18333_09a3cd160c_543
            value_549 = value_548
            value_550 = value_549
            value_551 = local_t2p_l18251_06da3b34df_1
            value_552 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_551, True)
            value_553 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_554 = _Vector([], 0)
            local_t2p_l18334_08eeee5b82_554 = _Cell(value_554)
            value_556 = local_t2p_l18334_08eeee5b82_554
            value_557 = value_556
            value_558 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_552, value_553, value_557, "finishQueueingConcurrentUpdates", True, True)
            value_559 = value_558
            value_533 = value_559
        else:
            value_560 = local_t2p_l18331_44b2cbf2cd_529
            value_533 = value_560
        value_561 = value_533
        value_562 = local_t2p_l18281_d65c498f48_44
        value_563 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_562, True)
        raise _Return(value_563)
        value_564 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_564)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_dom_client_mjs_t2p_fn_322949_157c4fcc1b = False
def fn_chunk_react_dom_client_mjs_t2p_fn_322949_157c4fcc1b(state, local_t2p_l19010_f861997656_0, local_t2p_l19011_a1eb9992eb_1, local_t2p_l19012_258583858e_2, local_t2p_l19013_f45f70d2e4_3, local_t2p_l19014_3338e9e004_4, local_t2p_l19015_5aaeb78a64_5, local_t2p_l19016_29ca53a5a0_6, local_t2p_l19017_ae8af3eb54_7, _by_value=False):
    "Generated function: fn_chunk_react_dom_client_mjs_t2p_fn_322949_157c4fcc1b"
    if not _by_value:
        local_t2p_l19010_f861997656_0 = local_t2p_l19010_f861997656_0._value if not local_t2p_l19010_f861997656_0._state else local_t2p_l19010_f861997656_0.get()
        local_t2p_l19011_a1eb9992eb_1 = local_t2p_l19011_a1eb9992eb_1._value if not local_t2p_l19011_a1eb9992eb_1._state else local_t2p_l19011_a1eb9992eb_1.get()
        local_t2p_l19012_258583858e_2 = local_t2p_l19012_258583858e_2._value if not local_t2p_l19012_258583858e_2._state else local_t2p_l19012_258583858e_2.get()
        local_t2p_l19013_f45f70d2e4_3 = local_t2p_l19013_f45f70d2e4_3._value if not local_t2p_l19013_f45f70d2e4_3._state else local_t2p_l19013_f45f70d2e4_3.get()
    global _linked_fn_chunk_react_dom_client_mjs_t2p_fn_322949_157c4fcc1b, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_chunk_react_dom_client_mjs_t2p_fn_322949_157c4fcc1b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_chunk_react_dom_client_mjs_t2p_fn_322949_157c4fcc1b = True
    try:
        value_9 = 3.0
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_9,))
        value_11 = local_t2p_l19011_a1eb9992eb_1
        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_11, True)
        value_13 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_10, value_12, True)
        value_14 = value_13
        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_14,))
        local_t2p_l19018_0a1de5d521_15 = value_15
        value_17 = local_t2p_l19018_0a1de5d521_15
        value_18 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_17, True)
        if value_18:
            value_20 = 0.0
            value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_20,))
            local_t2p_l19019_353dcdb34b_21 = value_21
            value_23 = local_t2p_l19011_a1eb9992eb_1
            value_24 = local_t2p_l19019_353dcdb34b_21
            value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_23, value_24, True)
            value_26 = local_t2p_l19019_353dcdb34b_21
            value_27 = value_26
            value_28 = value_27
            value_29 = local_t2p_l19010_f861997656_0
            value_30 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_29, True)
            value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_32 = local_t2p_l19013_f45f70d2e4_3
            value_33 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_32, True)
            value_34 = _Cell(value_33)
            value_35 = local_t2p_l19012_258583858e_2
            value_36 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_35, True)
            value_37 = _Cell(value_36)
            value_38 = _Vector([value_34, value_37], 2)
            local_t2p_l19020_8eb606722a_38 = _Cell(value_38)
            value_40 = local_t2p_l19020_8eb606722a_38
            value_41 = value_40
            value_42 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_30, value_31, value_41, "commitAfterMutationEffectsOnFiber", True, True)
            value_43 = 4.0
            value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_43,))
            local_t2p_l19021_ff33462450_44 = value_44
            value_46 = local_t2p_l19011_a1eb9992eb_1
            value_47 = local_t2p_l19021_ff33462450_44
            value_48 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_46, value_47, True)
            value_49 = local_t2p_l19021_ff33462450_44
            value_50 = value_49
            value_51 = value_50
            value_52 = value_51
            value_19 = value_52
        else:
            value_53 = local_t2p_l19018_0a1de5d521_15
            value_19 = value_53
        value_54 = value_19
        value_55 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_55
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_dom_client_mjs_t2p_fn_330864_7231986e61 = False
def fn_chunk_react_dom_client_mjs_t2p_fn_330864_7231986e61(state, local_t2p_l19525_31904ff797_0, local_t2p_l19526_98b5305735_1, local_t2p_l19527_fc5b4420a5_2, local_t2p_l19528_b77421a4b0_3, local_t2p_l19529_3102e488a6_4, local_t2p_l19530_97e235e3f8_5, local_t2p_l19531_c14b6337ed_6, local_t2p_l19532_81f2b19959_7, local_t2p_l19533_a0d2251ef8_8, local_t2p_l19534_25537d3111_9, local_t2p_l19535_3da3791718_10, local_t2p_l19536_caa4cd236c_11, _by_value=False):
    "Generated function: fn_chunk_react_dom_client_mjs_t2p_fn_330864_7231986e61"
    if not _by_value:
        local_t2p_l19525_31904ff797_0 = local_t2p_l19525_31904ff797_0._value if not local_t2p_l19525_31904ff797_0._state else local_t2p_l19525_31904ff797_0.get()
        local_t2p_l19526_98b5305735_1 = local_t2p_l19526_98b5305735_1._value if not local_t2p_l19526_98b5305735_1._state else local_t2p_l19526_98b5305735_1.get()
        local_t2p_l19527_fc5b4420a5_2 = local_t2p_l19527_fc5b4420a5_2._value if not local_t2p_l19527_fc5b4420a5_2._state else local_t2p_l19527_fc5b4420a5_2.get()
        local_t2p_l19528_b77421a4b0_3 = local_t2p_l19528_b77421a4b0_3._value if not local_t2p_l19528_b77421a4b0_3._state else local_t2p_l19528_b77421a4b0_3.get()
        local_t2p_l19529_3102e488a6_4 = local_t2p_l19529_3102e488a6_4._value if not local_t2p_l19529_3102e488a6_4._state else local_t2p_l19529_3102e488a6_4.get()
        local_t2p_l19536_caa4cd236c_11 = local_t2p_l19536_caa4cd236c_11._value if not local_t2p_l19536_caa4cd236c_11._state else local_t2p_l19536_caa4cd236c_11.get()
    global _linked_fn_chunk_react_dom_client_mjs_t2p_fn_330864_7231986e61, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_chunk_react_dom_client_mjs_t2p_fn_330864_7231986e61:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_chunk_react_dom_client_mjs_t2p_fn_330864_7231986e61 = True
    try:
        value_13 = local_t2p_l19526_98b5305735_1
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_13, True)
        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_16 = local_t2p_l19536_caa4cd236c_11
        value_17 = _Cell(value_16)
        value_18 = local_t2p_l19535_3da3791718_10._value if not local_t2p_l19535_3da3791718_10._state else local_t2p_l19535_3da3791718_10.get()
        value_19 = _Cell(value_18)
        value_20 = _Vector([value_17, value_19], 2)
        local_t2p_l19537_3e7f1ada69_20 = _Cell(value_20)
        value_22 = local_t2p_l19537_3e7f1ada69_20
        value_23 = value_22
        value_24 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_14, value_15, value_23, "createCapturedValueAtFiber", True, True)
        local_t2p_l19538_3e37c0f8eb_24 = value_24
        value_26 = local_t2p_l19538_3e37c0f8eb_24
        local_t2p_l19535_3da3791718_10._value = value_26
        local_t2p_l19535_3da3791718_10._state = 0
        value_27 = local_t2p_l19538_3e37c0f8eb_24
        value_28 = value_27
        value_29 = value_28
        value_30 = local_t2p_l19528_b77421a4b0_3
        value_31 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_30, True)
        value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_33 = local_t2p_l19534_25537d3111_9._value if not local_t2p_l19534_25537d3111_9._state else local_t2p_l19534_25537d3111_9.get()
        value_34 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_33, "stateNode", True)
        value_35 = _Cell(value_34)
        value_36 = local_t2p_l19535_3da3791718_10._value if not local_t2p_l19535_3da3791718_10._state else local_t2p_l19535_3da3791718_10.get()
        value_37 = _Cell(value_36)
        value_38 = 2.0
        value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_38,))
        value_40 = _Cell(value_39)
        value_41 = _Vector([value_35, value_37, value_40], 3)
        local_t2p_l19539_c7b0643054_41 = _Cell(value_41)
        value_43 = local_t2p_l19539_c7b0643054_41
        value_44 = value_43
        value_45 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_31, value_32, value_44, "createRootErrorUpdate", True, True)
        local_t2p_l19540_b351e3b198_45 = value_45
        value_47 = local_t2p_l19540_b351e3b198_45
        local_t2p_l19535_3da3791718_10._value = value_47
        local_t2p_l19535_3da3791718_10._state = 0
        value_48 = local_t2p_l19540_b351e3b198_45
        value_49 = value_48
        value_50 = value_49
        value_51 = local_t2p_l19527_fc5b4420a5_2
        value_52 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_51, True)
        value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_54 = local_t2p_l19534_25537d3111_9._value if not local_t2p_l19534_25537d3111_9._state else local_t2p_l19534_25537d3111_9.get()
        value_55 = _Cell(value_54)
        value_56 = local_t2p_l19535_3da3791718_10._value if not local_t2p_l19535_3da3791718_10._state else local_t2p_l19535_3da3791718_10.get()
        value_57 = _Cell(value_56)
        value_58 = 2.0
        value_59 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_58,))
        value_60 = _Cell(value_59)
        value_61 = _Vector([value_55, value_57, value_60], 3)
        local_t2p_l19541_4d8912f546_61 = _Cell(value_61)
        value_63 = local_t2p_l19541_4d8912f546_61
        value_64 = value_63
        value_65 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_52, value_53, value_64, "enqueueUpdate", True, True)
        local_t2p_l19542_e65657dadf_65 = value_65
        value_67 = local_t2p_l19542_e65657dadf_65
        local_t2p_l19534_25537d3111_9._value = value_67
        local_t2p_l19534_25537d3111_9._state = 0
        value_68 = local_t2p_l19542_e65657dadf_65
        value_69 = value_68
        value_70 = value_69
        value_71 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        value_72 = local_t2p_l19534_25537d3111_9._value if not local_t2p_l19534_25537d3111_9._state else local_t2p_l19534_25537d3111_9.get()
        value_73 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_71, value_72, True)
        value_74 = not (value_73)
        value_75 = value_74
        value_76 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_75,))
        local_t2p_l19543_1db09a602f_76 = value_76
        value_78 = local_t2p_l19543_1db09a602f_76
        value_79 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_78, True)
        if value_79:
            value_81 = local_t2p_l19525_31904ff797_0
            value_82 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_81, True)
            value_83 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_84 = local_t2p_l19534_25537d3111_9._value if not local_t2p_l19534_25537d3111_9._state else local_t2p_l19534_25537d3111_9.get()
            value_85 = _Cell(value_84)
            value_86 = 2.0
            value_87 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_86,))
            value_88 = _Cell(value_87)
            value_89 = _Vector([value_85, value_88], 2)
            local_t2p_l19544_c81bf3c68c_89 = _Cell(value_89)
            value_91 = local_t2p_l19544_c81bf3c68c_89
            value_92 = value_91
            value_93 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_82, value_83, value_92, "markRootUpdated$1", True, True)
            value_94 = local_t2p_l19529_3102e488a6_4
            value_95 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_94, True)
            value_96 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_97 = local_t2p_l19534_25537d3111_9._value if not local_t2p_l19534_25537d3111_9._state else local_t2p_l19534_25537d3111_9.get()
            value_98 = _Cell(value_97)
            value_99 = _Vector([value_98], 1)
            local_t2p_l19545_3139c357c3_99 = _Cell(value_99)
            value_101 = local_t2p_l19545_3139c357c3_99
            value_102 = value_101
            value_103 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_95, value_96, value_102, "ensureRootIsScheduled", True, True)
            value_104 = value_103
            value_80 = value_104
        else:
            value_105 = local_t2p_l19543_1db09a602f_76
            value_80 = value_105
        value_106 = value_80
        value_107 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_107
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_dom_client_mjs_t2p_fn_333909_695f02c578 = False
def fn_chunk_react_dom_client_mjs_t2p_fn_333909_695f02c578(state, local_t2p_l19762_3a77d4a3b5_0, local_t2p_l19763_29812d6449_1, local_t2p_l19764_b50b9dea7f_2, local_t2p_l19765_5c43740f49_3, local_t2p_l19766_55a66357fd_4, local_t2p_l19767_b708283095_5, local_t2p_l19768_55202b5025_6, local_t2p_l19769_c1e07d77e0_7, _by_value=False):
    "Generated function: fn_chunk_react_dom_client_mjs_t2p_fn_333909_695f02c578"
    if not _by_value:
        local_t2p_l19762_3a77d4a3b5_0 = local_t2p_l19762_3a77d4a3b5_0._value if not local_t2p_l19762_3a77d4a3b5_0._state else local_t2p_l19762_3a77d4a3b5_0.get()
        local_t2p_l19763_29812d6449_1 = local_t2p_l19763_29812d6449_1._value if not local_t2p_l19763_29812d6449_1._state else local_t2p_l19763_29812d6449_1.get()
        local_t2p_l19768_55202b5025_6 = local_t2p_l19768_55202b5025_6._value if not local_t2p_l19768_55202b5025_6._state else local_t2p_l19768_55202b5025_6.get()
        local_t2p_l19769_c1e07d77e0_7 = local_t2p_l19769_c1e07d77e0_7._value if not local_t2p_l19769_c1e07d77e0_7._state else local_t2p_l19769_c1e07d77e0_7.get()
    global _linked_fn_chunk_react_dom_client_mjs_t2p_fn_333909_695f02c578, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_cffcc7664ef6, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_chunk_react_dom_client_mjs_t2p_fn_333909_695f02c578:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from harness._translated.units.apps.web.bootstrap.chunk_react_dom_client_9b75e67564 import types as unit_cffcc7664ef6
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_chunk_react_dom_client_mjs_t2p_fn_333909_695f02c578 = True
    try:
        value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "retryLane", True, True)
        local_t2p_l19770_fef3f89586_9 = value_9
        value_11 = local_t2p_l19770_fef3f89586_9
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_11, value_12, True)
        value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "retryCache", True, True)
        local_t2p_l19771_56a8d04023_14 = value_14
        value_16 = local_t2p_l19771_56a8d04023_14
        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_18 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_16, value_17, True)
        value_19 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "suspenseState", True, True)
        local_t2p_l19772_1621d4d915_19 = value_19
        value_21 = local_t2p_l19772_1621d4d915_19
        value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_23 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_21, value_22, True)
        value_24 = local_t2p_l19770_fef3f89586_9
        value_25 = 0.0
        value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_25,))
        value_27 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_24, value_26, True)
        value_28 = local_t2p_l19768_55202b5025_6
        value_29 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_28, "tag", True)
        local_t2p_l19773_dc65c62a4d_29 = value_29
        local_t2p_l19774_2e04f54243_30 = 5
        value_32 = None
        try:
            try:
                value_34 = local_t2p_l19774_2e04f54243_30
                value_35 = value_34 == 5
                value_36 = value_35
                if value_35:
                    value_37 = local_t2p_l19773_dc65c62a4d_29
                    value_38 = 31.0
                    value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_38,))
                    value_40 = _storage._equal_e18b50ad06c684(value_37, value_39)
                    value_36 = value_40
                if value_36:
                    def value_41():
                        nonlocal local_t2p_l19762_3a77d4a3b5_0, local_t2p_l19763_29812d6449_1, local_t2p_l19768_55202b5025_6, local_t2p_l19769_c1e07d77e0_7, local_t2p_l19774_2e04f54243_30
                        local_t2p_l19774_2e04f54243_30 = 0
                    value_41()
                else:
                    pass
                value_42 = local_t2p_l19774_2e04f54243_30
                value_43 = value_42 == 5
                value_44 = value_43
                if value_43:
                    value_45 = local_t2p_l19773_dc65c62a4d_29
                    value_46 = 13.0
                    value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_46,))
                    value_48 = _storage._equal_e18b50ad06c684(value_45, value_47)
                    value_44 = value_48
                if value_44:
                    def value_49():
                        nonlocal local_t2p_l19762_3a77d4a3b5_0, local_t2p_l19763_29812d6449_1, local_t2p_l19768_55202b5025_6, local_t2p_l19769_c1e07d77e0_7, local_t2p_l19774_2e04f54243_30
                        local_t2p_l19774_2e04f54243_30 = 1
                    value_49()
                else:
                    pass
                value_50 = local_t2p_l19774_2e04f54243_30
                value_51 = value_50 == 5
                value_52 = value_51
                if value_51:
                    value_53 = local_t2p_l19773_dc65c62a4d_29
                    value_54 = 19.0
                    value_55 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_54,))
                    value_56 = _storage._equal_e18b50ad06c684(value_53, value_55)
                    value_52 = value_56
                if value_52:
                    def value_57():
                        nonlocal local_t2p_l19762_3a77d4a3b5_0, local_t2p_l19763_29812d6449_1, local_t2p_l19768_55202b5025_6, local_t2p_l19769_c1e07d77e0_7, local_t2p_l19774_2e04f54243_30
                        local_t2p_l19774_2e04f54243_30 = 2
                    value_57()
                else:
                    pass
                value_58 = local_t2p_l19774_2e04f54243_30
                value_59 = value_58 == 5
                value_60 = value_59
                if value_59:
                    value_61 = local_t2p_l19773_dc65c62a4d_29
                    value_62 = 22.0
                    value_63 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_62,))
                    value_64 = _storage._equal_e18b50ad06c684(value_61, value_63)
                    value_60 = value_64
                if value_60:
                    def value_65():
                        nonlocal local_t2p_l19762_3a77d4a3b5_0, local_t2p_l19763_29812d6449_1, local_t2p_l19768_55202b5025_6, local_t2p_l19769_c1e07d77e0_7, local_t2p_l19774_2e04f54243_30
                        local_t2p_l19774_2e04f54243_30 = 3
                    value_65()
                else:
                    pass
                value_66 = local_t2p_l19774_2e04f54243_30
                value_67 = value_66 == 5
                if value_67:
                    def value_68():
                        nonlocal local_t2p_l19762_3a77d4a3b5_0, local_t2p_l19763_29812d6449_1, local_t2p_l19768_55202b5025_6, local_t2p_l19769_c1e07d77e0_7, local_t2p_l19774_2e04f54243_30
                        local_t2p_l19774_2e04f54243_30 = 4
                    value_68()
                else:
                    pass
                value_69 = local_t2p_l19774_2e04f54243_30
                value_70 = value_69 <= 0
                if value_70:
                    pass
                else:
                    pass
                value_71 = local_t2p_l19774_2e04f54243_30
                value_72 = value_71 <= 1
                if value_72:
                    def value_73():
                        nonlocal local_t2p_l19762_3a77d4a3b5_0, local_t2p_l19763_29812d6449_1, local_t2p_l19768_55202b5025_6, local_t2p_l19769_c1e07d77e0_7, local_t2p_l19774_2e04f54243_30
                        value_74 = local_t2p_l19771_56a8d04023_14
                        value_75 = local_t2p_l19768_55202b5025_6
                        value_76 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_75, "stateNode", True)
                        value_77 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_74, value_76, True)
                        value_78 = local_t2p_l19772_1621d4d915_19
                        value_79 = local_t2p_l19768_55202b5025_6
                        value_80 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_79, "memoizedState", True)
                        value_81 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_78, value_80, True)
                        value_82 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                        value_83 = local_t2p_l19772_1621d4d915_19
                        value_84 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_83, True)
                        value_85 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_82, value_84, True)
                        value_86 = not (value_85)
                        value_87 = value_86
                        value_88 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_87,))
                        local_t2p_l19775_6a460dc067_88 = value_88
                        value_90 = local_t2p_l19775_6a460dc067_88
                        value_91 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_90, True)
                        if value_91:
                            value_93 = local_t2p_l19772_1621d4d915_19
                            value_94 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_93, True)
                            value_95 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_94, "retryLane", True)
                            local_t2p_l19776_ceb86eb617_95 = value_95
                            value_97 = local_t2p_l19770_fef3f89586_9
                            value_98 = local_t2p_l19776_ceb86eb617_95
                            value_99 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_97, value_98, True)
                            value_100 = local_t2p_l19776_ceb86eb617_95
                            value_101 = value_100
                            value_102 = value_101
                            value_92 = value_102
                        else:
                            value_103 = local_t2p_l19775_6a460dc067_88
                            value_92 = value_103
                        value_104 = value_92
                        value_105 = unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_switch_br_277a27a95d._empty_0
                        raise _Thrown("_exception_f9a97a500c81c9", value_105, True)
                    value_73()
                else:
                    pass
                value_106 = local_t2p_l19774_2e04f54243_30
                value_107 = value_106 <= 2
                if value_107:
                    def value_108():
                        nonlocal local_t2p_l19762_3a77d4a3b5_0, local_t2p_l19763_29812d6449_1, local_t2p_l19768_55202b5025_6, local_t2p_l19769_c1e07d77e0_7, local_t2p_l19774_2e04f54243_30
                        value_109 = local_t2p_l19768_55202b5025_6
                        value_110 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_109, "stateNode", True)
                        local_t2p_l19777_0a7c4dfa94_110 = value_110
                        value_112 = local_t2p_l19771_56a8d04023_14
                        value_113 = local_t2p_l19777_0a7c4dfa94_110
                        value_114 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_112, value_113, True)
                        value_115 = local_t2p_l19777_0a7c4dfa94_110
                        value_116 = value_115
                        value_117 = value_116
                        value_118 = unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_switch_br_277a27a95d._empty_0
                        raise _Thrown("_exception_f9a97a500c81c9", value_118, True)
                    value_108()
                else:
                    pass
                value_119 = local_t2p_l19774_2e04f54243_30
                value_120 = value_119 <= 3
                if value_120:
                    def value_121():
                        nonlocal local_t2p_l19762_3a77d4a3b5_0, local_t2p_l19763_29812d6449_1, local_t2p_l19768_55202b5025_6, local_t2p_l19769_c1e07d77e0_7, local_t2p_l19774_2e04f54243_30
                        value_122 = local_t2p_l19768_55202b5025_6
                        value_123 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_122, "stateNode", True)
                        value_124 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_123, "_retryCache", True)
                        local_t2p_l19778_a785abbba0_124 = value_124
                        value_126 = local_t2p_l19771_56a8d04023_14
                        value_127 = local_t2p_l19778_a785abbba0_124
                        value_128 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_126, value_127, True)
                        value_129 = local_t2p_l19778_a785abbba0_124
                        value_130 = value_129
                        value_131 = value_130
                        value_132 = unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_switch_br_277a27a95d._empty_0
                        raise _Thrown("_exception_f9a97a500c81c9", value_132, True)
                    value_121()
                else:
                    pass
                value_133 = local_t2p_l19774_2e04f54243_30
                value_134 = value_133 <= 4
                if value_134:
                    def value_135():
                        nonlocal local_t2p_l19762_3a77d4a3b5_0, local_t2p_l19763_29812d6449_1, local_t2p_l19768_55202b5025_6, local_t2p_l19769_c1e07d77e0_7, local_t2p_l19774_2e04f54243_30
                        value_136 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Error", True, True)
                        value_137 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        value_138 = local_t2p_l19762_3a77d4a3b5_0
                        value_139 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_138, True)
                        value_140 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        value_141 = 314.0
                        value_142 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_141,))
                        value_143 = _Cell(value_142)
                        value_144 = _Vector([value_143], 1)
                        local_t2p_l19779_a046691ba1_144 = _Cell(value_144)
                        value_146 = local_t2p_l19779_a046691ba1_144
                        value_147 = value_146
                        value_148 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_139, value_140, value_147, "formatProdErrorMessage", True, True)
                        value_149 = _Cell(value_148)
                        value_150 = _Vector([value_149], 1)
                        local_t2p_l19780_21f000a5a4_150 = _Cell(value_150)
                        value_152 = local_t2p_l19780_21f000a5a4_150
                        value_153 = value_152
                        value_154 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_136, value_137, value_153, "Error", True, True)
                        raise _Thrown("_exception_e18b50ad06c684", value_154, True)
                    value_135()
                else:
                    pass
            except _Thrown as value_33:
                if value_33.type_key == "_exception_f9a97a500c81c9":
                    local_t2p_l19781_8ca5a121ef_154 = _Cell(value_33.value)
                else:
                    raise
        except BaseException as value_33:
            value_32 = value_33
        if not isinstance(value_32, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_32):
                    pass
            except BaseException as value_33:
                value_32 = value_33
        if value_32 is not None:
            raise value_32
        value_156 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        value_157 = local_t2p_l19771_56a8d04023_14
        value_158 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_157, True)
        value_159 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_156, value_158, True)
        value_160 = not (value_159)
        value_161 = value_160
        value_162 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_161,))
        local_t2p_l19782_00e87f8aef_162 = value_162
        value_164 = local_t2p_l19782_00e87f8aef_162
        value_165 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_164, True)
        if value_165:
            value_167 = local_t2p_l19771_56a8d04023_14
            value_168 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_167, True)
            local_t2p_l19783_97181f9347_168 = value_168
            value_170 = local_t2p_l19783_97181f9347_168
            value_171 = "delete"
            value_172 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_171,))
            value_173 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_170, value_172, True)
            local_t2p_l19784_d97a448694_173 = value_173
            value_175 = local_t2p_l19783_97181f9347_168
            value_176 = local_t2p_l19784_d97a448694_173
            value_177 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_175, value_176, True)
            local_t2p_l19785_173a862603_177 = value_177
            value_179 = local_t2p_l19785_173a862603_177
            value_180 = local_t2p_l19783_97181f9347_168
            value_181 = local_t2p_l19784_d97a448694_173
            value_182 = local_t2p_l19769_c1e07d77e0_7
            value_183 = _Cell(value_182)
            value_184 = _Vector([value_183], 1)
            local_t2p_l19786_7ffb36f675_184 = _Cell(value_184)
            value_186 = local_t2p_l19786_7ffb36f675_184
            value_187 = value_186
            value_188 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_179, value_180, value_181, value_187, True)
            value_189 = value_188
            value_166 = value_189
        else:
            value_190 = local_t2p_l19782_00e87f8aef_162
            value_166 = value_190
        value_191 = value_166
        value_192 = local_t2p_l19763_29812d6449_1
        value_193 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_192, True)
        value_194 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_195 = local_t2p_l19768_55202b5025_6
        value_196 = _Cell(value_195)
        value_197 = local_t2p_l19770_fef3f89586_9
        value_198 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_197, True)
        value_199 = _Cell(value_198)
        value_200 = _Vector([value_196, value_199], 2)
        local_t2p_l19787_dc5ee5068d_200 = _Cell(value_200)
        value_202 = local_t2p_l19787_dc5ee5068d_200
        value_203 = value_202
        value_204 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_193, value_194, value_203, "retryTimedOutBoundary", True, True)
        value_205 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_205)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_dom_client_mjs_t2p_call_3458_55c262557e = False
def fn_chunk_react_dom_client_mjs_t2p_call_3458_55c262557e(state, local_t2p_l20411_323095e278_0, local_t2p_l20412_1f8fd263d1_1, local_t2p_l20413_7895461d8c_2, local_t2p_l20414_a1e8b214f3_3, local_t2p_l20415_25b33d2d10_4, _by_value=False):
    "Generated function: fn_chunk_react_dom_client_mjs_t2p_call_3458_55c262557e"
    if not _by_value:
        local_t2p_l20411_323095e278_0 = local_t2p_l20411_323095e278_0._value if not local_t2p_l20411_323095e278_0._state else local_t2p_l20411_323095e278_0.get()
        local_t2p_l20412_1f8fd263d1_1 = local_t2p_l20412_1f8fd263d1_1._value if not local_t2p_l20412_1f8fd263d1_1._state else local_t2p_l20412_1f8fd263d1_1.get()
        local_t2p_l20413_7895461d8c_2 = local_t2p_l20413_7895461d8c_2._value if not local_t2p_l20413_7895461d8c_2._state else local_t2p_l20413_7895461d8c_2.get()
        local_t2p_l20414_a1e8b214f3_3 = local_t2p_l20414_a1e8b214f3_3._value if not local_t2p_l20414_a1e8b214f3_3._state else local_t2p_l20414_a1e8b214f3_3.get()
        local_t2p_l20415_25b33d2d10_4 = local_t2p_l20415_25b33d2d10_4._value if not local_t2p_l20415_25b33d2d10_4._state else local_t2p_l20415_25b33d2d10_4.get()
    global _linked_fn_chunk_react_dom_client_mjs_t2p_call_3458_55c262557e, unit_51fda80c043a, unit_b4b7c03c12ae
    if not _linked_fn_chunk_react_dom_client_mjs_t2p_call_3458_55c262557e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.apps.web.bootstrap.chunk_react_dom_client_9b75e67564.functions import part_7 as unit_b4b7c03c12ae
        _linked_fn_chunk_react_dom_client_mjs_t2p_call_3458_55c262557e = True
    try:
        value_6 = local_t2p_l20411_323095e278_0
        value_7 = local_t2p_l20415_25b33d2d10_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l20412_1f8fd263d1_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l20413_7895461d8c_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l20414_a1e8b214f3_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l20415_25b33d2d10_4
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 0.0, True)
        value_17 = local_t2p_l20415_25b33d2d10_4
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 1.0, True)
        value_19 = local_t2p_l20415_25b33d2d10_4
        value_20 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_19, 2.0, True)
        value_21 = unit_b4b7c03c12ae.fn_chunk_react_dom_client_mjs_t2p_fn_345839_4270fd32af(state, value_6, value_8, value_10, value_12, value_14, value_16, value_18, value_20, True)
        return value_21
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_dom_client_mjs_t2p_call_3575_2dff6e46b9 = False
def fn_chunk_react_dom_client_mjs_t2p_call_3575_2dff6e46b9(state, local_t2p_l21111_4c1efe5482_0, local_t2p_l21112_ccc9bb04d6_1, local_t2p_l21113_e3cd7c9da8_2, local_t2p_l21114_a31ec6b316_3, local_t2p_l21115_b2248788e3_4, local_t2p_l21116_e7d517830c_5, _by_value=False):
    "Generated function: fn_chunk_react_dom_client_mjs_t2p_call_3575_2dff6e46b9"
    if not _by_value:
        local_t2p_l21111_4c1efe5482_0 = local_t2p_l21111_4c1efe5482_0._value if not local_t2p_l21111_4c1efe5482_0._state else local_t2p_l21111_4c1efe5482_0.get()
        local_t2p_l21112_ccc9bb04d6_1 = local_t2p_l21112_ccc9bb04d6_1._value if not local_t2p_l21112_ccc9bb04d6_1._state else local_t2p_l21112_ccc9bb04d6_1.get()
        local_t2p_l21113_e3cd7c9da8_2 = local_t2p_l21113_e3cd7c9da8_2._value if not local_t2p_l21113_e3cd7c9da8_2._state else local_t2p_l21113_e3cd7c9da8_2.get()
        local_t2p_l21114_a31ec6b316_3 = local_t2p_l21114_a31ec6b316_3._value if not local_t2p_l21114_a31ec6b316_3._state else local_t2p_l21114_a31ec6b316_3.get()
        local_t2p_l21115_b2248788e3_4 = local_t2p_l21115_b2248788e3_4._value if not local_t2p_l21115_b2248788e3_4._state else local_t2p_l21115_b2248788e3_4.get()
        local_t2p_l21116_e7d517830c_5 = local_t2p_l21116_e7d517830c_5._value if not local_t2p_l21116_e7d517830c_5._state else local_t2p_l21116_e7d517830c_5.get()
    global _linked_fn_chunk_react_dom_client_mjs_t2p_call_3575_2dff6e46b9, unit_2a0dda80fa97, unit_51fda80c043a
    if not _linked_fn_chunk_react_dom_client_mjs_t2p_call_3575_2dff6e46b9:
        from harness._translated.units.apps.web.bootstrap.chunk_react_dom_client_9b75e67564.functions import part_a as unit_2a0dda80fa97
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_chunk_react_dom_client_mjs_t2p_call_3575_2dff6e46b9 = True
    try:
        value_7 = local_t2p_l21111_4c1efe5482_0
        value_8 = local_t2p_l21112_ccc9bb04d6_1
        value_9 = local_t2p_l21116_e7d517830c_5
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l21113_e3cd7c9da8_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l21114_a31ec6b316_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l21115_b2248788e3_4
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l21116_e7d517830c_5
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 0.0, True)
        value_19 = _Cell(value_18)
        value_20 = local_t2p_l21116_e7d517830c_5
        value_21 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_20, 1.0, True)
        value_22 = unit_2a0dda80fa97.fn_chunk_react_dom_client_mjs_t2p_fn_357531_e3b8ccc4a4(state, value_7, value_8, value_10, value_12, value_14, value_16, value_19, value_21, True)
        return value_22
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_dom_client_mjs_t2p_call_3800_834ca095ef = False
def fn_chunk_react_dom_client_mjs_t2p_call_3800_834ca095ef(state, local_t2p_l22108_a2dc676261_0, local_t2p_l22109_33ee96cf11_1, local_t2p_l22110_e3b1f3405f_2, local_t2p_l22111_0111c89919_3, _by_value=False):
    "Generated function: fn_chunk_react_dom_client_mjs_t2p_call_3800_834ca095ef"
    if not _by_value:
        local_t2p_l22108_a2dc676261_0 = local_t2p_l22108_a2dc676261_0._value if not local_t2p_l22108_a2dc676261_0._state else local_t2p_l22108_a2dc676261_0.get()
        local_t2p_l22109_33ee96cf11_1 = local_t2p_l22109_33ee96cf11_1._value if not local_t2p_l22109_33ee96cf11_1._state else local_t2p_l22109_33ee96cf11_1.get()
        local_t2p_l22110_e3b1f3405f_2 = local_t2p_l22110_e3b1f3405f_2._value if not local_t2p_l22110_e3b1f3405f_2._state else local_t2p_l22110_e3b1f3405f_2.get()
        local_t2p_l22111_0111c89919_3 = local_t2p_l22111_0111c89919_3._value if not local_t2p_l22111_0111c89919_3._state else local_t2p_l22111_0111c89919_3.get()
    global _linked_fn_chunk_react_dom_client_mjs_t2p_call_3800_834ca095ef, unit_24c2c3ce3f75, unit_51fda80c043a
    if not _linked_fn_chunk_react_dom_client_mjs_t2p_call_3800_834ca095ef:
        from harness._translated.units.apps.web.bootstrap.chunk_react_dom_client_9b75e67564.functions import part_3 as unit_24c2c3ce3f75
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_chunk_react_dom_client_mjs_t2p_call_3800_834ca095ef = True
    try:
        value_5 = local_t2p_l22111_0111c89919_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l22108_a2dc676261_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l22109_33ee96cf11_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l22110_e3b1f3405f_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l22111_0111c89919_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
        value_15 = local_t2p_l22111_0111c89919_3
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 1.0, True)
        value_17 = unit_24c2c3ce3f75.fn_chunk_react_dom_client_mjs_t2p_fn_380085_724cd1dcd6(state, value_6, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_dom_client_mjs_t2p_fn_385901_c630eafeb1 = False
def fn_chunk_react_dom_client_mjs_t2p_fn_385901_c630eafeb1(state, local_t2p_l22450_58173878cf_0, local_t2p_l22451_5e5e1058c7_1, local_t2p_l22452_c0572565aa_2, local_t2p_l22453_4afedf3686_3, local_t2p_l22454_6b85c9dcbe_4, local_t2p_l22455_addbfee967_5, local_t2p_l22456_bc837c5c09_6, _by_value=False):
    "Generated function: fn_chunk_react_dom_client_mjs_t2p_fn_385901_c630eafeb1"
    if not _by_value:
        local_t2p_l22454_6b85c9dcbe_4 = local_t2p_l22454_6b85c9dcbe_4._value if not local_t2p_l22454_6b85c9dcbe_4._state else local_t2p_l22454_6b85c9dcbe_4.get()
        local_t2p_l22455_addbfee967_5 = local_t2p_l22455_addbfee967_5._value if not local_t2p_l22455_addbfee967_5._state else local_t2p_l22455_addbfee967_5.get()
    global _linked_fn_chunk_react_dom_client_mjs_t2p_fn_385901_c630eafeb1, unit_232313f05355, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_chunk_react_dom_client_mjs_t2p_fn_385901_c630eafeb1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_chunk_react_dom_client_mjs_t2p_fn_385901_c630eafeb1 = True
    try:
        value_8 = local_t2p_l22456_bc837c5c09_6._value if not local_t2p_l22456_bc837c5c09_6._state else local_t2p_l22456_bc837c5c09_6.get()
        value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_8, "ownerDocument", True)
        value_10 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_9, "defaultView", True)
        local_t2p_l22457_ead8d7ae72_10 = value_10
        value_12 = local_t2p_l22457_ead8d7ae72_10
        local_t2p_l22456_bc837c5c09_6._value = value_12
        local_t2p_l22456_bc837c5c09_6._state = 0
        value_13 = local_t2p_l22457_ead8d7ae72_10
        value_14 = value_13
        value_15 = value_14
        value_16 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l22458_e355cccad8_16 = value_16
        value_18 = local_t2p_l22458_e355cccad8_16
        value_19 = local_t2p_l22454_6b85c9dcbe_4
        value_20 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_18, "rect", value_19, True)
        value_21 = local_t2p_l22458_e355cccad8_16
        value_22 = "absolute"
        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_22,))
        value_24 = local_t2p_l22455_addbfee967_5
        value_25 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_24, "position", True)
        value_26 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_23, value_25, True)
        value_27 = value_26
        value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_27,))
        local_t2p_l22459_923287db3b_28 = value_28
        value_30 = local_t2p_l22459_923287db3b_28
        value_31 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_30, True)
        if value_31:
            value_33 = local_t2p_l22459_923287db3b_28
            value_32 = value_33
        else:
            value_34 = "fixed"
            value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_34,))
            value_36 = local_t2p_l22455_addbfee967_5
            value_37 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_36, "position", True)
            value_38 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_35, value_37, True)
            value_39 = value_38
            value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_39,))
            value_32 = value_40
        value_41 = value_32
        value_42 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_21, "abs", value_41, True)
        value_43 = local_t2p_l22458_e355cccad8_16
        value_44 = "none"
        value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_44,))
        value_46 = local_t2p_l22455_addbfee967_5
        value_47 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_46, "clipPath", True)
        value_48 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_45, value_47, True)
        value_49 = not (value_48)
        value_50 = value_49
        value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_50,))
        local_t2p_l22460_1e94084a83_51 = _Cell(value_51)
        while True:
            value_53 = True
            if not value_53:
                break
            try:
                value_54 = local_t2p_l22460_1e94084a83_51._value if not local_t2p_l22460_1e94084a83_51._state else local_t2p_l22460_1e94084a83_51.get()
                value_55 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_54, True)
                value_56 = not (value_55)
                if value_56:
                    value_57 = "visible"
                    value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_57,))
                    value_59 = local_t2p_l22455_addbfee967_5
                    value_60 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_59, "overflow", True)
                    value_61 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_58, value_60, True)
                    value_62 = not (value_61)
                    value_63 = value_62
                    value_64 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_63,))
                    local_t2p_l22460_1e94084a83_51._value = value_64
                    local_t2p_l22460_1e94084a83_51._state = 0
                else:
                    raise _Break()
                value_65 = local_t2p_l22460_1e94084a83_51._value if not local_t2p_l22460_1e94084a83_51._state else local_t2p_l22460_1e94084a83_51.get()
                value_66 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_65, True)
                value_67 = not (value_66)
                if value_67:
                    value_68 = "none"
                    value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_68,))
                    value_70 = local_t2p_l22455_addbfee967_5
                    value_71 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_70, "filter", True)
                    value_72 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_69, value_71, True)
                    value_73 = not (value_72)
                    value_74 = value_73
                    value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_74,))
                    local_t2p_l22460_1e94084a83_51._value = value_75
                    local_t2p_l22460_1e94084a83_51._state = 0
                else:
                    raise _Break()
                value_76 = local_t2p_l22460_1e94084a83_51._value if not local_t2p_l22460_1e94084a83_51._state else local_t2p_l22460_1e94084a83_51.get()
                value_77 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_76, True)
                value_78 = not (value_77)
                if value_78:
                    value_79 = "none"
                    value_80 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_79,))
                    value_81 = local_t2p_l22455_addbfee967_5
                    value_82 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_81, "mask", True)
                    value_83 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_80, value_82, True)
                    value_84 = not (value_83)
                    value_85 = value_84
                    value_86 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_85,))
                    local_t2p_l22460_1e94084a83_51._value = value_86
                    local_t2p_l22460_1e94084a83_51._state = 0
                else:
                    raise _Break()
                value_87 = local_t2p_l22460_1e94084a83_51._value if not local_t2p_l22460_1e94084a83_51._state else local_t2p_l22460_1e94084a83_51.get()
                value_88 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_87, True)
                value_89 = not (value_88)
                if value_89:
                    value_90 = "none"
                    value_91 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_90,))
                    value_92 = local_t2p_l22455_addbfee967_5
                    value_93 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_92, "mask", True)
                    value_94 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_91, value_93, True)
                    value_95 = not (value_94)
                    value_96 = value_95
                    value_97 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_96,))
                    local_t2p_l22460_1e94084a83_51._value = value_97
                    local_t2p_l22460_1e94084a83_51._state = 0
                else:
                    raise _Break()
                value_98 = local_t2p_l22460_1e94084a83_51._value if not local_t2p_l22460_1e94084a83_51._state else local_t2p_l22460_1e94084a83_51.get()
                value_99 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_98, True)
                value_100 = not (value_99)
                if value_100:
                    value_101 = "0px"
                    value_102 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_101,))
                    value_103 = local_t2p_l22455_addbfee967_5
                    value_104 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_103, "borderRadius", True)
                    value_105 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_102, value_104, True)
                    value_106 = not (value_105)
                    value_107 = value_106
                    value_108 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_107,))
                    local_t2p_l22460_1e94084a83_51._value = value_108
                    local_t2p_l22460_1e94084a83_51._state = 0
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
        value_109 = local_t2p_l22460_1e94084a83_51._value if not local_t2p_l22460_1e94084a83_51._state else local_t2p_l22460_1e94084a83_51.get()
        value_110 = value_109
        value_111 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_43, "clip", value_110, True)
        value_112 = local_t2p_l22458_e355cccad8_16
        value_113 = 0.0
        value_114 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_113,))
        value_115 = local_t2p_l22454_6b85c9dcbe_4
        value_116 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_115, "bottom", True)
        value_117 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_114, value_116, "Le", True)
        value_118 = value_117
        value_119 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_118,))
        local_t2p_l22461_785ed3ff3c_119 = _Cell(value_119)
        while True:
            value_121 = True
            if not value_121:
                break
            try:
                value_122 = local_t2p_l22461_785ed3ff3c_119._value if not local_t2p_l22461_785ed3ff3c_119._state else local_t2p_l22461_785ed3ff3c_119.get()
                value_123 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_122, True)
                if value_123:
                    value_124 = 0.0
                    value_125 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_124,))
                    value_126 = local_t2p_l22454_6b85c9dcbe_4
                    value_127 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_126, "right", True)
                    value_128 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_125, value_127, "Le", True)
                    value_129 = value_128
                    value_130 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_129,))
                    local_t2p_l22461_785ed3ff3c_119._value = value_130
                    local_t2p_l22461_785ed3ff3c_119._state = 0
                else:
                    raise _Break()
                value_131 = local_t2p_l22461_785ed3ff3c_119._value if not local_t2p_l22461_785ed3ff3c_119._state else local_t2p_l22461_785ed3ff3c_119.get()
                value_132 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_131, True)
                if value_132:
                    value_133 = local_t2p_l22454_6b85c9dcbe_4
                    value_134 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_133, "top", True)
                    value_135 = local_t2p_l22456_bc837c5c09_6._value if not local_t2p_l22456_bc837c5c09_6._state else local_t2p_l22456_bc837c5c09_6.get()
                    value_136 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_135, "innerHeight", True)
                    value_137 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_134, value_136, "Le", True)
                    value_138 = value_137
                    value_139 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_138,))
                    local_t2p_l22461_785ed3ff3c_119._value = value_139
                    local_t2p_l22461_785ed3ff3c_119._state = 0
                else:
                    raise _Break()
                value_140 = local_t2p_l22461_785ed3ff3c_119._value if not local_t2p_l22461_785ed3ff3c_119._state else local_t2p_l22461_785ed3ff3c_119.get()
                value_141 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_140, True)
                if value_141:
                    value_142 = local_t2p_l22454_6b85c9dcbe_4
                    value_143 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_142, "left", True)
                    value_144 = local_t2p_l22456_bc837c5c09_6._value if not local_t2p_l22456_bc837c5c09_6._state else local_t2p_l22456_bc837c5c09_6.get()
                    value_145 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_144, "innerWidth", True)
                    value_146 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_143, value_145, "Le", True)
                    value_147 = value_146
                    value_148 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_147,))
                    local_t2p_l22461_785ed3ff3c_119._value = value_148
                    local_t2p_l22461_785ed3ff3c_119._state = 0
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
        value_149 = local_t2p_l22461_785ed3ff3c_119._value if not local_t2p_l22461_785ed3ff3c_119._state else local_t2p_l22461_785ed3ff3c_119.get()
        value_150 = value_149
        value_151 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_112, "view", value_150, True)
        value_152 = local_t2p_l22458_e355cccad8_16
        value_153 = value_152
        return value_153
        value_154 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_154
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_dom_client_mjs_t2p_call_3912_eb7f249052 = False
def fn_chunk_react_dom_client_mjs_t2p_call_3912_eb7f249052(state, local_t2p_l22845_a422b7e470_0, local_t2p_l22846_8a2d617a77_1, local_t2p_l22847_a70a7b9a29_2, local_t2p_l22848_97a11d6fcf_3, _by_value=False):
    "Generated function: fn_chunk_react_dom_client_mjs_t2p_call_3912_eb7f249052"
    if not _by_value:
        local_t2p_l22845_a422b7e470_0 = local_t2p_l22845_a422b7e470_0._value if not local_t2p_l22845_a422b7e470_0._state else local_t2p_l22845_a422b7e470_0.get()
        local_t2p_l22846_8a2d617a77_1 = local_t2p_l22846_8a2d617a77_1._value if not local_t2p_l22846_8a2d617a77_1._state else local_t2p_l22846_8a2d617a77_1.get()
        local_t2p_l22847_a70a7b9a29_2 = local_t2p_l22847_a70a7b9a29_2._value if not local_t2p_l22847_a70a7b9a29_2._state else local_t2p_l22847_a70a7b9a29_2.get()
        local_t2p_l22848_97a11d6fcf_3 = local_t2p_l22848_97a11d6fcf_3._value if not local_t2p_l22848_97a11d6fcf_3._state else local_t2p_l22848_97a11d6fcf_3.get()
    global _linked_fn_chunk_react_dom_client_mjs_t2p_call_3912_eb7f249052, unit_51fda80c043a, unit_a99c89101e86
    if not _linked_fn_chunk_react_dom_client_mjs_t2p_call_3912_eb7f249052:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.apps.web.bootstrap.chunk_react_dom_client_9b75e67564.functions import part_d as unit_a99c89101e86
        _linked_fn_chunk_react_dom_client_mjs_t2p_call_3912_eb7f249052 = True
    try:
        value_5 = local_t2p_l22848_97a11d6fcf_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l22845_a422b7e470_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l22846_8a2d617a77_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l22847_a70a7b9a29_2
        value_12 = local_t2p_l22848_97a11d6fcf_3
        value_13 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_12, 0.0, True)
        value_14 = local_t2p_l22848_97a11d6fcf_3
        value_15 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_14, 1.0, True)
        value_16 = unit_a99c89101e86.fn_chunk_react_dom_client_mjs_t2p_fn_391254_9f84999d0b(state, value_6, value_8, value_10, value_11, value_13, value_15, True)
        return value_16
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_dom_client_mjs_t2p_fn_409193_458f354009 = False
def fn_chunk_react_dom_client_mjs_t2p_fn_409193_458f354009(state, local_t2p_l23403_ee4b322bab_0, local_t2p_l23404_b9682772dc_1, local_t2p_l23405_47d06e0e34_2, local_t2p_l23406_b64de1f89c_3, local_t2p_l23407_cbc40f4a8f_4, local_t2p_l23408_53c68c1e06_5, local_t2p_l23409_57820021ce_6, _by_value=False):
    "Generated function: fn_chunk_react_dom_client_mjs_t2p_fn_409193_458f354009"
    if not _by_value:
        local_t2p_l23403_ee4b322bab_0 = local_t2p_l23403_ee4b322bab_0._value if not local_t2p_l23403_ee4b322bab_0._state else local_t2p_l23403_ee4b322bab_0.get()
        local_t2p_l23404_b9682772dc_1 = local_t2p_l23404_b9682772dc_1._value if not local_t2p_l23404_b9682772dc_1._state else local_t2p_l23404_b9682772dc_1.get()
        local_t2p_l23409_57820021ce_6 = local_t2p_l23409_57820021ce_6._value if not local_t2p_l23409_57820021ce_6._state else local_t2p_l23409_57820021ce_6.get()
    global _linked_fn_chunk_react_dom_client_mjs_t2p_fn_409193_458f354009, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_chunk_react_dom_client_mjs_t2p_fn_409193_458f354009:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_chunk_react_dom_client_mjs_t2p_fn_409193_458f354009 = True
    try:
        value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "nextNode", True, True)
        local_t2p_l23410_5d299c40e5_8 = value_8
        value_10 = local_t2p_l23410_5d299c40e5_8
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_10, value_11, True)
        value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "node", True, True)
        local_t2p_l23411_838254f9e9_13 = value_13
        value_15 = local_t2p_l23411_838254f9e9_13
        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_17 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_15, value_16, True)
        value_18 = local_t2p_l23410_5d299c40e5_8
        value_19 = local_t2p_l23409_57820021ce_6
        value_20 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_19, "firstChild", True)
        value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_18, value_20, True)
        value_22 = local_t2p_l23410_5d299c40e5_8
        value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_22, True)
        local_t2p_l23412_c5ea179de8_23 = _Cell(value_23)
        while True:
            value_25 = True
            if not value_25:
                break
            try:
                value_26 = local_t2p_l23412_c5ea179de8_23._value if not local_t2p_l23412_c5ea179de8_23._state else local_t2p_l23412_c5ea179de8_23.get()
                value_27 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_26, True)
                if value_27:
                    def value_28():
                        nonlocal local_t2p_l23403_ee4b322bab_0, local_t2p_l23404_b9682772dc_1, local_t2p_l23409_57820021ce_6
                        value_29 = 10.0
                        value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_29,))
                        value_31 = local_t2p_l23410_5d299c40e5_8
                        value_32 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_31, True)
                        value_33 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_32, "nodeType", True)
                        value_34 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_30, value_33, True)
                        value_35 = value_34
                        value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_35,))
                        local_t2p_l23412_c5ea179de8_23._value = value_36
                        local_t2p_l23412_c5ea179de8_23._state = 0
                    value_28()
                else:
                    def value_37():
                        nonlocal local_t2p_l23403_ee4b322bab_0, local_t2p_l23404_b9682772dc_1, local_t2p_l23409_57820021ce_6
                        raise _Break()
                    value_37()
                value_38 = local_t2p_l23412_c5ea179de8_23._value if not local_t2p_l23412_c5ea179de8_23._state else local_t2p_l23412_c5ea179de8_23.get()
                value_39 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_38, True)
                if value_39:
                    def value_40():
                        nonlocal local_t2p_l23403_ee4b322bab_0, local_t2p_l23404_b9682772dc_1, local_t2p_l23409_57820021ce_6
                        value_41 = local_t2p_l23410_5d299c40e5_8
                        value_42 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_41, True)
                        value_43 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_42, "nextSibling", True)
                        local_t2p_l23413_d3b5526062_43 = value_43
                        value_45 = local_t2p_l23410_5d299c40e5_8
                        value_46 = local_t2p_l23413_d3b5526062_43
                        value_47 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_45, value_46, True)
                        value_48 = local_t2p_l23413_d3b5526062_43
                        value_49 = value_48
                        value_50 = value_49
                        local_t2p_l23412_c5ea179de8_23._value = value_50
                        local_t2p_l23412_c5ea179de8_23._state = 0
                    value_40()
                else:
                    def value_51():
                        nonlocal local_t2p_l23403_ee4b322bab_0, local_t2p_l23404_b9682772dc_1, local_t2p_l23409_57820021ce_6
                        raise _Break()
                    value_51()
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
        value_52 = local_t2p_l23412_c5ea179de8_23._value if not local_t2p_l23412_c5ea179de8_23._state else local_t2p_l23412_c5ea179de8_23.get()
        value_53 = value_52
        while True:
            value_54 = local_t2p_l23410_5d299c40e5_8
            value_55 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_54, True)
            value_56 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_55, True)
            value_57 = value_56
            if not value_57:
                break
            try:
                value_58 = local_t2p_l23411_838254f9e9_13
                value_59 = local_t2p_l23410_5d299c40e5_8
                value_60 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_59, True)
                value_61 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_58, value_60, True)
                value_62 = local_t2p_l23410_5d299c40e5_8
                value_63 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_62, True)
                value_64 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_63, "nextSibling", True)
                local_t2p_l23414_0b437e3e9f_64 = value_64
                value_66 = local_t2p_l23410_5d299c40e5_8
                value_67 = local_t2p_l23414_0b437e3e9f_64
                value_68 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_66, value_67, True)
                value_69 = local_t2p_l23414_0b437e3e9f_64
                value_70 = value_69
                value_71 = value_70
                value_72 = local_t2p_l23411_838254f9e9_13
                value_73 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_72, True)
                value_74 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_73, "nodeName", True)
                local_t2p_l23415_3c08115a05_74 = value_74
                local_t2p_l23416_5fd637388e_75 = 6
                value_77 = None
                try:
                    try:
                        def value_79():
                            nonlocal local_t2p_l23403_ee4b322bab_0, local_t2p_l23404_b9682772dc_1, local_t2p_l23409_57820021ce_6, local_t2p_l23416_5fd637388e_75
                            value_80 = local_t2p_l23416_5fd637388e_75
                            value_81 = value_80 == 6
                            value_82 = value_81
                            if value_81:
                                value_83 = local_t2p_l23415_3c08115a05_74
                                value_84 = "HTML"
                                value_85 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_84,))
                                value_86 = _storage._equal_e18b50ad06c684(value_83, value_85)
                                value_82 = value_86
                            if value_82:
                                local_t2p_l23416_5fd637388e_75 = 0
                            else:
                                pass
                            value_87 = local_t2p_l23416_5fd637388e_75
                            value_88 = value_87 == 6
                            value_89 = value_88
                            if value_88:
                                value_90 = local_t2p_l23415_3c08115a05_74
                                value_91 = "HEAD"
                                value_92 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_91,))
                                value_93 = _storage._equal_e18b50ad06c684(value_90, value_92)
                                value_89 = value_93
                            if value_89:
                                local_t2p_l23416_5fd637388e_75 = 1
                            else:
                                pass
                            value_94 = local_t2p_l23416_5fd637388e_75
                            value_95 = value_94 == 6
                            value_96 = value_95
                            if value_95:
                                value_97 = local_t2p_l23415_3c08115a05_74
                                value_98 = "BODY"
                                value_99 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_98,))
                                value_100 = _storage._equal_e18b50ad06c684(value_97, value_99)
                                value_96 = value_100
                            if value_96:
                                local_t2p_l23416_5fd637388e_75 = 2
                            else:
                                pass
                            value_101 = local_t2p_l23416_5fd637388e_75
                            value_102 = value_101 == 6
                            value_103 = value_102
                            if value_102:
                                value_104 = local_t2p_l23415_3c08115a05_74
                                value_105 = "SCRIPT"
                                value_106 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_105,))
                                value_107 = _storage._equal_e18b50ad06c684(value_104, value_106)
                                value_103 = value_107
                            if value_103:
                                local_t2p_l23416_5fd637388e_75 = 3
                            else:
                                pass
                            value_108 = local_t2p_l23416_5fd637388e_75
                            value_109 = value_108 == 6
                            value_110 = value_109
                            if value_109:
                                value_111 = local_t2p_l23415_3c08115a05_74
                                value_112 = "STYLE"
                                value_113 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_112,))
                                value_114 = _storage._equal_e18b50ad06c684(value_111, value_113)
                                value_110 = value_114
                            if value_110:
                                local_t2p_l23416_5fd637388e_75 = 4
                            else:
                                pass
                            value_115 = local_t2p_l23416_5fd637388e_75
                            value_116 = value_115 == 6
                            value_117 = value_116
                            if value_116:
                                value_118 = local_t2p_l23415_3c08115a05_74
                                value_119 = "LINK"
                                value_120 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_119,))
                                value_121 = _storage._equal_e18b50ad06c684(value_118, value_120)
                                value_117 = value_121
                            if value_117:
                                local_t2p_l23416_5fd637388e_75 = 5
                            else:
                                pass
                            value_122 = local_t2p_l23416_5fd637388e_75
                            value_123 = value_122 <= 0
                            if value_123:
                                pass
                            else:
                                pass
                            value_124 = local_t2p_l23416_5fd637388e_75
                            value_125 = value_124 <= 1
                            if value_125:
                                pass
                            else:
                                pass
                            value_126 = local_t2p_l23416_5fd637388e_75
                            value_127 = value_126 <= 2
                            if value_127:
                                value_128 = local_t2p_l23404_b9682772dc_1
                                value_129 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_128, True)
                                value_130 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                value_131 = local_t2p_l23411_838254f9e9_13
                                value_132 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_131, True)
                                value_133 = _Cell(value_132)
                                value_134 = _Vector([value_133], 1)
                                local_t2p_l23417_74792c2932_134 = _Cell(value_134)
                                value_136 = local_t2p_l23417_74792c2932_134
                                value_137 = value_136
                                value_138 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_129, value_130, value_137, "clearContainerSparingly", True, True)
                                value_139 = local_t2p_l23403_ee4b322bab_0
                                value_140 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_139, True)
                                value_141 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                value_142 = local_t2p_l23411_838254f9e9_13
                                value_143 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_142, True)
                                value_144 = _Cell(value_143)
                                value_145 = _Vector([value_144], 1)
                                local_t2p_l23418_e728c1ca0b_145 = _Cell(value_145)
                                value_147 = local_t2p_l23418_e728c1ca0b_145
                                value_148 = value_147
                                value_149 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_140, value_141, value_148, "detachDeletedInstance", True, True)
                                raise _Continue()
                            else:
                                pass
                            value_150 = local_t2p_l23416_5fd637388e_75
                            value_151 = value_150 <= 3
                            if value_151:
                                pass
                            else:
                                pass
                            value_152 = local_t2p_l23416_5fd637388e_75
                            value_153 = value_152 <= 4
                            if value_153:
                                raise _Continue()
                            else:
                                pass
                            value_154 = local_t2p_l23416_5fd637388e_75
                            value_155 = value_154 <= 5
                            if value_155:
                                value_156 = "stylesheet"
                                value_157 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_156,))
                                value_158 = local_t2p_l23411_838254f9e9_13
                                value_159 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_158, True)
                                value_160 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_159, "rel", True)
                                local_t2p_l23419_93844582ea_160 = value_160
                                value_162 = local_t2p_l23419_93844582ea_160
                                value_163 = "toLowerCase"
                                value_164 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_163,))
                                value_165 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_162, value_164, True)
                                local_t2p_l23420_0036adeb9d_165 = value_165
                                value_167 = local_t2p_l23419_93844582ea_160
                                value_168 = local_t2p_l23420_0036adeb9d_165
                                value_169 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_167, value_168, True)
                                local_t2p_l23421_caabd3025d_169 = value_169
                                value_171 = local_t2p_l23421_caabd3025d_169
                                value_172 = local_t2p_l23419_93844582ea_160
                                value_173 = local_t2p_l23420_0036adeb9d_165
                                value_174 = _Vector([], 0)
                                local_t2p_l23422_a2435ffd2a_174 = _Cell(value_174)
                                value_176 = local_t2p_l23422_a2435ffd2a_174
                                value_177 = value_176
                                value_178 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_171, value_172, value_173, value_177, True)
                                value_179 = value_178
                                value_180 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_157, value_179, True)
                                value_181 = value_180
                                value_182 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_181,))
                                value_183 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_182, True)
                                if value_183:
                                    raise _Continue()
                                else:
                                    pass
                            else:
                                pass
                        value_79()
                    except _Thrown as value_78:
                        if value_78.type_key == "_exception_3cfcacb067db71":
                            local_t2p_l23423_d42a99367c_183 = _Cell(value_78.value)
                        else:
                            raise
                except BaseException as value_78:
                    value_77 = value_78
                if not isinstance(value_77, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_77):
                            pass
                    except BaseException as value_78:
                        value_77 = value_78
                if value_77 is not None:
                    raise value_77
                value_185 = local_t2p_l23409_57820021ce_6
                local_t2p_l23424_37d3f4335f_185 = value_185
                value_187 = local_t2p_l23424_37d3f4335f_185
                value_188 = "removeChild"
                value_189 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_188,))
                value_190 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_187, value_189, True)
                local_t2p_l23425_c12fd2b27b_190 = value_190
                value_192 = local_t2p_l23424_37d3f4335f_185
                value_193 = local_t2p_l23425_c12fd2b27b_190
                value_194 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_192, value_193, True)
                local_t2p_l23426_fadfb3f141_194 = value_194
                value_196 = local_t2p_l23426_fadfb3f141_194
                value_197 = local_t2p_l23424_37d3f4335f_185
                value_198 = local_t2p_l23425_c12fd2b27b_190
                value_199 = local_t2p_l23411_838254f9e9_13
                value_200 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_199, True)
                value_201 = _Cell(value_200)
                value_202 = _Vector([value_201], 1)
                local_t2p_l23427_124eeb61df_202 = _Cell(value_202)
                value_204 = local_t2p_l23427_124eeb61df_202
                value_205 = value_204
                value_206 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_196, value_197, value_198, value_205, True)
                value_207 = value_206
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
        value_208 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_208)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_dom_client_mjs_t2p_call_4112_c1ec04e04d = False
def fn_chunk_react_dom_client_mjs_t2p_call_4112_c1ec04e04d(state, local_t2p_l23541_54e8030105_0, local_t2p_l23542_c651e715cf_1, local_t2p_l23543_bc933cee1c_2, local_t2p_l23544_cdd1d0e403_3, local_t2p_l23545_d83ee08def_4, _by_value=False):
    "Generated function: fn_chunk_react_dom_client_mjs_t2p_call_4112_c1ec04e04d"
    if not _by_value:
        local_t2p_l23541_54e8030105_0 = local_t2p_l23541_54e8030105_0._value if not local_t2p_l23541_54e8030105_0._state else local_t2p_l23541_54e8030105_0.get()
        local_t2p_l23542_c651e715cf_1 = local_t2p_l23542_c651e715cf_1._value if not local_t2p_l23542_c651e715cf_1._state else local_t2p_l23542_c651e715cf_1.get()
        local_t2p_l23543_bc933cee1c_2 = local_t2p_l23543_bc933cee1c_2._value if not local_t2p_l23543_bc933cee1c_2._state else local_t2p_l23543_bc933cee1c_2.get()
        local_t2p_l23544_cdd1d0e403_3 = local_t2p_l23544_cdd1d0e403_3._value if not local_t2p_l23544_cdd1d0e403_3._state else local_t2p_l23544_cdd1d0e403_3.get()
        local_t2p_l23545_d83ee08def_4 = local_t2p_l23545_d83ee08def_4._value if not local_t2p_l23545_d83ee08def_4._state else local_t2p_l23545_d83ee08def_4.get()
    global _linked_fn_chunk_react_dom_client_mjs_t2p_call_4112_c1ec04e04d, unit_51fda80c043a, unit_6eccc1574345
    if not _linked_fn_chunk_react_dom_client_mjs_t2p_call_4112_c1ec04e04d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.apps.web.bootstrap.chunk_react_dom_client_9b75e67564.functions import part_5 as unit_6eccc1574345
        _linked_fn_chunk_react_dom_client_mjs_t2p_call_4112_c1ec04e04d = True
    try:
        value_6 = local_t2p_l23541_54e8030105_0
        value_7 = local_t2p_l23545_d83ee08def_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l23542_c651e715cf_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l23543_bc933cee1c_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l23544_cdd1d0e403_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l23545_d83ee08def_4
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 0.0, True)
        value_17 = _Cell(value_16)
        value_18 = local_t2p_l23545_d83ee08def_4
        value_19 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_18, 1.0, True)
        value_20 = local_t2p_l23545_d83ee08def_4
        value_21 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_20, 2.0, True)
        value_22 = unit_6eccc1574345.fn_chunk_react_dom_client_mjs_t2p_fn_411240_08547d6f85(state, value_6, value_8, value_10, value_12, value_14, value_17, value_19, value_21, True)
        return value_22
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_dom_client_mjs_t2p_fn_414286_2bd1893996 = False
def fn_chunk_react_dom_client_mjs_t2p_fn_414286_2bd1893996(state, local_t2p_l23720_bb30983cb6_0, local_t2p_l23721_ce2ff02854_1, local_t2p_l23722_fa30d18e21_2, local_t2p_l23723_0c6f6c9257_3, local_t2p_l23724_9b4a6233f9_4, local_t2p_l23725_24e3c0ef98_5, _by_value=False):
    "Generated function: fn_chunk_react_dom_client_mjs_t2p_fn_414286_2bd1893996"
    if not _by_value:
        local_t2p_l23720_bb30983cb6_0 = local_t2p_l23720_bb30983cb6_0._value if not local_t2p_l23720_bb30983cb6_0._state else local_t2p_l23720_bb30983cb6_0.get()
        local_t2p_l23725_24e3c0ef98_5 = local_t2p_l23725_24e3c0ef98_5._value if not local_t2p_l23725_24e3c0ef98_5._state else local_t2p_l23725_24e3c0ef98_5.get()
    global _linked_fn_chunk_react_dom_client_mjs_t2p_fn_414286_2bd1893996, unit_978244ecfe9e, unit_d79bc5f7d0bd
    if not _linked_fn_chunk_react_dom_client_mjs_t2p_fn_414286_2bd1893996:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_chunk_react_dom_client_mjs_t2p_fn_414286_2bd1893996 = True
    try:
        value_7 = local_t2p_l23720_bb30983cb6_0
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_9 = local_t2p_l23725_24e3c0ef98_5
        value_10 = _Cell(value_9)
        value_11 = _Vector([value_10], 1)
        local_t2p_l23726_deb9bb2cfa_11 = _Cell(value_11)
        value_13 = local_t2p_l23726_deb9bb2cfa_11
        value_14 = value_13
        value_15 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_7, value_8, value_14, "callback", True, True)
        return value_15
        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_16
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_dom_client_mjs_t2p_call_4185_59fb1cfe76 = False
def fn_chunk_react_dom_client_mjs_t2p_call_4185_59fb1cfe76(state, local_t2p_l24000_7648bc3e5f_0, local_t2p_l24001_7f1dc3ecf1_1, local_t2p_l24002_53b4d33dcb_2, local_t2p_l24003_86b8d4ca83_3, local_t2p_l24004_29b9f8146c_4, local_t2p_l24005_161b784b0e_5, _by_value=False):
    "Generated function: fn_chunk_react_dom_client_mjs_t2p_call_4185_59fb1cfe76"
    if not _by_value:
        local_t2p_l24000_7648bc3e5f_0 = local_t2p_l24000_7648bc3e5f_0._value if not local_t2p_l24000_7648bc3e5f_0._state else local_t2p_l24000_7648bc3e5f_0.get()
        local_t2p_l24001_7f1dc3ecf1_1 = local_t2p_l24001_7f1dc3ecf1_1._value if not local_t2p_l24001_7f1dc3ecf1_1._state else local_t2p_l24001_7f1dc3ecf1_1.get()
        local_t2p_l24002_53b4d33dcb_2 = local_t2p_l24002_53b4d33dcb_2._value if not local_t2p_l24002_53b4d33dcb_2._state else local_t2p_l24002_53b4d33dcb_2.get()
        local_t2p_l24003_86b8d4ca83_3 = local_t2p_l24003_86b8d4ca83_3._value if not local_t2p_l24003_86b8d4ca83_3._state else local_t2p_l24003_86b8d4ca83_3.get()
        local_t2p_l24004_29b9f8146c_4 = local_t2p_l24004_29b9f8146c_4._value if not local_t2p_l24004_29b9f8146c_4._state else local_t2p_l24004_29b9f8146c_4.get()
        local_t2p_l24005_161b784b0e_5 = local_t2p_l24005_161b784b0e_5._value if not local_t2p_l24005_161b784b0e_5._state else local_t2p_l24005_161b784b0e_5.get()
    global _linked_fn_chunk_react_dom_client_mjs_t2p_call_4185_59fb1cfe76, unit_16cbb68aee06
    if not _linked_fn_chunk_react_dom_client_mjs_t2p_call_4185_59fb1cfe76:
        from harness._translated.units.apps.web.bootstrap.chunk_react_dom_client_9b75e67564.functions import part_6 as unit_16cbb68aee06
        _linked_fn_chunk_react_dom_client_mjs_t2p_call_4185_59fb1cfe76 = True
    try:
        value_7 = local_t2p_l24000_7648bc3e5f_0
        value_8 = local_t2p_l24001_7f1dc3ecf1_1
        value_9 = local_t2p_l24005_161b784b0e_5
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l24002_53b4d33dcb_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l24003_86b8d4ca83_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l24004_29b9f8146c_4
        value_16 = _Cell(value_15)
        value_17 = unit_16cbb68aee06.fn_chunk_react_dom_client_mjs_t2p_fn_418502_c3dd86c57d(state, value_7, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_dom_client_mjs_t2p_fn_425674_654346fbee = False
def fn_chunk_react_dom_client_mjs_t2p_fn_425674_654346fbee(state, local_t2p_l24768_56d7320684_0, local_t2p_l24769_2d0730c3f8_1, local_t2p_l24770_cc7bb1d8ca_2, local_t2p_l24771_1b4ed6e937_3, local_t2p_l24772_b06ecf928c_4, local_t2p_l24773_ea6a74003a_5, _by_value=False):
    "Generated function: fn_chunk_react_dom_client_mjs_t2p_fn_425674_654346fbee"
    if not _by_value:
        local_t2p_l24768_56d7320684_0 = local_t2p_l24768_56d7320684_0._value if not local_t2p_l24768_56d7320684_0._state else local_t2p_l24768_56d7320684_0.get()
        local_t2p_l24773_ea6a74003a_5 = local_t2p_l24773_ea6a74003a_5._value if not local_t2p_l24773_ea6a74003a_5._state else local_t2p_l24773_ea6a74003a_5.get()
    global _linked_fn_chunk_react_dom_client_mjs_t2p_fn_425674_654346fbee, unit_978244ecfe9e, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_chunk_react_dom_client_mjs_t2p_fn_425674_654346fbee:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_chunk_react_dom_client_mjs_t2p_fn_425674_654346fbee = True
    try:
        value_7 = "[src=\""
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_7,))
        value_9 = local_t2p_l24768_56d7320684_0
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_9, True)
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_12 = local_t2p_l24773_ea6a74003a_5
        value_13 = _Cell(value_12)
        value_14 = _Vector([value_13], 1)
        local_t2p_l24774_422b7a5cfa_14 = _Cell(value_14)
        value_16 = local_t2p_l24774_422b7a5cfa_14
        value_17 = value_16
        value_18 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_10, value_11, value_17, "escapeSelectorAttributeValueInsideDoubleQuotes", True, True)
        value_19 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_8, value_18, True)
        value_20 = "\"]"
        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_20,))
        value_22 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_19, value_21, True)
        return value_22
        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_23
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_dom_client_mjs_t2p_call_4257_3dd4ab26f9 = False
def fn_chunk_react_dom_client_mjs_t2p_call_4257_3dd4ab26f9(state, local_t2p_l24785_86e4314aff_0, local_t2p_l24786_90ef127b82_1, local_t2p_l24787_cc0f5c4848_2, local_t2p_l24788_b202692549_3, _by_value=False):
    "Generated function: fn_chunk_react_dom_client_mjs_t2p_call_4257_3dd4ab26f9"
    if not _by_value:
        local_t2p_l24785_86e4314aff_0 = local_t2p_l24785_86e4314aff_0._value if not local_t2p_l24785_86e4314aff_0._state else local_t2p_l24785_86e4314aff_0.get()
        local_t2p_l24786_90ef127b82_1 = local_t2p_l24786_90ef127b82_1._value if not local_t2p_l24786_90ef127b82_1._state else local_t2p_l24786_90ef127b82_1.get()
        local_t2p_l24787_cc0f5c4848_2 = local_t2p_l24787_cc0f5c4848_2._value if not local_t2p_l24787_cc0f5c4848_2._state else local_t2p_l24787_cc0f5c4848_2.get()
        local_t2p_l24788_b202692549_3 = local_t2p_l24788_b202692549_3._value if not local_t2p_l24788_b202692549_3._state else local_t2p_l24788_b202692549_3.get()
    global _linked_fn_chunk_react_dom_client_mjs_t2p_call_4257_3dd4ab26f9, unit_51fda80c043a, unit_7eff147d287d
    if not _linked_fn_chunk_react_dom_client_mjs_t2p_call_4257_3dd4ab26f9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.apps.web.bootstrap.chunk_react_dom_client_9b75e67564.functions import part_4 as unit_7eff147d287d
        _linked_fn_chunk_react_dom_client_mjs_t2p_call_4257_3dd4ab26f9 = True
    try:
        value_5 = local_t2p_l24788_b202692549_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l24785_86e4314aff_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l24786_90ef127b82_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l24787_cc0f5c4848_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l24788_b202692549_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
        value_15 = unit_7eff147d287d.fn_chunk_react_dom_client_mjs_t2p_fn_425773_44981a9f36(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_dom_client_mjs_t2p_call_4258_156010e310 = False
def fn_chunk_react_dom_client_mjs_t2p_call_4258_156010e310(state, local_t2p_l24954_605ad920c3_0, local_t2p_l24955_54b944eeca_1, local_t2p_l24956_bb3f3d66e9_2, local_t2p_l24957_c0674023d8_3, local_t2p_l24958_f949a36911_4, local_t2p_l24959_67bdf58c51_5, local_t2p_l24960_029216c92e_6, local_t2p_l24961_ffd8be91f1_7, local_t2p_l24962_4f6e103a88_8, local_t2p_l24963_1f602ae23e_9, local_t2p_l24964_2efafdc984_10, local_t2p_l24965_2ab33ef0a8_11, local_t2p_l24966_a62e6e2cea_12, local_t2p_l24967_53bf35e5f6_13, local_t2p_l24968_78173e8dde_14, local_t2p_l24969_9880a58b5d_15, local_t2p_l24970_7a5c68d19c_16, local_t2p_l24971_8a9ebaf1ce_17, _by_value=False):
    "Generated function: fn_chunk_react_dom_client_mjs_t2p_call_4258_156010e310"
    if not _by_value:
        local_t2p_l24954_605ad920c3_0 = local_t2p_l24954_605ad920c3_0._value if not local_t2p_l24954_605ad920c3_0._state else local_t2p_l24954_605ad920c3_0.get()
        local_t2p_l24955_54b944eeca_1 = local_t2p_l24955_54b944eeca_1._value if not local_t2p_l24955_54b944eeca_1._state else local_t2p_l24955_54b944eeca_1.get()
        local_t2p_l24956_bb3f3d66e9_2 = local_t2p_l24956_bb3f3d66e9_2._value if not local_t2p_l24956_bb3f3d66e9_2._state else local_t2p_l24956_bb3f3d66e9_2.get()
        local_t2p_l24957_c0674023d8_3 = local_t2p_l24957_c0674023d8_3._value if not local_t2p_l24957_c0674023d8_3._state else local_t2p_l24957_c0674023d8_3.get()
        local_t2p_l24958_f949a36911_4 = local_t2p_l24958_f949a36911_4._value if not local_t2p_l24958_f949a36911_4._state else local_t2p_l24958_f949a36911_4.get()
        local_t2p_l24959_67bdf58c51_5 = local_t2p_l24959_67bdf58c51_5._value if not local_t2p_l24959_67bdf58c51_5._state else local_t2p_l24959_67bdf58c51_5.get()
        local_t2p_l24960_029216c92e_6 = local_t2p_l24960_029216c92e_6._value if not local_t2p_l24960_029216c92e_6._state else local_t2p_l24960_029216c92e_6.get()
        local_t2p_l24961_ffd8be91f1_7 = local_t2p_l24961_ffd8be91f1_7._value if not local_t2p_l24961_ffd8be91f1_7._state else local_t2p_l24961_ffd8be91f1_7.get()
        local_t2p_l24962_4f6e103a88_8 = local_t2p_l24962_4f6e103a88_8._value if not local_t2p_l24962_4f6e103a88_8._state else local_t2p_l24962_4f6e103a88_8.get()
        local_t2p_l24963_1f602ae23e_9 = local_t2p_l24963_1f602ae23e_9._value if not local_t2p_l24963_1f602ae23e_9._state else local_t2p_l24963_1f602ae23e_9.get()
        local_t2p_l24964_2efafdc984_10 = local_t2p_l24964_2efafdc984_10._value if not local_t2p_l24964_2efafdc984_10._state else local_t2p_l24964_2efafdc984_10.get()
        local_t2p_l24965_2ab33ef0a8_11 = local_t2p_l24965_2ab33ef0a8_11._value if not local_t2p_l24965_2ab33ef0a8_11._state else local_t2p_l24965_2ab33ef0a8_11.get()
        local_t2p_l24966_a62e6e2cea_12 = local_t2p_l24966_a62e6e2cea_12._value if not local_t2p_l24966_a62e6e2cea_12._state else local_t2p_l24966_a62e6e2cea_12.get()
        local_t2p_l24967_53bf35e5f6_13 = local_t2p_l24967_53bf35e5f6_13._value if not local_t2p_l24967_53bf35e5f6_13._state else local_t2p_l24967_53bf35e5f6_13.get()
        local_t2p_l24968_78173e8dde_14 = local_t2p_l24968_78173e8dde_14._value if not local_t2p_l24968_78173e8dde_14._state else local_t2p_l24968_78173e8dde_14.get()
        local_t2p_l24969_9880a58b5d_15 = local_t2p_l24969_9880a58b5d_15._value if not local_t2p_l24969_9880a58b5d_15._state else local_t2p_l24969_9880a58b5d_15.get()
        local_t2p_l24970_7a5c68d19c_16 = local_t2p_l24970_7a5c68d19c_16._value if not local_t2p_l24970_7a5c68d19c_16._state else local_t2p_l24970_7a5c68d19c_16.get()
        local_t2p_l24971_8a9ebaf1ce_17 = local_t2p_l24971_8a9ebaf1ce_17._value if not local_t2p_l24971_8a9ebaf1ce_17._state else local_t2p_l24971_8a9ebaf1ce_17.get()
    global _linked_fn_chunk_react_dom_client_mjs_t2p_call_4258_156010e310, unit_51fda80c043a, unit_b4b7c03c12ae
    if not _linked_fn_chunk_react_dom_client_mjs_t2p_call_4258_156010e310:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.apps.web.bootstrap.chunk_react_dom_client_9b75e67564.functions import part_7 as unit_b4b7c03c12ae
        _linked_fn_chunk_react_dom_client_mjs_t2p_call_4258_156010e310 = True
    try:
        value_19 = local_t2p_l24954_605ad920c3_0
        value_20 = local_t2p_l24955_54b944eeca_1
        value_21 = local_t2p_l24956_bb3f3d66e9_2
        value_22 = local_t2p_l24957_c0674023d8_3
        value_23 = local_t2p_l24958_f949a36911_4
        value_24 = local_t2p_l24959_67bdf58c51_5
        value_25 = local_t2p_l24960_029216c92e_6
        value_26 = local_t2p_l24961_ffd8be91f1_7
        value_27 = local_t2p_l24962_4f6e103a88_8
        value_28 = local_t2p_l24963_1f602ae23e_9
        value_29 = local_t2p_l24964_2efafdc984_10
        value_30 = local_t2p_l24965_2ab33ef0a8_11
        value_31 = local_t2p_l24966_a62e6e2cea_12
        value_32 = local_t2p_l24967_53bf35e5f6_13
        value_33 = local_t2p_l24971_8a9ebaf1ce_17
        value_34 = _Cell(value_33)
        value_35 = local_t2p_l24968_78173e8dde_14
        value_36 = _Cell(value_35)
        value_37 = local_t2p_l24969_9880a58b5d_15
        value_38 = _Cell(value_37)
        value_39 = local_t2p_l24970_7a5c68d19c_16
        value_40 = _Cell(value_39)
        value_41 = local_t2p_l24971_8a9ebaf1ce_17
        value_42 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_41, 0.0, True)
        value_43 = _Cell(value_42)
        value_44 = local_t2p_l24971_8a9ebaf1ce_17
        value_45 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_44, 1.0, True)
        value_46 = local_t2p_l24971_8a9ebaf1ce_17
        value_47 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_46, 2.0, True)
        value_48 = unit_b4b7c03c12ae.fn_chunk_react_dom_client_mjs_t2p_fn_425838_b1cb9887a2(state, value_19, value_20, value_21, value_22, value_23, value_24, value_25, value_26, value_27, value_28, value_29, value_30, value_31, value_32, value_34, value_36, value_38, value_40, value_43, value_45, value_47, True)
        return value_48
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_dom_client_mjs_t2p_call_4414_7825b95152 = False
def fn_chunk_react_dom_client_mjs_t2p_call_4414_7825b95152(state, local_t2p_l26193_ef5ce06c68_0, local_t2p_l26194_b62f173a7c_1, local_t2p_l26195_5d32dd1720_2, local_t2p_l26196_9b5690c9ad_3, local_t2p_l26197_c1fca4215a_4, local_t2p_l26198_746de762bf_5, _by_value=False):
    "Generated function: fn_chunk_react_dom_client_mjs_t2p_call_4414_7825b95152"
    if not _by_value:
        local_t2p_l26193_ef5ce06c68_0 = local_t2p_l26193_ef5ce06c68_0._value if not local_t2p_l26193_ef5ce06c68_0._state else local_t2p_l26193_ef5ce06c68_0.get()
        local_t2p_l26194_b62f173a7c_1 = local_t2p_l26194_b62f173a7c_1._value if not local_t2p_l26194_b62f173a7c_1._state else local_t2p_l26194_b62f173a7c_1.get()
        local_t2p_l26195_5d32dd1720_2 = local_t2p_l26195_5d32dd1720_2._value if not local_t2p_l26195_5d32dd1720_2._state else local_t2p_l26195_5d32dd1720_2.get()
        local_t2p_l26196_9b5690c9ad_3 = local_t2p_l26196_9b5690c9ad_3._value if not local_t2p_l26196_9b5690c9ad_3._state else local_t2p_l26196_9b5690c9ad_3.get()
        local_t2p_l26197_c1fca4215a_4 = local_t2p_l26197_c1fca4215a_4._value if not local_t2p_l26197_c1fca4215a_4._state else local_t2p_l26197_c1fca4215a_4.get()
        local_t2p_l26198_746de762bf_5 = local_t2p_l26198_746de762bf_5._value if not local_t2p_l26198_746de762bf_5._state else local_t2p_l26198_746de762bf_5.get()
    global _linked_fn_chunk_react_dom_client_mjs_t2p_call_4414_7825b95152, unit_51fda80c043a, unit_6eccc1574345
    if not _linked_fn_chunk_react_dom_client_mjs_t2p_call_4414_7825b95152:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.apps.web.bootstrap.chunk_react_dom_client_9b75e67564.functions import part_5 as unit_6eccc1574345
        _linked_fn_chunk_react_dom_client_mjs_t2p_call_4414_7825b95152 = True
    try:
        value_7 = local_t2p_l26193_ef5ce06c68_0
        value_8 = local_t2p_l26194_b62f173a7c_1
        value_9 = local_t2p_l26198_746de762bf_5
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l26195_5d32dd1720_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l26196_9b5690c9ad_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l26197_c1fca4215a_4
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l26198_746de762bf_5
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 0.0, True)
        value_19 = _Cell(value_18)
        value_20 = unit_6eccc1574345.fn_chunk_react_dom_client_mjs_t2p_fn_441498_129635002e(state, value_7, value_8, value_10, value_12, value_14, value_16, value_19, True)
        return value_20
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_dom_client_mjs_t2p_call_4447_670f250bb2 = False
def fn_chunk_react_dom_client_mjs_t2p_call_4447_670f250bb2(state, local_t2p_l26333_5e6d9f8ca8_0, local_t2p_l26334_36cf9a9dfa_1, local_t2p_l26335_32a5ad0656_2, local_t2p_l26336_4d3e2bcbf6_3, local_t2p_l26337_4991b04c0c_4, local_t2p_l26338_67dc2dd533_5, _by_value=False):
    "Generated function: fn_chunk_react_dom_client_mjs_t2p_call_4447_670f250bb2"
    if not _by_value:
        local_t2p_l26333_5e6d9f8ca8_0 = local_t2p_l26333_5e6d9f8ca8_0._value if not local_t2p_l26333_5e6d9f8ca8_0._state else local_t2p_l26333_5e6d9f8ca8_0.get()
        local_t2p_l26334_36cf9a9dfa_1 = local_t2p_l26334_36cf9a9dfa_1._value if not local_t2p_l26334_36cf9a9dfa_1._state else local_t2p_l26334_36cf9a9dfa_1.get()
        local_t2p_l26335_32a5ad0656_2 = local_t2p_l26335_32a5ad0656_2._value if not local_t2p_l26335_32a5ad0656_2._state else local_t2p_l26335_32a5ad0656_2.get()
        local_t2p_l26336_4d3e2bcbf6_3 = local_t2p_l26336_4d3e2bcbf6_3._value if not local_t2p_l26336_4d3e2bcbf6_3._state else local_t2p_l26336_4d3e2bcbf6_3.get()
        local_t2p_l26337_4991b04c0c_4 = local_t2p_l26337_4991b04c0c_4._value if not local_t2p_l26337_4991b04c0c_4._state else local_t2p_l26337_4991b04c0c_4.get()
        local_t2p_l26338_67dc2dd533_5 = local_t2p_l26338_67dc2dd533_5._value if not local_t2p_l26338_67dc2dd533_5._state else local_t2p_l26338_67dc2dd533_5.get()
    global _linked_fn_chunk_react_dom_client_mjs_t2p_call_4447_670f250bb2, unit_2a0dda80fa97, unit_51fda80c043a
    if not _linked_fn_chunk_react_dom_client_mjs_t2p_call_4447_670f250bb2:
        from harness._translated.units.apps.web.bootstrap.chunk_react_dom_client_9b75e67564.functions import part_a as unit_2a0dda80fa97
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_chunk_react_dom_client_mjs_t2p_call_4447_670f250bb2 = True
    try:
        value_7 = local_t2p_l26333_5e6d9f8ca8_0
        value_8 = local_t2p_l26334_36cf9a9dfa_1
        value_9 = local_t2p_l26338_67dc2dd533_5
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l26335_32a5ad0656_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l26336_4d3e2bcbf6_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l26337_4991b04c0c_4
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l26338_67dc2dd533_5
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 0.0, True)
        value_19 = _Cell(value_18)
        value_20 = local_t2p_l26338_67dc2dd533_5
        value_21 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_20, 1.0, True)
        value_22 = _Cell(value_21)
        value_23 = local_t2p_l26338_67dc2dd533_5
        value_24 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_23, 2.0, True)
        value_25 = local_t2p_l26338_67dc2dd533_5
        value_26 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_25, 3.0, True)
        value_27 = local_t2p_l26338_67dc2dd533_5
        value_28 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_27, 4.0, True)
        value_29 = local_t2p_l26338_67dc2dd533_5
        value_30 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_29, 5.0, True)
        value_31 = unit_2a0dda80fa97.fn_chunk_react_dom_client_mjs_t2p_fn_444759_9d74d1e4cc(state, value_7, value_8, value_10, value_12, value_14, value_16, value_19, value_22, value_24, value_26, value_28, value_30, True)
        return value_31
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_dom_client_mjs_t2p_call_4517_8676841b7e = False
def fn_chunk_react_dom_client_mjs_t2p_call_4517_8676841b7e(state, local_t2p_l26819_d63d3e11c7_0, local_t2p_l26820_c29a78f8e7_1, local_t2p_l26821_462b0eadd8_2, local_t2p_l26822_5b0be3a670_3, local_t2p_l26823_558f5153e5_4, local_t2p_l26824_bfd63ab7b6_5, local_t2p_l26825_205c198ae4_6, _by_value=False):
    "Generated function: fn_chunk_react_dom_client_mjs_t2p_call_4517_8676841b7e"
    if not _by_value:
        local_t2p_l26819_d63d3e11c7_0 = local_t2p_l26819_d63d3e11c7_0._value if not local_t2p_l26819_d63d3e11c7_0._state else local_t2p_l26819_d63d3e11c7_0.get()
        local_t2p_l26820_c29a78f8e7_1 = local_t2p_l26820_c29a78f8e7_1._value if not local_t2p_l26820_c29a78f8e7_1._state else local_t2p_l26820_c29a78f8e7_1.get()
        local_t2p_l26821_462b0eadd8_2 = local_t2p_l26821_462b0eadd8_2._value if not local_t2p_l26821_462b0eadd8_2._state else local_t2p_l26821_462b0eadd8_2.get()
        local_t2p_l26822_5b0be3a670_3 = local_t2p_l26822_5b0be3a670_3._value if not local_t2p_l26822_5b0be3a670_3._state else local_t2p_l26822_5b0be3a670_3.get()
        local_t2p_l26823_558f5153e5_4 = local_t2p_l26823_558f5153e5_4._value if not local_t2p_l26823_558f5153e5_4._state else local_t2p_l26823_558f5153e5_4.get()
        local_t2p_l26824_bfd63ab7b6_5 = local_t2p_l26824_bfd63ab7b6_5._value if not local_t2p_l26824_bfd63ab7b6_5._state else local_t2p_l26824_bfd63ab7b6_5.get()
        local_t2p_l26825_205c198ae4_6 = local_t2p_l26825_205c198ae4_6._value if not local_t2p_l26825_205c198ae4_6._state else local_t2p_l26825_205c198ae4_6.get()
    global _linked_fn_chunk_react_dom_client_mjs_t2p_call_4517_8676841b7e, unit_4372fc055a5f
    if not _linked_fn_chunk_react_dom_client_mjs_t2p_call_4517_8676841b7e:
        from harness._translated.units.apps.web.bootstrap.chunk_react_dom_client_9b75e67564.functions import part_b as unit_4372fc055a5f
        _linked_fn_chunk_react_dom_client_mjs_t2p_call_4517_8676841b7e = True
    try:
        value_8 = local_t2p_l26819_d63d3e11c7_0
        value_9 = local_t2p_l26820_c29a78f8e7_1
        value_10 = local_t2p_l26821_462b0eadd8_2
        value_11 = local_t2p_l26825_205c198ae4_6
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l26822_5b0be3a670_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l26823_558f5153e5_4
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l26824_bfd63ab7b6_5
        value_18 = _Cell(value_17)
        value_19 = unit_4372fc055a5f.fn_chunk_react_dom_client_mjs_t2p_fn_451778_133ae6b915(state, value_8, value_9, value_10, value_12, value_14, value_16, value_18, True)
        return value_19
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_dom_client_mjs_t2p_call_5622_285d8fc5a3 = False
def fn_chunk_react_dom_client_mjs_t2p_call_5622_285d8fc5a3(state, local_t2p_l27071_9f6a199247_0, local_t2p_l27072_e5010fd1f8_1, local_t2p_l27073_6afb540379_2, local_t2p_l27074_44d9047bd6_3, _by_value=False):
    "Generated function: fn_chunk_react_dom_client_mjs_t2p_call_5622_285d8fc5a3"
    if not _by_value:
        local_t2p_l27071_9f6a199247_0 = local_t2p_l27071_9f6a199247_0._value if not local_t2p_l27071_9f6a199247_0._state else local_t2p_l27071_9f6a199247_0.get()
        local_t2p_l27072_e5010fd1f8_1 = local_t2p_l27072_e5010fd1f8_1._value if not local_t2p_l27072_e5010fd1f8_1._state else local_t2p_l27072_e5010fd1f8_1.get()
        local_t2p_l27073_6afb540379_2 = local_t2p_l27073_6afb540379_2._value if not local_t2p_l27073_6afb540379_2._state else local_t2p_l27073_6afb540379_2.get()
        local_t2p_l27074_44d9047bd6_3 = local_t2p_l27074_44d9047bd6_3._value if not local_t2p_l27074_44d9047bd6_3._state else local_t2p_l27074_44d9047bd6_3.get()
    global _linked_fn_chunk_react_dom_client_mjs_t2p_call_5622_285d8fc5a3, unit_16cbb68aee06, unit_51fda80c043a
    if not _linked_fn_chunk_react_dom_client_mjs_t2p_call_5622_285d8fc5a3:
        from harness._translated.units.apps.web.bootstrap.chunk_react_dom_client_9b75e67564.functions import part_6 as unit_16cbb68aee06
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_chunk_react_dom_client_mjs_t2p_call_5622_285d8fc5a3 = True
    try:
        value_5 = local_t2p_l27074_44d9047bd6_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l27071_9f6a199247_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l27072_e5010fd1f8_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l27073_6afb540379_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l27074_44d9047bd6_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
        value_15 = unit_16cbb68aee06.fn_chunk_react_dom_client_mjs_t2p_fn_56226__3f099def84(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_dom_client_mjs_t2p_fn_88645__2ecd7448d6 = False
def fn_chunk_react_dom_client_mjs_t2p_fn_88645__2ecd7448d6(state, local_t2p_l27113_733bf3c26d_0, local_t2p_l27114_3e6f1d4af7_1, local_t2p_l27115_5fc6a85264_2, local_t2p_l27116_067143742a_3, local_t2p_l27117_f01e832e0d_4, local_t2p_l27118_eff37e88ae_5, local_t2p_l27119_2bf9c76e04_6, _by_value=False):
    "Generated function: fn_chunk_react_dom_client_mjs_t2p_fn_88645__2ecd7448d6"
    if not _by_value:
        local_t2p_l27113_733bf3c26d_0 = local_t2p_l27113_733bf3c26d_0._value if not local_t2p_l27113_733bf3c26d_0._state else local_t2p_l27113_733bf3c26d_0.get()
        local_t2p_l27119_2bf9c76e04_6 = local_t2p_l27119_2bf9c76e04_6._value if not local_t2p_l27119_2bf9c76e04_6._state else local_t2p_l27119_2bf9c76e04_6.get()
    global _linked_fn_chunk_react_dom_client_mjs_t2p_fn_88645__2ecd7448d6, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_chunk_react_dom_client_mjs_t2p_fn_88645__2ecd7448d6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_chunk_react_dom_client_mjs_t2p_fn_88645__2ecd7448d6 = True
    try:
        value_8 = local_t2p_l27113_733bf3c26d_0
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_8, True)
        local_t2p_l27120_5deeb02277_9 = value_9
        value_11 = local_t2p_l27120_5deeb02277_9
        value_12 = "push"
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
        value_14 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_11, value_13, True)
        local_t2p_l27121_bfc566e6a2_14 = value_14
        value_16 = local_t2p_l27120_5deeb02277_9
        value_17 = local_t2p_l27121_bfc566e6a2_14
        value_18 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_16, value_17, True)
        local_t2p_l27122_74ef0a7f5e_18 = value_18
        value_20 = local_t2p_l27122_74ef0a7f5e_18
        value_21 = local_t2p_l27120_5deeb02277_9
        value_22 = local_t2p_l27121_bfc566e6a2_14
        value_23 = local_t2p_l27119_2bf9c76e04_6
        value_24 = _Cell(value_23)
        value_25 = _Vector([value_24], 1)
        local_t2p_l27123_f91541f308_25 = _Cell(value_25)
        value_27 = local_t2p_l27123_f91541f308_25
        value_28 = value_27
        value_29 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_20, value_21, value_22, value_28, True)
        value_30 = value_29
        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_31
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_dom_client_mjs_t2p_call_8875_7adf346a08 = False
def fn_chunk_react_dom_client_mjs_t2p_call_8875_7adf346a08(state, local_t2p_l27135_58124c2bda_0, local_t2p_l27136_975157adef_1, local_t2p_l27137_50edd3390d_2, local_t2p_l27138_f120f2f43a_3, _by_value=False):
    "Generated function: fn_chunk_react_dom_client_mjs_t2p_call_8875_7adf346a08"
    if not _by_value:
        local_t2p_l27135_58124c2bda_0 = local_t2p_l27135_58124c2bda_0._value if not local_t2p_l27135_58124c2bda_0._state else local_t2p_l27135_58124c2bda_0.get()
        local_t2p_l27136_975157adef_1 = local_t2p_l27136_975157adef_1._value if not local_t2p_l27136_975157adef_1._state else local_t2p_l27136_975157adef_1.get()
        local_t2p_l27137_50edd3390d_2 = local_t2p_l27137_50edd3390d_2._value if not local_t2p_l27137_50edd3390d_2._state else local_t2p_l27137_50edd3390d_2.get()
        local_t2p_l27138_f120f2f43a_3 = local_t2p_l27138_f120f2f43a_3._value if not local_t2p_l27138_f120f2f43a_3._state else local_t2p_l27138_f120f2f43a_3.get()
    global _linked_fn_chunk_react_dom_client_mjs_t2p_call_8875_7adf346a08, unit_51fda80c043a, unit_e3ac9d54b8f5
    if not _linked_fn_chunk_react_dom_client_mjs_t2p_call_8875_7adf346a08:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.apps.web.bootstrap.chunk_react_dom_client_9b75e67564.functions import part_f as unit_e3ac9d54b8f5
        _linked_fn_chunk_react_dom_client_mjs_t2p_call_8875_7adf346a08 = True
    try:
        value_5 = local_t2p_l27138_f120f2f43a_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l27135_58124c2bda_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l27136_975157adef_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l27137_50edd3390d_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l27138_f120f2f43a_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
        value_15 = unit_e3ac9d54b8f5.fn_chunk_react_dom_client_mjs_t2p_fn_88754__b2d06550c8(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_dom_client_mjs_t2p_call_8856_731305fb87 = False
def fn_chunk_react_dom_client_mjs_t2p_call_8856_731305fb87(state, local_t2p_l27172_1c93124ac3_0, local_t2p_l27173_7ba320d5f9_1, local_t2p_l27174_7dc1922d4b_2, local_t2p_l27175_1f5d58dd2b_3, _by_value=False):
    "Generated function: fn_chunk_react_dom_client_mjs_t2p_call_8856_731305fb87"
    if not _by_value:
        local_t2p_l27172_1c93124ac3_0 = local_t2p_l27172_1c93124ac3_0._value if not local_t2p_l27172_1c93124ac3_0._state else local_t2p_l27172_1c93124ac3_0.get()
        local_t2p_l27173_7ba320d5f9_1 = local_t2p_l27173_7ba320d5f9_1._value if not local_t2p_l27173_7ba320d5f9_1._state else local_t2p_l27173_7ba320d5f9_1.get()
        local_t2p_l27174_7dc1922d4b_2 = local_t2p_l27174_7dc1922d4b_2._value if not local_t2p_l27174_7dc1922d4b_2._state else local_t2p_l27174_7dc1922d4b_2.get()
        local_t2p_l27175_1f5d58dd2b_3 = local_t2p_l27175_1f5d58dd2b_3._value if not local_t2p_l27175_1f5d58dd2b_3._state else local_t2p_l27175_1f5d58dd2b_3.get()
    global _linked_fn_chunk_react_dom_client_mjs_t2p_call_8856_731305fb87, unit_e3ac9d54b8f5
    if not _linked_fn_chunk_react_dom_client_mjs_t2p_call_8856_731305fb87:
        from harness._translated.units.apps.web.bootstrap.chunk_react_dom_client_9b75e67564.functions import part_f as unit_e3ac9d54b8f5
        _linked_fn_chunk_react_dom_client_mjs_t2p_call_8856_731305fb87 = True
    try:
        value_5 = local_t2p_l27175_1f5d58dd2b_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l27172_1c93124ac3_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l27173_7ba320d5f9_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l27174_7dc1922d4b_2
        value_12 = unit_e3ac9d54b8f5.fn_chunk_react_dom_client_mjs_t2p_fn_88569__2b3deaad8a(state, value_6, value_8, value_10, value_11, True)
        return value_12
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_dom_client_mjs_t2p_fn_150061_21c02efde4 = False
def fn_chunk_react_dom_client_mjs_t2p_fn_150061_21c02efde4(state, local_t2p_l27285_bb2e1b72ea_0, local_t2p_l27286_41e7cd021f_1, local_t2p_l27287_3c5f5170ed_2, local_t2p_l27288_a943c5760a_3, local_t2p_l27289_49d6c9d5c1_4, local_t2p_l27290_b465bc6f4b_5, local_t2p_l27291_65dd55c53d_6, _by_value=False):
    "Generated function: fn_chunk_react_dom_client_mjs_t2p_fn_150061_21c02efde4"
    if not _by_value:
        local_t2p_l27285_bb2e1b72ea_0 = local_t2p_l27285_bb2e1b72ea_0._value if not local_t2p_l27285_bb2e1b72ea_0._state else local_t2p_l27285_bb2e1b72ea_0.get()
        local_t2p_l27290_b465bc6f4b_5 = local_t2p_l27290_b465bc6f4b_5._value if not local_t2p_l27290_b465bc6f4b_5._state else local_t2p_l27290_b465bc6f4b_5.get()
        local_t2p_l27291_65dd55c53d_6 = local_t2p_l27291_65dd55c53d_6._value if not local_t2p_l27291_65dd55c53d_6._state else local_t2p_l27291_65dd55c53d_6.get()
    global _linked_fn_chunk_react_dom_client_mjs_t2p_fn_150061_21c02efde4, unit_978244ecfe9e, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_chunk_react_dom_client_mjs_t2p_fn_150061_21c02efde4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_chunk_react_dom_client_mjs_t2p_fn_150061_21c02efde4 = True
    try:
        value_8 = local_t2p_l27285_bb2e1b72ea_0
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_8, True)
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_11 = 4194308.0
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_11,))
        value_13 = _Cell(value_12)
        value_14 = 4.0
        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_14,))
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l27290_b465bc6f4b_5
        value_18 = _Cell(value_17)
        value_19 = local_t2p_l27291_65dd55c53d_6
        value_20 = _Cell(value_19)
        value_21 = _Vector([value_13, value_16, value_18, value_20], 4)
        local_t2p_l27292_a4d570f16b_21 = _Cell(value_21)
        value_23 = local_t2p_l27292_a4d570f16b_21
        value_24 = value_23
        value_25 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_9, value_10, value_24, "mountEffectImpl", True, True)
        return value_25
        value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_26
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_dom_client_mjs_t2p_call_1502_3ccae07028 = False
def fn_chunk_react_dom_client_mjs_t2p_call_1502_3ccae07028(state, local_t2p_l27332_e8982bcb2e_0, local_t2p_l27333_4a9d1e4415_1, local_t2p_l27334_d603427072_2, local_t2p_l27335_53c4415ed6_3, local_t2p_l27336_17e8e595a2_4, local_t2p_l27337_30deada3c8_5, local_t2p_l27338_b13d84f07f_6, _by_value=False):
    "Generated function: fn_chunk_react_dom_client_mjs_t2p_call_1502_3ccae07028"
    if not _by_value:
        local_t2p_l27332_e8982bcb2e_0 = local_t2p_l27332_e8982bcb2e_0._value if not local_t2p_l27332_e8982bcb2e_0._state else local_t2p_l27332_e8982bcb2e_0.get()
        local_t2p_l27333_4a9d1e4415_1 = local_t2p_l27333_4a9d1e4415_1._value if not local_t2p_l27333_4a9d1e4415_1._state else local_t2p_l27333_4a9d1e4415_1.get()
        local_t2p_l27334_d603427072_2 = local_t2p_l27334_d603427072_2._value if not local_t2p_l27334_d603427072_2._state else local_t2p_l27334_d603427072_2.get()
        local_t2p_l27335_53c4415ed6_3 = local_t2p_l27335_53c4415ed6_3._value if not local_t2p_l27335_53c4415ed6_3._state else local_t2p_l27335_53c4415ed6_3.get()
        local_t2p_l27336_17e8e595a2_4 = local_t2p_l27336_17e8e595a2_4._value if not local_t2p_l27336_17e8e595a2_4._state else local_t2p_l27336_17e8e595a2_4.get()
        local_t2p_l27337_30deada3c8_5 = local_t2p_l27337_30deada3c8_5._value if not local_t2p_l27337_30deada3c8_5._state else local_t2p_l27337_30deada3c8_5.get()
        local_t2p_l27338_b13d84f07f_6 = local_t2p_l27338_b13d84f07f_6._value if not local_t2p_l27338_b13d84f07f_6._state else local_t2p_l27338_b13d84f07f_6.get()
    global _linked_fn_chunk_react_dom_client_mjs_t2p_call_1502_3ccae07028, unit_24c2c3ce3f75, unit_51fda80c043a
    if not _linked_fn_chunk_react_dom_client_mjs_t2p_call_1502_3ccae07028:
        from harness._translated.units.apps.web.bootstrap.chunk_react_dom_client_9b75e67564.functions import part_3 as unit_24c2c3ce3f75
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_chunk_react_dom_client_mjs_t2p_call_1502_3ccae07028 = True
    try:
        value_8 = local_t2p_l27332_e8982bcb2e_0
        value_9 = local_t2p_l27333_4a9d1e4415_1
        value_10 = local_t2p_l27334_d603427072_2
        value_11 = local_t2p_l27338_b13d84f07f_6
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l27335_53c4415ed6_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l27336_17e8e595a2_4
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l27337_30deada3c8_5
        value_18 = _Cell(value_17)
        value_19 = local_t2p_l27338_b13d84f07f_6
        value_20 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_19, 0.0, True)
        value_21 = local_t2p_l27338_b13d84f07f_6
        value_22 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_21, 1.0, True)
        value_23 = _Cell(value_22)
        value_24 = unit_24c2c3ce3f75.fn_chunk_react_dom_client_mjs_t2p_fn_150213_0ab7381ec3(state, value_8, value_9, value_10, value_12, value_14, value_16, value_18, value_20, value_23, True)
        return value_24
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_dom_client_mjs_t2p_call_1563_208af0b3e1 = False
def fn_chunk_react_dom_client_mjs_t2p_call_1563_208af0b3e1(state, local_t2p_l27853_eb9ef0bcd1_0, local_t2p_l27854_e3d745db50_1, local_t2p_l27855_ca7a1dec53_2, local_t2p_l27856_6a235d1992_3, local_t2p_l27857_96121ae6bc_4, local_t2p_l27858_b7da091ad0_5, local_t2p_l27859_9c9b298e7f_6, _by_value=False):
    "Generated function: fn_chunk_react_dom_client_mjs_t2p_call_1563_208af0b3e1"
    if not _by_value:
        local_t2p_l27853_eb9ef0bcd1_0 = local_t2p_l27853_eb9ef0bcd1_0._value if not local_t2p_l27853_eb9ef0bcd1_0._state else local_t2p_l27853_eb9ef0bcd1_0.get()
        local_t2p_l27854_e3d745db50_1 = local_t2p_l27854_e3d745db50_1._value if not local_t2p_l27854_e3d745db50_1._state else local_t2p_l27854_e3d745db50_1.get()
        local_t2p_l27855_ca7a1dec53_2 = local_t2p_l27855_ca7a1dec53_2._value if not local_t2p_l27855_ca7a1dec53_2._state else local_t2p_l27855_ca7a1dec53_2.get()
        local_t2p_l27856_6a235d1992_3 = local_t2p_l27856_6a235d1992_3._value if not local_t2p_l27856_6a235d1992_3._state else local_t2p_l27856_6a235d1992_3.get()
        local_t2p_l27857_96121ae6bc_4 = local_t2p_l27857_96121ae6bc_4._value if not local_t2p_l27857_96121ae6bc_4._state else local_t2p_l27857_96121ae6bc_4.get()
        local_t2p_l27858_b7da091ad0_5 = local_t2p_l27858_b7da091ad0_5._value if not local_t2p_l27858_b7da091ad0_5._state else local_t2p_l27858_b7da091ad0_5.get()
        local_t2p_l27859_9c9b298e7f_6 = local_t2p_l27859_9c9b298e7f_6._value if not local_t2p_l27859_9c9b298e7f_6._state else local_t2p_l27859_9c9b298e7f_6.get()
    global _linked_fn_chunk_react_dom_client_mjs_t2p_call_1563_208af0b3e1, unit_51fda80c043a, unit_b4b7c03c12ae
    if not _linked_fn_chunk_react_dom_client_mjs_t2p_call_1563_208af0b3e1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.apps.web.bootstrap.chunk_react_dom_client_9b75e67564.functions import part_7 as unit_b4b7c03c12ae
        _linked_fn_chunk_react_dom_client_mjs_t2p_call_1563_208af0b3e1 = True
    try:
        value_8 = local_t2p_l27853_eb9ef0bcd1_0
        value_9 = local_t2p_l27854_e3d745db50_1
        value_10 = local_t2p_l27855_ca7a1dec53_2
        value_11 = local_t2p_l27859_9c9b298e7f_6
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l27856_6a235d1992_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l27857_96121ae6bc_4
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l27858_b7da091ad0_5
        value_18 = _Cell(value_17)
        value_19 = local_t2p_l27859_9c9b298e7f_6
        value_20 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_19, 0.0, True)
        value_21 = local_t2p_l27859_9c9b298e7f_6
        value_22 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_21, 1.0, True)
        value_23 = unit_b4b7c03c12ae.fn_chunk_react_dom_client_mjs_t2p_fn_156335_b7e0c3b82f(state, value_8, value_9, value_10, value_12, value_14, value_16, value_18, value_20, value_22, True)
        return value_23
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_dom_client_mjs_t2p_call_3968_bba5cca303 = False
def fn_chunk_react_dom_client_mjs_t2p_call_3968_bba5cca303(state, local_t2p_l28323_e4054c9785_0, local_t2p_l28324_0fdd2fc8af_1, local_t2p_l28325_6e4c408fd5_2, local_t2p_l28326_cee0084aa6_3, local_t2p_l28327_b8f82e3e2a_4, local_t2p_l28328_1128119ebf_5, local_t2p_l28329_7a4bcb4386_6, _by_value=False):
    "Generated function: fn_chunk_react_dom_client_mjs_t2p_call_3968_bba5cca303"
    if not _by_value:
        local_t2p_l28323_e4054c9785_0 = local_t2p_l28323_e4054c9785_0._value if not local_t2p_l28323_e4054c9785_0._state else local_t2p_l28323_e4054c9785_0.get()
        local_t2p_l28324_0fdd2fc8af_1 = local_t2p_l28324_0fdd2fc8af_1._value if not local_t2p_l28324_0fdd2fc8af_1._state else local_t2p_l28324_0fdd2fc8af_1.get()
        local_t2p_l28325_6e4c408fd5_2 = local_t2p_l28325_6e4c408fd5_2._value if not local_t2p_l28325_6e4c408fd5_2._state else local_t2p_l28325_6e4c408fd5_2.get()
        local_t2p_l28326_cee0084aa6_3 = local_t2p_l28326_cee0084aa6_3._value if not local_t2p_l28326_cee0084aa6_3._state else local_t2p_l28326_cee0084aa6_3.get()
        local_t2p_l28327_b8f82e3e2a_4 = local_t2p_l28327_b8f82e3e2a_4._value if not local_t2p_l28327_b8f82e3e2a_4._state else local_t2p_l28327_b8f82e3e2a_4.get()
        local_t2p_l28328_1128119ebf_5 = local_t2p_l28328_1128119ebf_5._value if not local_t2p_l28328_1128119ebf_5._state else local_t2p_l28328_1128119ebf_5.get()
        local_t2p_l28329_7a4bcb4386_6 = local_t2p_l28329_7a4bcb4386_6._value if not local_t2p_l28329_7a4bcb4386_6._state else local_t2p_l28329_7a4bcb4386_6.get()
    global _linked_fn_chunk_react_dom_client_mjs_t2p_call_3968_bba5cca303, unit_40a76b65e193, unit_51fda80c043a
    if not _linked_fn_chunk_react_dom_client_mjs_t2p_call_3968_bba5cca303:
        from harness._translated.units.apps.web.bootstrap.chunk_react_dom_client_9b75e67564.functions import part_9 as unit_40a76b65e193
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_chunk_react_dom_client_mjs_t2p_call_3968_bba5cca303 = True
    try:
        value_8 = local_t2p_l28323_e4054c9785_0
        value_9 = local_t2p_l28324_0fdd2fc8af_1
        value_10 = local_t2p_l28325_6e4c408fd5_2
        value_11 = local_t2p_l28329_7a4bcb4386_6
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l28326_cee0084aa6_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l28327_b8f82e3e2a_4
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l28328_1128119ebf_5
        value_18 = local_t2p_l28329_7a4bcb4386_6
        value_19 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_18, 0.0, True)
        value_20 = unit_40a76b65e193.fn_chunk_react_dom_client_mjs_t2p_fn_396893_d208ee9e29(state, value_8, value_9, value_10, value_12, value_14, value_16, value_17, value_19, True)
        return value_20
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_dom_client_mjs_t2p_fn_400319_b048f4127f = False
def fn_chunk_react_dom_client_mjs_t2p_fn_400319_b048f4127f(state, local_t2p_l28459_861c65c777_0, local_t2p_l28460_2d11293bed_1, local_t2p_l28461_66c9c08472_2, local_t2p_l28462_4929a8d7e6_3, local_t2p_l28463_5b3bf75f10_4, local_t2p_l28464_92d63c049c_5, local_t2p_l28465_8e450a3d32_6, local_t2p_l28466_6cc202d304_7, local_t2p_l28467_e204c22dfd_8, local_t2p_l28468_d7032b027e_9, local_t2p_l28469_b544e5be01_10, local_t2p_l28470_b541632a02_11, _by_value=False):
    "Generated function: fn_chunk_react_dom_client_mjs_t2p_fn_400319_b048f4127f"
    if not _by_value:
        local_t2p_l28459_861c65c777_0 = local_t2p_l28459_861c65c777_0._value if not local_t2p_l28459_861c65c777_0._state else local_t2p_l28459_861c65c777_0.get()
        local_t2p_l28460_2d11293bed_1 = local_t2p_l28460_2d11293bed_1._value if not local_t2p_l28460_2d11293bed_1._state else local_t2p_l28460_2d11293bed_1.get()
        local_t2p_l28461_66c9c08472_2 = local_t2p_l28461_66c9c08472_2._value if not local_t2p_l28461_66c9c08472_2._state else local_t2p_l28461_66c9c08472_2.get()
        local_t2p_l28462_4929a8d7e6_3 = local_t2p_l28462_4929a8d7e6_3._value if not local_t2p_l28462_4929a8d7e6_3._state else local_t2p_l28462_4929a8d7e6_3.get()
        local_t2p_l28463_5b3bf75f10_4 = local_t2p_l28463_5b3bf75f10_4._value if not local_t2p_l28463_5b3bf75f10_4._state else local_t2p_l28463_5b3bf75f10_4.get()
        local_t2p_l28464_92d63c049c_5 = local_t2p_l28464_92d63c049c_5._value if not local_t2p_l28464_92d63c049c_5._state else local_t2p_l28464_92d63c049c_5.get()
        local_t2p_l28465_8e450a3d32_6 = local_t2p_l28465_8e450a3d32_6._value if not local_t2p_l28465_8e450a3d32_6._state else local_t2p_l28465_8e450a3d32_6.get()
        local_t2p_l28469_b544e5be01_10 = local_t2p_l28469_b544e5be01_10._value if not local_t2p_l28469_b544e5be01_10._state else local_t2p_l28469_b544e5be01_10.get()
    global _linked_fn_chunk_react_dom_client_mjs_t2p_fn_400319_b048f4127f, unit_3d0c4d3b503e, unit_51fda80c043a, unit_58f9b655bc45, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_cffcc7664ef6, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_chunk_react_dom_client_mjs_t2p_fn_400319_b048f4127f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import bitwise_5023304fae as unit_58f9b655bc45
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from harness._translated.units.apps.web.bootstrap.chunk_react_dom_client_9b75e67564 import types as unit_cffcc7664ef6
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_chunk_react_dom_client_mjs_t2p_fn_400319_b048f4127f = True
    try:
        value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "parentHostFiber", True, True)
        local_t2p_l28471_c9893e1d94_13 = value_13
        value_15 = local_t2p_l28471_c9893e1d94_13
        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_17 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_15, value_16, True)
        value_18 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "children", True, True)
        local_t2p_l28472_39cabb7fc0_18 = value_18
        value_20 = local_t2p_l28472_39cabb7fc0_18
        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_22 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_20, value_21, True)
        value_23 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "parentHostInstance", True, True)
        local_t2p_l28473_f25a290b49_23 = value_23
        value_25 = local_t2p_l28473_f25a290b49_23
        value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_27 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_25, value_26, True)
        value_28 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "result", True, True)
        local_t2p_l28474_e144172170_28 = value_28
        value_30 = local_t2p_l28474_e144172170_28
        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_32 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_30, value_31, True)
        value_33 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "parentHostInstanceFromDOM", True, True)
        local_t2p_l28475_edcba96aa2_33 = value_33
        value_35 = local_t2p_l28475_edcba96aa2_33
        value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_37 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_35, value_36, True)
        value_38 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "firstResult", True, True)
        local_t2p_l28476_63f9ab9e17_38 = value_38
        value_40 = local_t2p_l28476_63f9ab9e17_38
        value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_42 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_40, value_41, True)
        value_43 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "lastResult", True, True)
        local_t2p_l28477_6add7226d2_43 = value_43
        value_45 = local_t2p_l28477_6add7226d2_43
        value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_47 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_45, value_46, True)
        value_48 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "otherNodeIsWithinFirstOrLastChild", True, True)
        local_t2p_l28478_02a4f51049_48 = value_48
        value_50 = local_t2p_l28478_02a4f51049_48
        value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_52 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_50, value_51, True)
        value_53 = local_t2p_l28471_c9893e1d94_13
        value_54 = local_t2p_l28460_2d11293bed_1
        value_55 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_54, True)
        value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_57 = local_t2p_l28469_b544e5be01_10
        value_58 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_57, "_fragmentFiber", True)
        value_59 = _Cell(value_58)
        value_60 = _Vector([value_59], 1)
        local_t2p_l28479_b6c21202d1_60 = _Cell(value_60)
        value_62 = local_t2p_l28479_b6c21202d1_60
        value_63 = value_62
        value_64 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_55, value_56, value_63, "getFragmentParentInstanceOrContainerFiber", True, True)
        value_65 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_53, value_64, True)
        value_66 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        value_67 = local_t2p_l28471_c9893e1d94_13
        value_68 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_67, True)
        value_69 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_66, value_68, True)
        value_70 = value_69
        value_71 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_70,))
        value_72 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_71, True)
        if value_72:
            value_73 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Node", True, True)
            value_74 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_73, "DOCUMENT_POSITION_DISCONNECTED", True)
            raise _Return(value_74)
        else:
            pass
        value_75 = local_t2p_l28472_39cabb7fc0_18
        value_76 = _Vector([], 0)
        local_t2p_l28480_a8d5c1f32f_76 = _Cell(value_76)
        value_78 = local_t2p_l28480_a8d5c1f32f_76
        value_79 = value_78
        value_80 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_79, True)
        value_81 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_75, value_80, True)
        value_82 = local_t2p_l28459_861c65c777_0
        value_83 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_82, True)
        value_84 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_85 = local_t2p_l28469_b544e5be01_10
        value_86 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_85, "_fragmentFiber", True)
        value_87 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_86, "child", True)
        value_88 = _Cell(value_87)
        value_89 = 1.0
        value_90 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_89,))
        value_91 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_90, True)
        value_92 = not (value_91)
        value_93 = value_92
        value_94 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_93,))
        value_95 = _Cell(value_94)
        value_96 = local_t2p_l28464_92d63c049c_5
        value_97 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_96, True)
        value_98 = _Cell(value_97)
        value_99 = local_t2p_l28472_39cabb7fc0_18
        value_100 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_99, True)
        value_101 = _Cell(value_100)
        value_102 = 0.0
        value_103 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_102,))
        value_104 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_105 = value_104
        value_106 = _Cell(value_105)
        value_107 = 0.0
        value_108 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_107,))
        value_109 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_110 = value_109
        value_111 = _Cell(value_110)
        value_112 = _Vector([value_88, value_95, value_98, value_101, value_106, value_111], 6)
        local_t2p_l28481_9ff4e5efa9_112 = _Cell(value_112)
        value_114 = local_t2p_l28481_9ff4e5efa9_112
        value_115 = value_114
        value_116 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_83, value_84, value_115, "traverseVisibleInstancesAndTextInstances", True, True)
        value_117 = local_t2p_l28473_f25a290b49_23
        value_118 = local_t2p_l28463_5b3bf75f10_4
        value_119 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_118, True)
        value_120 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_121 = local_t2p_l28471_c9893e1d94_13
        value_122 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_121, True)
        value_123 = _Cell(value_122)
        value_124 = _Vector([value_123], 1)
        local_t2p_l28482_7f9abfb125_124 = _Cell(value_124)
        value_126 = local_t2p_l28482_7f9abfb125_124
        value_127 = value_126
        value_128 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_119, value_120, value_127, "getInstanceFromHostFiber", True, True)
        value_129 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_117, value_128, True)
        value_130 = 0.0
        value_131 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_130,))
        value_132 = local_t2p_l28472_39cabb7fc0_18
        value_133 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_132, True)
        value_134 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_133, "length", True)
        value_135 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_131, value_134, True)
        value_136 = value_135
        value_137 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_136,))
        value_138 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_137, True)
        if value_138:
            value_139 = local_t2p_l28473_f25a290b49_23
            value_140 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_139, True)
            local_t2p_l28483_35b862d3b7_140 = value_140
            value_142 = local_t2p_l28472_39cabb7fc0_18
            value_143 = local_t2p_l28483_35b862d3b7_140
            value_144 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_142, value_143, True)
            value_145 = local_t2p_l28483_35b862d3b7_140
            value_146 = value_145
            value_147 = value_146
            value_148 = local_t2p_l28461_66c9c08472_2
            value_149 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_148, True)
            value_150 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_151 = local_t2p_l28469_b544e5be01_10
            value_152 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_151, "_fragmentFiber", True)
            value_153 = _Cell(value_152)
            value_154 = _Vector([value_153], 1)
            local_t2p_l28484_d6b1904582_154 = _Cell(value_154)
            value_156 = local_t2p_l28484_d6b1904582_154
            value_157 = value_156
            value_158 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_149, value_150, value_157, "fiberIsPortaledIntoHost", True, True)
            value_159 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_158, True)
            if value_159:
                value_160 = None
                try:
                    try:
                        def value_162():
                            nonlocal local_t2p_l28459_861c65c777_0, local_t2p_l28460_2d11293bed_1, local_t2p_l28461_66c9c08472_2, local_t2p_l28462_4929a8d7e6_3, local_t2p_l28463_5b3bf75f10_4, local_t2p_l28464_92d63c049c_5, local_t2p_l28465_8e450a3d32_6, local_t2p_l28469_b544e5be01_10
                            value_163 = local_t2p_l28469_b544e5be01_10
                            value_164 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_163, "_fragmentFiber", True)
                            value_165 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_164, "return", True)
                            local_t2p_l28485_091f575307_165 = value_165
                            value_167 = local_t2p_l28471_c9893e1d94_13
                            value_168 = local_t2p_l28485_091f575307_165
                            value_169 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_167, value_168, True)
                            value_170 = local_t2p_l28485_091f575307_165
                            value_171 = value_170
                            value_172 = value_171
                            while True:
                                value_173 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                value_174 = local_t2p_l28471_c9893e1d94_13
                                value_175 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_174, True)
                                value_176 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_173, value_175, True)
                                value_177 = not (value_176)
                                value_178 = value_177
                                value_179 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_178,))
                                value_180 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_179, True)
                                value_181 = value_180
                                if not value_181:
                                    break
                                try:
                                    value_182 = 4.0
                                    value_183 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_182,))
                                    value_184 = local_t2p_l28471_c9893e1d94_13
                                    value_185 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_184, True)
                                    value_186 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_185, "tag", True)
                                    value_187 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_183, value_186, True)
                                    value_188 = value_187
                                    value_189 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_188,))
                                    value_190 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_189, True)
                                    if value_190:
                                        value_191 = local_t2p_l28471_c9893e1d94_13
                                        value_192 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_191, True)
                                        value_193 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_192, "stateNode", True)
                                        value_194 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_193, "containerInfo", True)
                                        local_t2p_l28486_7bf6181bd1_194 = value_194
                                        value_196 = local_t2p_l28471_c9893e1d94_13
                                        value_197 = local_t2p_l28486_7bf6181bd1_194
                                        value_198 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_196, value_197, True)
                                        value_199 = local_t2p_l28486_7bf6181bd1_194
                                        value_200 = value_199
                                        value_201 = value_200
                                        value_202 = unit_cffcc7664ef6.Type_chunk_react_dom_client_mjs_t2p_label_bre_dc4ef92c3b._empty_0
                                        raise _Thrown("_exception_afc4dae1b48086", value_202, True)
                                    else:
                                        pass
                                    value_203 = 3.0
                                    value_204 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_203,))
                                    value_205 = local_t2p_l28471_c9893e1d94_13
                                    value_206 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_205, True)
                                    value_207 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_206, "tag", True)
                                    value_208 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_204, value_207, True)
                                    value_209 = value_208
                                    value_210 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_209,))
                                    local_t2p_l28487_f819ba4222_210 = _Cell(value_210)
                                    while True:
                                        value_212 = True
                                        if not value_212:
                                            break
                                        try:
                                            def value_213():
                                                nonlocal local_t2p_l28459_861c65c777_0, local_t2p_l28460_2d11293bed_1, local_t2p_l28461_66c9c08472_2, local_t2p_l28462_4929a8d7e6_3, local_t2p_l28463_5b3bf75f10_4, local_t2p_l28464_92d63c049c_5, local_t2p_l28465_8e450a3d32_6, local_t2p_l28469_b544e5be01_10
                                                value_214 = local_t2p_l28487_f819ba4222_210._value if not local_t2p_l28487_f819ba4222_210._state else local_t2p_l28487_f819ba4222_210.get()
                                                value_215 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_214, True)
                                                value_216 = not (value_215)
                                                if value_216:
                                                    value_217 = 5.0
                                                    value_218 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_217,))
                                                    value_219 = local_t2p_l28471_c9893e1d94_13
                                                    value_220 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_219, True)
                                                    value_221 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_220, "tag", True)
                                                    value_222 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_218, value_221, True)
                                                    value_223 = value_222
                                                    value_224 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_223,))
                                                    local_t2p_l28487_f819ba4222_210._value = value_224
                                                    local_t2p_l28487_f819ba4222_210._state = 0
                                                else:
                                                    raise _Break()
                                                value_225 = local_t2p_l28487_f819ba4222_210._value if not local_t2p_l28487_f819ba4222_210._state else local_t2p_l28487_f819ba4222_210.get()
                                                value_226 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_225, True)
                                                value_227 = not (value_226)
                                                if value_227:
                                                    value_228 = 27.0
                                                    value_229 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_228,))
                                                    value_230 = local_t2p_l28471_c9893e1d94_13
                                                    value_231 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_230, True)
                                                    value_232 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_231, "tag", True)
                                                    value_233 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_229, value_232, True)
                                                    value_234 = value_233
                                                    value_235 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_234,))
                                                    local_t2p_l28487_f819ba4222_210._value = value_235
                                                    local_t2p_l28487_f819ba4222_210._state = 0
                                                else:
                                                    raise _Break()
                                                raise _Break()
                                            value_213()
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
                                    value_236 = local_t2p_l28487_f819ba4222_210._value if not local_t2p_l28487_f819ba4222_210._state else local_t2p_l28487_f819ba4222_210.get()
                                    value_237 = value_236
                                    value_238 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_237, True)
                                    if value_238:
                                        raise _Break()
                                    else:
                                        pass
                                    value_239 = local_t2p_l28471_c9893e1d94_13
                                    value_240 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_239, True)
                                    value_241 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_240, "return", True)
                                    local_t2p_l28488_00b8e2488f_241 = value_241
                                    value_243 = local_t2p_l28471_c9893e1d94_13
                                    value_244 = local_t2p_l28488_00b8e2488f_241
                                    value_245 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_243, value_244, True)
                                    value_246 = local_t2p_l28488_00b8e2488f_241
                                    value_247 = value_246
                                    value_248 = value_247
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
                            value_249 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                            local_t2p_l28489_482e3ce783_249 = value_249
                            value_251 = local_t2p_l28471_c9893e1d94_13
                            value_252 = local_t2p_l28489_482e3ce783_249
                            value_253 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_251, value_252, True)
                            value_254 = local_t2p_l28489_482e3ce783_249
                            value_255 = value_254
                            value_256 = value_255
                        value_162()
                    except _Thrown as value_161:
                        if value_161.type_key == "_exception_afc4dae1b48086":
                            local_t2p_l28490_cd1bfb0768_256 = _Cell(value_161.value)
                        else:
                            raise
                except BaseException as value_161:
                    value_160 = value_161
                if not isinstance(value_160, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_160):
                            pass
                    except BaseException as value_161:
                        value_160 = value_161
                if value_160 is not None:
                    raise value_160
                value_258 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                value_259 = _Cell(value_258)
                value_260 = local_t2p_l28471_c9893e1d94_13
                value_261 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_260, True)
                value_262 = _Cell(value_261)
                value_263 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsLooseEqual_118140____381cfa57de(state, value_259, value_262)
                value_264 = not (value_263)
                value_265 = value_264
                value_266 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_265,))
                local_t2p_l28491_c65173e78e_266 = value_266
                value_268 = local_t2p_l28491_c65173e78e_266
                value_269 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_268, True)
                if value_269:
                    def value_271():
                        nonlocal local_t2p_l28459_861c65c777_0, local_t2p_l28460_2d11293bed_1, local_t2p_l28461_66c9c08472_2, local_t2p_l28462_4929a8d7e6_3, local_t2p_l28463_5b3bf75f10_4, local_t2p_l28464_92d63c049c_5, local_t2p_l28465_8e450a3d32_6, local_t2p_l28469_b544e5be01_10
                        value_272 = local_t2p_l28471_c9893e1d94_13
                        value_273 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_272, True)
                        local_t2p_l28492_7c29cbad8f_273 = value_273
                        value_275 = local_t2p_l28472_39cabb7fc0_18
                        value_276 = local_t2p_l28492_7c29cbad8f_273
                        value_277 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_275, value_276, True)
                        value_278 = local_t2p_l28492_7c29cbad8f_273
                        value_279 = value_278
                        value_280 = value_279
                        return value_280
                    value_281 = value_271()
                    value_270 = value_281
                else:
                    value_282 = local_t2p_l28491_c65173e78e_266
                    value_270 = value_282
                value_283 = value_270
            else:
                pass
            value_284 = local_t2p_l28469_b544e5be01_10
            value_285 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_284, "_fragmentFiber", True)
            local_t2p_l28493_e4804a3bb7_285 = value_285
            value_287 = local_t2p_l28471_c9893e1d94_13
            value_288 = local_t2p_l28493_e4804a3bb7_285
            value_289 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_287, value_288, True)
            value_290 = local_t2p_l28493_e4804a3bb7_285
            value_291 = value_290
            value_292 = value_291
            value_293 = local_t2p_l28474_e144172170_28
            value_294 = local_t2p_l28472_39cabb7fc0_18
            value_295 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_294, True)
            local_t2p_l28494_8bb9a86ea7_295 = value_295
            value_297 = local_t2p_l28494_8bb9a86ea7_295
            value_298 = "compareDocumentPosition"
            value_299 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_298,))
            value_300 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_297, value_299, True)
            local_t2p_l28495_c801a1fb5f_300 = value_300
            value_302 = local_t2p_l28494_8bb9a86ea7_295
            value_303 = local_t2p_l28495_c801a1fb5f_300
            value_304 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_302, value_303, True)
            local_t2p_l28496_04d6090255_304 = value_304
            value_306 = local_t2p_l28496_04d6090255_304
            value_307 = local_t2p_l28494_8bb9a86ea7_295
            value_308 = local_t2p_l28495_c801a1fb5f_300
            def value_309():
                nonlocal local_t2p_l28459_861c65c777_0, local_t2p_l28460_2d11293bed_1, local_t2p_l28461_66c9c08472_2, local_t2p_l28462_4929a8d7e6_3, local_t2p_l28463_5b3bf75f10_4, local_t2p_l28464_92d63c049c_5, local_t2p_l28465_8e450a3d32_6, local_t2p_l28469_b544e5be01_10
                value_310 = local_t2p_l28470_b541632a02_11._value if not local_t2p_l28470_b541632a02_11._state else local_t2p_l28470_b541632a02_11.get()
                value_311 = _Cell(value_310)
                value_312 = _Vector([value_311], 1)
                local_t2p_l28497_5b53d6b3e1_312 = _Cell(value_312)
                value_314 = local_t2p_l28497_5b53d6b3e1_312
                value_315 = value_314
                return value_315
            value_316 = value_309()
            value_317 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_306, value_307, value_308, value_316, True)
            value_318 = value_317
            local_t2p_l28498_72b714c92f_318 = value_318
            value_320 = local_t2p_l28473_f25a290b49_23
            value_321 = local_t2p_l28498_72b714c92f_318
            value_322 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_320, value_321, True)
            value_323 = local_t2p_l28498_72b714c92f_318
            value_324 = value_323
            value_325 = value_324
            value_326 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_293, value_325, True)
            value_327 = local_t2p_l28472_39cabb7fc0_18
            value_328 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_327, True)
            value_329 = local_t2p_l28470_b541632a02_11._value if not local_t2p_l28470_b541632a02_11._state else local_t2p_l28470_b541632a02_11.get()
            value_330 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_328, value_329, True)
            value_331 = value_330
            value_332 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_331,))
            value_333 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_332, True)
            if value_333:
                value_335 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Node", True, True)
                value_336 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_335, "DOCUMENT_POSITION_CONTAINS", True)
                local_t2p_l28499_45f5537dbc_336 = value_336
                value_338 = local_t2p_l28474_e144172170_28
                value_339 = local_t2p_l28499_45f5537dbc_336
                value_340 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_338, value_339, True)
                value_341 = local_t2p_l28499_45f5537dbc_336
                value_342 = value_341
                value_343 = value_342
                value_334 = value_343
            else:
                value_344 = local_t2p_l28473_f25a290b49_23
                value_345 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_344, True)
                value_346 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Node", True, True)
                value_347 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_346, "DOCUMENT_POSITION_CONTAINED_BY", True)
                value_348 = unit_58f9b655bc45.fn_t2p_rt_bitwise_ts_jsBitAnd_1337____61b94accd7(state, value_345, value_347, True)
                local_t2p_l28500_83b50fcc22_348 = value_348
                value_350 = local_t2p_l28500_83b50fcc22_348
                value_351 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_350, True)
                if value_351:
                    def value_353():
                        nonlocal local_t2p_l28459_861c65c777_0, local_t2p_l28460_2d11293bed_1, local_t2p_l28461_66c9c08472_2, local_t2p_l28462_4929a8d7e6_3, local_t2p_l28463_5b3bf75f10_4, local_t2p_l28464_92d63c049c_5, local_t2p_l28465_8e450a3d32_6, local_t2p_l28469_b544e5be01_10
                        value_354 = local_t2p_l28462_4929a8d7e6_3
                        value_355 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_354, True)
                        value_356 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        value_357 = local_t2p_l28471_c9893e1d94_13
                        value_358 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_357, True)
                        value_359 = _Cell(value_358)
                        value_360 = _Vector([value_359], 1)
                        local_t2p_l28501_6df63c3cfa_360 = _Cell(value_360)
                        value_362 = local_t2p_l28501_6df63c3cfa_360
                        value_363 = value_362
                        value_364 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_355, value_356, value_363, "getFragmentInstanceOrTextInstanceSiblings", True, True)
                        value_365 = 1.0
                        value_366 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_365,))
                        value_367 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_364, value_366, True)
                        local_t2p_l28502_2a4082f101_367 = value_367
                        value_369 = local_t2p_l28472_39cabb7fc0_18
                        value_370 = local_t2p_l28502_2a4082f101_367
                        value_371 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_369, value_370, True)
                        value_372 = local_t2p_l28502_2a4082f101_367
                        value_373 = value_372
                        value_374 = value_373
                        return value_374
                    value_375 = value_353()
                    value_376 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                    value_377 = local_t2p_l28472_39cabb7fc0_18
                    value_378 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_377, True)
                    value_379 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_376, value_378, True)
                    value_380 = value_379
                    value_381 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_380,))
                    value_382 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_381, True)
                    if value_382:
                        def value_384():
                            nonlocal local_t2p_l28459_861c65c777_0, local_t2p_l28460_2d11293bed_1, local_t2p_l28461_66c9c08472_2, local_t2p_l28462_4929a8d7e6_3, local_t2p_l28463_5b3bf75f10_4, local_t2p_l28464_92d63c049c_5, local_t2p_l28465_8e450a3d32_6, local_t2p_l28469_b544e5be01_10
                            value_385 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Node", True, True)
                            value_386 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_385, "DOCUMENT_POSITION_PRECEDING", True)
                            local_t2p_l28503_a6589a492c_386 = value_386
                            value_388 = local_t2p_l28474_e144172170_28
                            value_389 = local_t2p_l28503_a6589a492c_386
                            value_390 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_388, value_389, True)
                            value_391 = local_t2p_l28503_a6589a492c_386
                            value_392 = value_391
                            value_393 = value_392
                            return value_393
                        value_394 = value_384()
                        value_383 = value_394
                    else:
                        def value_395():
                            nonlocal local_t2p_l28459_861c65c777_0, local_t2p_l28460_2d11293bed_1, local_t2p_l28461_66c9c08472_2, local_t2p_l28462_4929a8d7e6_3, local_t2p_l28463_5b3bf75f10_4, local_t2p_l28464_92d63c049c_5, local_t2p_l28465_8e450a3d32_6, local_t2p_l28469_b544e5be01_10
                            value_396 = local_t2p_l28463_5b3bf75f10_4
                            value_397 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_396, True)
                            value_398 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            value_399 = local_t2p_l28472_39cabb7fc0_18
                            value_400 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_399, True)
                            value_401 = _Cell(value_400)
                            value_402 = _Vector([value_401], 1)
                            local_t2p_l28504_22c657d9ca_402 = _Cell(value_402)
                            value_404 = local_t2p_l28504_22c657d9ca_402
                            value_405 = value_404
                            value_406 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_397, value_398, value_405, "getInstanceFromHostFiber", True, True)
                            local_t2p_l28505_789567a862_406 = value_406
                            value_408 = local_t2p_l28505_789567a862_406
                            value_409 = "compareDocumentPosition"
                            value_410 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_409,))
                            value_411 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_408, value_410, True)
                            local_t2p_l28506_b8f22852c3_411 = value_411
                            value_413 = local_t2p_l28505_789567a862_406
                            value_414 = local_t2p_l28506_b8f22852c3_411
                            value_415 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_413, value_414, True)
                            local_t2p_l28507_a29ca40653_415 = value_415
                            value_417 = local_t2p_l28507_a29ca40653_415
                            value_418 = local_t2p_l28505_789567a862_406
                            value_419 = local_t2p_l28506_b8f22852c3_411
                            value_420 = local_t2p_l28470_b541632a02_11._value if not local_t2p_l28470_b541632a02_11._state else local_t2p_l28470_b541632a02_11.get()
                            value_421 = _Cell(value_420)
                            value_422 = _Vector([value_421], 1)
                            local_t2p_l28508_24bfbaeab1_422 = _Cell(value_422)
                            value_424 = local_t2p_l28508_24bfbaeab1_422
                            value_425 = value_424
                            value_426 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_417, value_418, value_419, value_425, True)
                            value_427 = value_426
                            local_t2p_l28509_ce5c4bbc39_427 = value_427
                            value_429 = local_t2p_l28509_ce5c4bbc39_427
                            local_t2p_l28470_b541632a02_11._value = value_429
                            local_t2p_l28470_b541632a02_11._state = 0
                            value_430 = local_t2p_l28509_ce5c4bbc39_427
                            value_431 = value_430
                            value_432 = value_431
                            value_433 = 0.0
                            value_434 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_433,))
                            value_435 = local_t2p_l28470_b541632a02_11._value if not local_t2p_l28470_b541632a02_11._state else local_t2p_l28470_b541632a02_11.get()
                            value_436 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_434, value_435, True)
                            value_437 = value_436
                            value_438 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_437,))
                            local_t2p_l28510_df357f7f69_438 = value_438
                            value_440 = local_t2p_l28510_df357f7f69_438
                            value_441 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_440, True)
                            if value_441:
                                value_443 = local_t2p_l28510_df357f7f69_438
                                value_442 = value_443
                            else:
                                value_444 = local_t2p_l28470_b541632a02_11._value if not local_t2p_l28470_b541632a02_11._state else local_t2p_l28470_b541632a02_11.get()
                                value_445 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Node", True, True)
                                value_446 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_445, "DOCUMENT_POSITION_FOLLOWING", True)
                                value_447 = unit_58f9b655bc45.fn_t2p_rt_bitwise_ts_jsBitAnd_1337____61b94accd7(state, value_444, value_446, True)
                                value_442 = value_447
                            value_448 = value_442
                            value_449 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_448, True)
                            if value_449:
                                value_451 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Node", True, True)
                                value_452 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_451, "DOCUMENT_POSITION_FOLLOWING", True)
                                value_450 = value_452
                            else:
                                value_453 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Node", True, True)
                                value_454 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_453, "DOCUMENT_POSITION_PRECEDING", True)
                                value_450 = value_454
                            local_t2p_l28511_1bdc4471e0_454 = value_450
                            value_456 = local_t2p_l28474_e144172170_28
                            value_457 = local_t2p_l28511_1bdc4471e0_454
                            value_458 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_456, value_457, True)
                            value_459 = local_t2p_l28511_1bdc4471e0_454
                            value_460 = value_459
                            value_461 = value_460
                            value_462 = value_461
                            return value_462
                        value_463 = value_395()
                        value_383 = value_463
                    value_464 = value_383
                    value_352 = value_464
                else:
                    value_465 = local_t2p_l28500_83b50fcc22_348
                    value_352 = value_465
                value_466 = value_352
                value_334 = value_466
            value_467 = local_t2p_l28474_e144172170_28
            value_468 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_467, "result", True)
            local_t2p_l28512_eb33ca5179_468 = value_468
            value_470 = local_t2p_l28512_eb33ca5179_468
            value_471 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Node", True, True)
            value_472 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_471, "DOCUMENT_POSITION_IMPLEMENTATION_SPECIFIC", True)
            value_473 = unit_58f9b655bc45.fn_t2p_rt_bitwise_ts_jsBitOr_1703____205d549434(state, value_470, value_472, True)
            local_t2p_l28513_492fb881d3_473 = value_473
            value_475 = local_t2p_l28474_e144172170_28
            value_476 = local_t2p_l28513_492fb881d3_473
            value_477 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_475, value_476, True)
            value_478 = local_t2p_l28513_492fb881d3_473
            value_479 = value_478
            value_480 = value_479
            value_481 = value_480
            raise _Return(value_481)
        else:
            pass
        value_482 = local_t2p_l28463_5b3bf75f10_4
        value_483 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_482, True)
        value_484 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_485 = local_t2p_l28472_39cabb7fc0_18
        value_486 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_485, True)
        value_487 = 0.0
        value_488 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_487,))
        value_489 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_486, value_488, True)
        value_490 = _Cell(value_489)
        value_491 = _Vector([value_490], 1)
        local_t2p_l28514_e6af51693a_491 = _Cell(value_491)
        value_493 = local_t2p_l28514_e6af51693a_491
        value_494 = value_493
        value_495 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_483, value_484, value_494, "getInstanceFromHostFiber", True, True)
        local_t2p_l28515_c757bcb987_495 = value_495
        value_497 = local_t2p_l28471_c9893e1d94_13
        value_498 = local_t2p_l28515_c757bcb987_495
        value_499 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_497, value_498, True)
        value_500 = local_t2p_l28515_c757bcb987_495
        value_501 = value_500
        value_502 = value_501
        value_503 = local_t2p_l28463_5b3bf75f10_4
        value_504 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_503, True)
        value_505 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_506 = local_t2p_l28472_39cabb7fc0_18
        value_507 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_506, True)
        value_508 = local_t2p_l28472_39cabb7fc0_18
        value_509 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_508, True)
        value_510 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_509, "length", True)
        value_511 = 1.0
        value_512 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_511,))
        value_513 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSubtract_370274____164f16eac9(state, value_510, value_512, True)
        value_514 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_507, value_513, True)
        value_515 = _Cell(value_514)
        value_516 = _Vector([value_515], 1)
        local_t2p_l28516_d1acd1f93c_516 = _Cell(value_516)
        value_518 = local_t2p_l28516_d1acd1f93c_516
        value_519 = value_518
        value_520 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_504, value_505, value_519, "getInstanceFromHostFiber", True, True)
        local_t2p_l28517_964a5de290_520 = value_520
        value_522 = local_t2p_l28474_e144172170_28
        value_523 = local_t2p_l28517_964a5de290_520
        value_524 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_522, value_523, True)
        value_525 = local_t2p_l28517_964a5de290_520
        value_526 = value_525
        value_527 = value_526
        value_528 = local_t2p_l28475_edcba96aa2_33
        value_529 = local_t2p_l28461_66c9c08472_2
        value_530 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_529, True)
        value_531 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_532 = local_t2p_l28469_b544e5be01_10
        value_533 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_532, "_fragmentFiber", True)
        value_534 = _Cell(value_533)
        value_535 = _Vector([value_534], 1)
        local_t2p_l28518_c167d52d15_535 = _Cell(value_535)
        value_537 = local_t2p_l28518_c167d52d15_535
        value_538 = value_537
        value_539 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_530, value_531, value_538, "fiberIsPortaledIntoHost", True, True)
        value_540 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_539, True)
        if value_540:
            value_542 = local_t2p_l28471_c9893e1d94_13
            value_543 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_542, True)
            value_544 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_543, "parentElement", True)
            value_541 = value_544
        else:
            value_545 = local_t2p_l28473_f25a290b49_23
            value_546 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_545, True)
            value_541 = value_546
        value_547 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_528, value_541, True)
        value_548 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        value_549 = _Cell(value_548)
        value_550 = local_t2p_l28475_edcba96aa2_33
        value_551 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_550, True)
        value_552 = _Cell(value_551)
        value_553 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsLooseEqual_118140____381cfa57de(state, value_549, value_552)
        value_554 = value_553
        value_555 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_554,))
        value_556 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_555, True)
        if value_556:
            value_557 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Node", True, True)
            value_558 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_557, "DOCUMENT_POSITION_DISCONNECTED", True)
            raise _Return(value_558)
        else:
            pass
        value_559 = local_t2p_l28475_edcba96aa2_33
        value_560 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_559, True)
        local_t2p_l28519_6886629fd8_560 = value_560
        value_562 = local_t2p_l28519_6886629fd8_560
        value_563 = "compareDocumentPosition"
        value_564 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_563,))
        value_565 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_562, value_564, True)
        local_t2p_l28520_76b4a627d3_565 = value_565
        value_567 = local_t2p_l28519_6886629fd8_560
        value_568 = local_t2p_l28520_76b4a627d3_565
        value_569 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_567, value_568, True)
        local_t2p_l28521_2ad4f42b3b_569 = value_569
        value_571 = local_t2p_l28521_2ad4f42b3b_569
        value_572 = local_t2p_l28519_6886629fd8_560
        value_573 = local_t2p_l28520_76b4a627d3_565
        value_574 = local_t2p_l28471_c9893e1d94_13
        value_575 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_574, True)
        value_576 = _Cell(value_575)
        value_577 = _Vector([value_576], 1)
        local_t2p_l28522_3fae3fa16f_577 = _Cell(value_577)
        value_579 = local_t2p_l28522_3fae3fa16f_577
        value_580 = value_579
        value_581 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_571, value_572, value_573, value_580, True)
        value_582 = value_581
        value_583 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Node", True, True)
        value_584 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_583, "DOCUMENT_POSITION_CONTAINED_BY", True)
        value_585 = unit_58f9b655bc45.fn_t2p_rt_bitwise_ts_jsBitAnd_1337____61b94accd7(state, value_582, value_584, True)
        local_t2p_l28523_01bd6d60dc_585 = value_585
        value_587 = local_t2p_l28473_f25a290b49_23
        value_588 = local_t2p_l28523_01bd6d60dc_585
        value_589 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_587, value_588, True)
        value_590 = local_t2p_l28523_01bd6d60dc_585
        value_591 = value_590
        value_592 = value_591
        value_593 = local_t2p_l28475_edcba96aa2_33
        value_594 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_593, True)
        local_t2p_l28524_72bf115395_594 = value_594
        value_596 = local_t2p_l28524_72bf115395_594
        value_597 = "compareDocumentPosition"
        value_598 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_597,))
        value_599 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_596, value_598, True)
        local_t2p_l28525_80c4d8c75c_599 = value_599
        value_601 = local_t2p_l28524_72bf115395_594
        value_602 = local_t2p_l28525_80c4d8c75c_599
        value_603 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_601, value_602, True)
        local_t2p_l28526_2512c3e6e3_603 = value_603
        value_605 = local_t2p_l28526_2512c3e6e3_603
        value_606 = local_t2p_l28524_72bf115395_594
        value_607 = local_t2p_l28525_80c4d8c75c_599
        value_608 = local_t2p_l28474_e144172170_28
        value_609 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_608, True)
        value_610 = _Cell(value_609)
        value_611 = _Vector([value_610], 1)
        local_t2p_l28527_146da13db5_611 = _Cell(value_611)
        value_613 = local_t2p_l28527_146da13db5_611
        value_614 = value_613
        value_615 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_605, value_606, value_607, value_614, True)
        value_616 = value_615
        value_617 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Node", True, True)
        value_618 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_617, "DOCUMENT_POSITION_CONTAINED_BY", True)
        value_619 = unit_58f9b655bc45.fn_t2p_rt_bitwise_ts_jsBitAnd_1337____61b94accd7(state, value_616, value_618, True)
        local_t2p_l28528_f190709dc3_619 = value_619
        value_621 = local_t2p_l28475_edcba96aa2_33
        value_622 = local_t2p_l28528_f190709dc3_619
        value_623 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_621, value_622, True)
        value_624 = local_t2p_l28528_f190709dc3_619
        value_625 = value_624
        value_626 = value_625
        value_627 = local_t2p_l28476_63f9ab9e17_38
        value_628 = local_t2p_l28471_c9893e1d94_13
        value_629 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_628, True)
        local_t2p_l28529_6f51c619c1_629 = value_629
        value_631 = local_t2p_l28529_6f51c619c1_629
        value_632 = "compareDocumentPosition"
        value_633 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_632,))
        value_634 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_631, value_633, True)
        local_t2p_l28530_db3d46cdb0_634 = value_634
        value_636 = local_t2p_l28529_6f51c619c1_629
        value_637 = local_t2p_l28530_db3d46cdb0_634
        value_638 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_636, value_637, True)
        local_t2p_l28531_32a2d7340f_638 = value_638
        value_640 = local_t2p_l28531_32a2d7340f_638
        value_641 = local_t2p_l28529_6f51c619c1_629
        value_642 = local_t2p_l28530_db3d46cdb0_634
        value_643 = local_t2p_l28470_b541632a02_11._value if not local_t2p_l28470_b541632a02_11._state else local_t2p_l28470_b541632a02_11.get()
        value_644 = _Cell(value_643)
        value_645 = _Vector([value_644], 1)
        local_t2p_l28532_8878172d65_645 = _Cell(value_645)
        value_647 = local_t2p_l28532_8878172d65_645
        value_648 = value_647
        value_649 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_640, value_641, value_642, value_648, True)
        value_650 = value_649
        value_651 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_627, value_650, True)
        value_652 = local_t2p_l28477_6add7226d2_43
        value_653 = local_t2p_l28474_e144172170_28
        value_654 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_653, True)
        local_t2p_l28533_a6e533e9f5_654 = value_654
        value_656 = local_t2p_l28533_a6e533e9f5_654
        value_657 = "compareDocumentPosition"
        value_658 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_657,))
        value_659 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_656, value_658, True)
        local_t2p_l28534_a016ab7d64_659 = value_659
        value_661 = local_t2p_l28533_a6e533e9f5_654
        value_662 = local_t2p_l28534_a016ab7d64_659
        value_663 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_661, value_662, True)
        local_t2p_l28535_806e47dfd4_663 = value_663
        value_665 = local_t2p_l28535_806e47dfd4_663
        value_666 = local_t2p_l28533_a6e533e9f5_654
        value_667 = local_t2p_l28534_a016ab7d64_659
        value_668 = local_t2p_l28470_b541632a02_11._value if not local_t2p_l28470_b541632a02_11._state else local_t2p_l28470_b541632a02_11.get()
        value_669 = _Cell(value_668)
        value_670 = _Vector([value_669], 1)
        local_t2p_l28536_1d4a54775d_670 = _Cell(value_670)
        value_672 = local_t2p_l28536_1d4a54775d_670
        value_673 = value_672
        value_674 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_665, value_666, value_667, value_673, True)
        value_675 = value_674
        value_676 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_652, value_675, True)
        value_677 = local_t2p_l28478_02a4f51049_48
        value_678 = local_t2p_l28476_63f9ab9e17_38
        value_679 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_678, True)
        value_680 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Node", True, True)
        value_681 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_680, "DOCUMENT_POSITION_CONTAINED_BY", True)
        value_682 = unit_58f9b655bc45.fn_t2p_rt_bitwise_ts_jsBitAnd_1337____61b94accd7(state, value_679, value_681, True)
        local_t2p_l28537_e8a0314f23_682 = value_682
        value_684 = local_t2p_l28537_e8a0314f23_682
        value_685 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_684, True)
        if value_685:
            value_687 = local_t2p_l28537_e8a0314f23_682
            value_686 = value_687
        else:
            value_688 = local_t2p_l28477_6add7226d2_43
            value_689 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_688, True)
            value_690 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Node", True, True)
            value_691 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_690, "DOCUMENT_POSITION_CONTAINED_BY", True)
            value_692 = unit_58f9b655bc45.fn_t2p_rt_bitwise_ts_jsBitAnd_1337____61b94accd7(state, value_689, value_691, True)
            value_686 = value_692
        value_693 = value_686
        value_694 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_677, value_693, True)
        value_695 = local_t2p_l28473_f25a290b49_23
        value_696 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_695, True)
        local_t2p_l28538_913eb3a1ce_696 = _Cell(value_696)
        while True:
            value_698 = True
            if not value_698:
                break
            try:
                def value_699():
                    nonlocal local_t2p_l28459_861c65c777_0, local_t2p_l28460_2d11293bed_1, local_t2p_l28461_66c9c08472_2, local_t2p_l28462_4929a8d7e6_3, local_t2p_l28463_5b3bf75f10_4, local_t2p_l28464_92d63c049c_5, local_t2p_l28465_8e450a3d32_6, local_t2p_l28469_b544e5be01_10
                    value_700 = local_t2p_l28538_913eb3a1ce_696._value if not local_t2p_l28538_913eb3a1ce_696._state else local_t2p_l28538_913eb3a1ce_696.get()
                    value_701 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_700, True)
                    if value_701:
                        value_702 = local_t2p_l28475_edcba96aa2_33
                        value_703 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_702, True)
                        local_t2p_l28538_913eb3a1ce_696._value = value_703
                        local_t2p_l28538_913eb3a1ce_696._state = 0
                    else:
                        raise _Break()
                    value_704 = local_t2p_l28538_913eb3a1ce_696._value if not local_t2p_l28538_913eb3a1ce_696._state else local_t2p_l28538_913eb3a1ce_696.get()
                    value_705 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_704, True)
                    if value_705:
                        value_706 = local_t2p_l28476_63f9ab9e17_38
                        value_707 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_706, True)
                        value_708 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Node", True, True)
                        value_709 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_708, "DOCUMENT_POSITION_FOLLOWING", True)
                        value_710 = unit_58f9b655bc45.fn_t2p_rt_bitwise_ts_jsBitAnd_1337____61b94accd7(state, value_707, value_709, True)
                        local_t2p_l28538_913eb3a1ce_696._value = value_710
                        local_t2p_l28538_913eb3a1ce_696._state = 0
                    else:
                        raise _Break()
                    value_711 = local_t2p_l28538_913eb3a1ce_696._value if not local_t2p_l28538_913eb3a1ce_696._state else local_t2p_l28538_913eb3a1ce_696.get()
                    value_712 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_711, True)
                    if value_712:
                        value_713 = local_t2p_l28477_6add7226d2_43
                        value_714 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_713, True)
                        value_715 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Node", True, True)
                        value_716 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_715, "DOCUMENT_POSITION_PRECEDING", True)
                        value_717 = unit_58f9b655bc45.fn_t2p_rt_bitwise_ts_jsBitAnd_1337____61b94accd7(state, value_714, value_716, True)
                        local_t2p_l28538_913eb3a1ce_696._value = value_717
                        local_t2p_l28538_913eb3a1ce_696._state = 0
                    else:
                        raise _Break()
                    raise _Break()
                value_699()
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
        value_718 = local_t2p_l28538_913eb3a1ce_696._value if not local_t2p_l28538_913eb3a1ce_696._state else local_t2p_l28538_913eb3a1ce_696.get()
        value_719 = value_718
        local_t2p_l28539_f0eab1aa7b_719 = value_719
        value_721 = local_t2p_l28477_6add7226d2_43
        value_722 = local_t2p_l28539_f0eab1aa7b_719
        value_723 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_721, value_722, True)
        value_724 = local_t2p_l28539_f0eab1aa7b_719
        value_725 = value_724
        value_726 = value_725
        value_727 = local_t2p_l28473_f25a290b49_23
        value_728 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_727, True)
        local_t2p_l28540_bef627fa9c_728 = value_728
        value_730 = local_t2p_l28540_bef627fa9c_728
        value_731 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_730, True)
        if value_731:
            value_733 = local_t2p_l28471_c9893e1d94_13
            value_734 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_733, True)
            value_735 = local_t2p_l28470_b541632a02_11._value if not local_t2p_l28470_b541632a02_11._state else local_t2p_l28470_b541632a02_11.get()
            value_736 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_734, value_735, True)
            value_737 = value_736
            value_738 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_737,))
            value_732 = value_738
        else:
            value_739 = local_t2p_l28540_bef627fa9c_728
            value_732 = value_739
        value_740 = value_732
        local_t2p_l28541_71d76b5250_740 = _Cell(value_740)
        while True:
            value_742 = True
            if not value_742:
                break
            try:
                def value_743():
                    nonlocal local_t2p_l28459_861c65c777_0, local_t2p_l28460_2d11293bed_1, local_t2p_l28461_66c9c08472_2, local_t2p_l28462_4929a8d7e6_3, local_t2p_l28463_5b3bf75f10_4, local_t2p_l28464_92d63c049c_5, local_t2p_l28465_8e450a3d32_6, local_t2p_l28469_b544e5be01_10
                    value_744 = local_t2p_l28541_71d76b5250_740._value if not local_t2p_l28541_71d76b5250_740._state else local_t2p_l28541_71d76b5250_740.get()
                    value_745 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_744, True)
                    value_746 = not (value_745)
                    if value_746:
                        value_747 = local_t2p_l28475_edcba96aa2_33
                        value_748 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_747, True)
                        local_t2p_l28542_42db2605ba_748 = value_748
                        value_750 = local_t2p_l28542_42db2605ba_748
                        value_751 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_750, True)
                        if value_751:
                            value_753 = local_t2p_l28474_e144172170_28
                            value_754 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_753, True)
                            value_755 = local_t2p_l28470_b541632a02_11._value if not local_t2p_l28470_b541632a02_11._state else local_t2p_l28470_b541632a02_11.get()
                            value_756 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_754, value_755, True)
                            value_757 = value_756
                            value_758 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_757,))
                            value_752 = value_758
                        else:
                            value_759 = local_t2p_l28542_42db2605ba_748
                            value_752 = value_759
                        value_760 = value_752
                        local_t2p_l28541_71d76b5250_740._value = value_760
                        local_t2p_l28541_71d76b5250_740._state = 0
                    else:
                        raise _Break()
                    value_761 = local_t2p_l28541_71d76b5250_740._value if not local_t2p_l28541_71d76b5250_740._state else local_t2p_l28541_71d76b5250_740.get()
                    value_762 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_761, True)
                    value_763 = not (value_762)
                    if value_763:
                        value_764 = local_t2p_l28478_02a4f51049_48
                        value_765 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_764, True)
                        local_t2p_l28541_71d76b5250_740._value = value_765
                        local_t2p_l28541_71d76b5250_740._state = 0
                    else:
                        raise _Break()
                    value_766 = local_t2p_l28541_71d76b5250_740._value if not local_t2p_l28541_71d76b5250_740._state else local_t2p_l28541_71d76b5250_740.get()
                    value_767 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_766, True)
                    value_768 = not (value_767)
                    if value_768:
                        value_769 = local_t2p_l28477_6add7226d2_43
                        value_770 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_769, True)
                        local_t2p_l28541_71d76b5250_740._value = value_770
                        local_t2p_l28541_71d76b5250_740._state = 0
                    else:
                        raise _Break()
                    raise _Break()
                value_743()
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
        value_771 = local_t2p_l28541_71d76b5250_740._value if not local_t2p_l28541_71d76b5250_740._state else local_t2p_l28541_71d76b5250_740.get()
        value_772 = value_771
        value_773 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_772, True)
        if value_773:
            value_775 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Node", True, True)
            value_776 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_775, "DOCUMENT_POSITION_CONTAINED_BY", True)
            value_774 = value_776
        else:
            def value_777():
                nonlocal local_t2p_l28459_861c65c777_0, local_t2p_l28460_2d11293bed_1, local_t2p_l28461_66c9c08472_2, local_t2p_l28462_4929a8d7e6_3, local_t2p_l28463_5b3bf75f10_4, local_t2p_l28464_92d63c049c_5, local_t2p_l28465_8e450a3d32_6, local_t2p_l28469_b544e5be01_10
                value_778 = local_t2p_l28473_f25a290b49_23
                value_779 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_778, True)
                value_780 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_779, True)
                value_781 = not (value_780)
                value_782 = value_781
                value_783 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_782,))
                local_t2p_l28543_4acf9bcd91_783 = value_783
                value_785 = local_t2p_l28543_4acf9bcd91_783
                value_786 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_785, True)
                if value_786:
                    value_788 = local_t2p_l28471_c9893e1d94_13
                    value_789 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_788, True)
                    value_790 = local_t2p_l28470_b541632a02_11._value if not local_t2p_l28470_b541632a02_11._state else local_t2p_l28470_b541632a02_11.get()
                    value_791 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_789, value_790, True)
                    value_792 = value_791
                    value_793 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_792,))
                    value_787 = value_793
                else:
                    value_794 = local_t2p_l28543_4acf9bcd91_783
                    value_787 = value_794
                value_795 = value_787
                return value_795
            value_796 = value_777()
            local_t2p_l28544_651f1187f0_796 = value_796
            value_798 = local_t2p_l28544_651f1187f0_796
            value_799 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_798, True)
            if value_799:
                value_801 = local_t2p_l28544_651f1187f0_796
                value_800 = value_801
            else:
                def value_802():
                    nonlocal local_t2p_l28459_861c65c777_0, local_t2p_l28460_2d11293bed_1, local_t2p_l28461_66c9c08472_2, local_t2p_l28462_4929a8d7e6_3, local_t2p_l28463_5b3bf75f10_4, local_t2p_l28464_92d63c049c_5, local_t2p_l28465_8e450a3d32_6, local_t2p_l28469_b544e5be01_10
                    value_803 = local_t2p_l28475_edcba96aa2_33
                    value_804 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_803, True)
                    value_805 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_804, True)
                    value_806 = not (value_805)
                    value_807 = value_806
                    value_808 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_807,))
                    local_t2p_l28545_38095978e9_808 = value_808
                    value_810 = local_t2p_l28545_38095978e9_808
                    value_811 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_810, True)
                    if value_811:
                        value_813 = local_t2p_l28474_e144172170_28
                        value_814 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_813, True)
                        value_815 = local_t2p_l28470_b541632a02_11._value if not local_t2p_l28470_b541632a02_11._state else local_t2p_l28470_b541632a02_11.get()
                        value_816 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_814, value_815, True)
                        value_817 = value_816
                        value_818 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_817,))
                        value_812 = value_818
                    else:
                        value_819 = local_t2p_l28545_38095978e9_808
                        value_812 = value_819
                    value_820 = value_812
                    return value_820
                value_821 = value_802()
                value_800 = value_821
            value_822 = value_800
            value_823 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_822, True)
            if value_823:
                value_825 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Node", True, True)
                value_826 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_825, "DOCUMENT_POSITION_IMPLEMENTATION_SPECIFIC", True)
                value_824 = value_826
            else:
                value_827 = local_t2p_l28476_63f9ab9e17_38
                value_828 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_827, True)
                value_824 = value_828
            value_774 = value_824
        local_t2p_l28546_252cfad80b_828 = value_774
        value_830 = local_t2p_l28471_c9893e1d94_13
        value_831 = local_t2p_l28546_252cfad80b_828
        value_832 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_830, value_831, True)
        value_833 = local_t2p_l28546_252cfad80b_828
        value_834 = value_833
        value_835 = value_834
        value_836 = local_t2p_l28471_c9893e1d94_13
        value_837 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_836, True)
        value_838 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Node", True, True)
        value_839 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_838, "DOCUMENT_POSITION_DISCONNECTED", True)
        value_840 = unit_58f9b655bc45.fn_t2p_rt_bitwise_ts_jsBitAnd_1337____61b94accd7(state, value_837, value_839, True)
        local_t2p_l28547_65b0a9123b_840 = _Cell(value_840)
        while True:
            value_842 = True
            if not value_842:
                break
            try:
                value_843 = local_t2p_l28547_65b0a9123b_840._value if not local_t2p_l28547_65b0a9123b_840._state else local_t2p_l28547_65b0a9123b_840.get()
                value_844 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_843, True)
                value_845 = not (value_844)
                if value_845:
                    def value_846():
                        nonlocal local_t2p_l28459_861c65c777_0, local_t2p_l28460_2d11293bed_1, local_t2p_l28461_66c9c08472_2, local_t2p_l28462_4929a8d7e6_3, local_t2p_l28463_5b3bf75f10_4, local_t2p_l28464_92d63c049c_5, local_t2p_l28465_8e450a3d32_6, local_t2p_l28469_b544e5be01_10
                        value_847 = local_t2p_l28471_c9893e1d94_13
                        value_848 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_847, True)
                        value_849 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Node", True, True)
                        value_850 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_849, "DOCUMENT_POSITION_IMPLEMENTATION_SPECIFIC", True)
                        value_851 = unit_58f9b655bc45.fn_t2p_rt_bitwise_ts_jsBitAnd_1337____61b94accd7(state, value_848, value_850, True)
                        local_t2p_l28547_65b0a9123b_840._value = value_851
                        local_t2p_l28547_65b0a9123b_840._state = 0
                    value_846()
                else:
                    def value_852():
                        nonlocal local_t2p_l28459_861c65c777_0, local_t2p_l28460_2d11293bed_1, local_t2p_l28461_66c9c08472_2, local_t2p_l28462_4929a8d7e6_3, local_t2p_l28463_5b3bf75f10_4, local_t2p_l28464_92d63c049c_5, local_t2p_l28465_8e450a3d32_6, local_t2p_l28469_b544e5be01_10
                        raise _Break()
                    value_852()
                value_853 = local_t2p_l28547_65b0a9123b_840._value if not local_t2p_l28547_65b0a9123b_840._state else local_t2p_l28547_65b0a9123b_840.get()
                value_854 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_853, True)
                value_855 = not (value_854)
                if value_855:
                    def value_856():
                        nonlocal local_t2p_l28459_861c65c777_0, local_t2p_l28460_2d11293bed_1, local_t2p_l28461_66c9c08472_2, local_t2p_l28462_4929a8d7e6_3, local_t2p_l28463_5b3bf75f10_4, local_t2p_l28464_92d63c049c_5, local_t2p_l28465_8e450a3d32_6, local_t2p_l28469_b544e5be01_10
                        value_857 = local_t2p_l28465_8e450a3d32_6
                        value_858 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_857, True)
                        value_859 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        value_860 = local_t2p_l28471_c9893e1d94_13
                        value_861 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_860, True)
                        value_862 = _Cell(value_861)
                        value_863 = local_t2p_l28469_b544e5be01_10
                        value_864 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_863, "_fragmentFiber", True)
                        value_865 = _Cell(value_864)
                        value_866 = local_t2p_l28472_39cabb7fc0_18
                        value_867 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_866, True)
                        value_868 = 0.0
                        value_869 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_868,))
                        value_870 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_867, value_869, True)
                        value_871 = _Cell(value_870)
                        value_872 = local_t2p_l28472_39cabb7fc0_18
                        value_873 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_872, True)
                        value_874 = local_t2p_l28472_39cabb7fc0_18
                        value_875 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_874, True)
                        value_876 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_875, "length", True)
                        value_877 = 1.0
                        value_878 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_877,))
                        value_879 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSubtract_370274____164f16eac9(state, value_876, value_878, True)
                        value_880 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_873, value_879, True)
                        value_881 = _Cell(value_880)
                        value_882 = local_t2p_l28470_b541632a02_11._value if not local_t2p_l28470_b541632a02_11._state else local_t2p_l28470_b541632a02_11.get()
                        value_883 = _Cell(value_882)
                        value_884 = _Vector([value_862, value_865, value_871, value_881, value_883], 5)
                        local_t2p_l28548_4ba5165478_884 = _Cell(value_884)
                        value_886 = local_t2p_l28548_4ba5165478_884
                        value_887 = value_886
                        value_888 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_858, value_859, value_887, "validateDocumentPositionWithFiberTree", True, True)
                        local_t2p_l28547_65b0a9123b_840._value = value_888
                        local_t2p_l28547_65b0a9123b_840._state = 0
                    value_856()
                else:
                    def value_889():
                        nonlocal local_t2p_l28459_861c65c777_0, local_t2p_l28460_2d11293bed_1, local_t2p_l28461_66c9c08472_2, local_t2p_l28462_4929a8d7e6_3, local_t2p_l28463_5b3bf75f10_4, local_t2p_l28464_92d63c049c_5, local_t2p_l28465_8e450a3d32_6, local_t2p_l28469_b544e5be01_10
                        raise _Break()
                    value_889()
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
        value_890 = local_t2p_l28547_65b0a9123b_840._value if not local_t2p_l28547_65b0a9123b_840._state else local_t2p_l28547_65b0a9123b_840.get()
        value_891 = value_890
        value_892 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_891, True)
        if value_892:
            value_894 = local_t2p_l28471_c9893e1d94_13
            value_895 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_894, True)
            value_893 = value_895
        else:
            value_896 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Node", True, True)
            value_897 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_896, "DOCUMENT_POSITION_IMPLEMENTATION_SPECIFIC", True)
            value_893 = value_897
        raise _Return(value_893)
        value_898 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_898)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_dom_client_mjs_t2p_call_4552_5e77bd7eb4 = False
def fn_chunk_react_dom_client_mjs_t2p_call_4552_5e77bd7eb4(state, local_t2p_l28772_e4d5f6950f_0, local_t2p_l28773_eee4b8460f_1, local_t2p_l28774_6dc5b7b0dc_2, local_t2p_l28775_f65472b0a3_3, local_t2p_l28776_0d6c365f8b_4, local_t2p_l28777_8c2701810d_5, local_t2p_l28778_30ea1d2ae0_6, local_t2p_l28779_c8e5804caf_7, local_t2p_l28780_4e2be9ed06_8, local_t2p_l28781_6415c2c16d_9, local_t2p_l28782_35a3b108d6_10, local_t2p_l28783_d8978ef9ec_11, local_t2p_l28784_7ddebeedf9_12, local_t2p_l28785_2ceeaf1631_13, _by_value=False):
    "Generated function: fn_chunk_react_dom_client_mjs_t2p_call_4552_5e77bd7eb4"
    if not _by_value:
        local_t2p_l28772_e4d5f6950f_0 = local_t2p_l28772_e4d5f6950f_0._value if not local_t2p_l28772_e4d5f6950f_0._state else local_t2p_l28772_e4d5f6950f_0.get()
        local_t2p_l28773_eee4b8460f_1 = local_t2p_l28773_eee4b8460f_1._value if not local_t2p_l28773_eee4b8460f_1._state else local_t2p_l28773_eee4b8460f_1.get()
        local_t2p_l28774_6dc5b7b0dc_2 = local_t2p_l28774_6dc5b7b0dc_2._value if not local_t2p_l28774_6dc5b7b0dc_2._state else local_t2p_l28774_6dc5b7b0dc_2.get()
        local_t2p_l28775_f65472b0a3_3 = local_t2p_l28775_f65472b0a3_3._value if not local_t2p_l28775_f65472b0a3_3._state else local_t2p_l28775_f65472b0a3_3.get()
        local_t2p_l28776_0d6c365f8b_4 = local_t2p_l28776_0d6c365f8b_4._value if not local_t2p_l28776_0d6c365f8b_4._state else local_t2p_l28776_0d6c365f8b_4.get()
        local_t2p_l28777_8c2701810d_5 = local_t2p_l28777_8c2701810d_5._value if not local_t2p_l28777_8c2701810d_5._state else local_t2p_l28777_8c2701810d_5.get()
        local_t2p_l28778_30ea1d2ae0_6 = local_t2p_l28778_30ea1d2ae0_6._value if not local_t2p_l28778_30ea1d2ae0_6._state else local_t2p_l28778_30ea1d2ae0_6.get()
        local_t2p_l28779_c8e5804caf_7 = local_t2p_l28779_c8e5804caf_7._value if not local_t2p_l28779_c8e5804caf_7._state else local_t2p_l28779_c8e5804caf_7.get()
        local_t2p_l28780_4e2be9ed06_8 = local_t2p_l28780_4e2be9ed06_8._value if not local_t2p_l28780_4e2be9ed06_8._state else local_t2p_l28780_4e2be9ed06_8.get()
        local_t2p_l28781_6415c2c16d_9 = local_t2p_l28781_6415c2c16d_9._value if not local_t2p_l28781_6415c2c16d_9._state else local_t2p_l28781_6415c2c16d_9.get()
        local_t2p_l28782_35a3b108d6_10 = local_t2p_l28782_35a3b108d6_10._value if not local_t2p_l28782_35a3b108d6_10._state else local_t2p_l28782_35a3b108d6_10.get()
        local_t2p_l28783_d8978ef9ec_11 = local_t2p_l28783_d8978ef9ec_11._value if not local_t2p_l28783_d8978ef9ec_11._state else local_t2p_l28783_d8978ef9ec_11.get()
        local_t2p_l28784_7ddebeedf9_12 = local_t2p_l28784_7ddebeedf9_12._value if not local_t2p_l28784_7ddebeedf9_12._state else local_t2p_l28784_7ddebeedf9_12.get()
        local_t2p_l28785_2ceeaf1631_13 = local_t2p_l28785_2ceeaf1631_13._value if not local_t2p_l28785_2ceeaf1631_13._state else local_t2p_l28785_2ceeaf1631_13.get()
    global _linked_fn_chunk_react_dom_client_mjs_t2p_call_4552_5e77bd7eb4, unit_51fda80c043a, unit_e26e31e85699
    if not _linked_fn_chunk_react_dom_client_mjs_t2p_call_4552_5e77bd7eb4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.apps.web.bootstrap.chunk_react_dom_client_9b75e67564.functions import part_8 as unit_e26e31e85699
        _linked_fn_chunk_react_dom_client_mjs_t2p_call_4552_5e77bd7eb4 = True
    try:
        value_15 = local_t2p_l28772_e4d5f6950f_0
        value_16 = local_t2p_l28773_eee4b8460f_1
        value_17 = local_t2p_l28774_6dc5b7b0dc_2
        value_18 = local_t2p_l28775_f65472b0a3_3
        value_19 = local_t2p_l28776_0d6c365f8b_4
        value_20 = local_t2p_l28777_8c2701810d_5
        value_21 = local_t2p_l28778_30ea1d2ae0_6
        value_22 = local_t2p_l28779_c8e5804caf_7
        value_23 = local_t2p_l28780_4e2be9ed06_8
        value_24 = local_t2p_l28781_6415c2c16d_9
        value_25 = local_t2p_l28785_2ceeaf1631_13
        value_26 = _Cell(value_25)
        value_27 = local_t2p_l28782_35a3b108d6_10
        value_28 = _Cell(value_27)
        value_29 = local_t2p_l28783_d8978ef9ec_11
        value_30 = _Cell(value_29)
        value_31 = local_t2p_l28784_7ddebeedf9_12
        value_32 = _Cell(value_31)
        value_33 = local_t2p_l28785_2ceeaf1631_13
        value_34 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_33, 0.0, True)
        value_35 = local_t2p_l28785_2ceeaf1631_13
        value_36 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_35, 1.0, True)
        value_37 = _Cell(value_36)
        value_38 = unit_e26e31e85699.fn_chunk_react_dom_client_mjs_t2p_fn_455255_e795e30ffb(state, value_15, value_16, value_17, value_18, value_19, value_20, value_21, value_22, value_23, value_24, value_26, value_28, value_30, value_32, value_34, value_37, True)
        return value_38
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_dom_client_mjs_t2p_fn_457885_c29bc59422 = False
def fn_chunk_react_dom_client_mjs_t2p_fn_457885_c29bc59422(state, local_t2p_l30382_ab51744e63_0, local_t2p_l30383_9353adf489_1, local_t2p_l30384_dce3bbf74e_2, local_t2p_l30385_b311609071_3, local_t2p_l30386_a1aeff6db4_4, _by_value=False):
    "Generated function: fn_chunk_react_dom_client_mjs_t2p_fn_457885_c29bc59422"
    if not _by_value:
        local_t2p_l30382_ab51744e63_0 = local_t2p_l30382_ab51744e63_0._value if not local_t2p_l30382_ab51744e63_0._state else local_t2p_l30382_ab51744e63_0.get()
    global _linked_fn_chunk_react_dom_client_mjs_t2p_fn_457885_c29bc59422, unit_51fda80c043a, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_chunk_react_dom_client_mjs_t2p_fn_457885_c29bc59422:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_chunk_react_dom_client_mjs_t2p_fn_457885_c29bc59422 = True
    try:
        value_6 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalTypeof__1d07083721(state, "__REACT_DEVTOOLS_GLOBAL_HOOK__", True, True)
        value_7 = value_6
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_7,))
        value_9 = "undefined"
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
        value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_8, value_10, True)
        value_12 = value_11
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_12,))
        local_t2p_l30387_602510c01b_13 = value_13
        value_15 = local_t2p_l30387_602510c01b_13
        value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_15, True)
        if value_16:
            value_18 = local_t2p_l30387_602510c01b_13
            value_17 = value_18
        else:
            value_19 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "__REACT_DEVTOOLS_GLOBAL_HOOK__", True, True)
            value_20 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_19, "checkDCE", True)
            value_21 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_20, True)
            value_22 = value_21
            value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_22,))
            value_24 = "function"
            value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_24,))
            value_26 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_23, value_25, True)
            value_27 = not (value_26)
            value_28 = value_27
            value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_28,))
            value_17 = value_29
        value_30 = value_17
        value_31 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_30, True)
        if value_31:
            value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            raise _Return(value_32)
        else:
            pass
        value_33 = None
        try:
            try:
                value_35 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "__REACT_DEVTOOLS_GLOBAL_HOOK__", True, True)
                local_t2p_l30388_5467029637_35 = value_35
                value_37 = local_t2p_l30388_5467029637_35
                value_38 = "checkDCE"
                value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_38,))
                value_40 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_37, value_39, True)
                local_t2p_l30389_d9a523bef0_40 = value_40
                value_42 = local_t2p_l30388_5467029637_35
                value_43 = local_t2p_l30389_d9a523bef0_40
                value_44 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_42, value_43, True)
                local_t2p_l30390_e65898a4d2_44 = value_44
                value_46 = local_t2p_l30390_e65898a4d2_44
                value_47 = local_t2p_l30388_5467029637_35
                value_48 = local_t2p_l30389_d9a523bef0_40
                value_49 = local_t2p_l30382_ab51744e63_0
                value_50 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_49, True)
                value_51 = _Cell(value_50)
                value_52 = _Vector([value_51], 1)
                local_t2p_l30391_1b7a85fc18_52 = _Cell(value_52)
                value_54 = local_t2p_l30391_1b7a85fc18_52
                value_55 = value_54
                value_56 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_46, value_47, value_48, value_55, True)
                value_57 = value_56
            except _Thrown as value_34:
                if value_34.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l30392_7a0d46d283_57 = _Cell(value_34.value)
                    value_59 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "console", True, True)
                    local_t2p_l30393_8d70b8afac_59 = value_59
                    value_61 = local_t2p_l30393_8d70b8afac_59
                    value_62 = "error"
                    value_63 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_62,))
                    value_64 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_61, value_63, True)
                    local_t2p_l30394_77319a43c7_64 = value_64
                    value_66 = local_t2p_l30393_8d70b8afac_59
                    value_67 = local_t2p_l30394_77319a43c7_64
                    value_68 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_66, value_67, True)
                    local_t2p_l30395_b261ed3950_68 = value_68
                    value_70 = local_t2p_l30395_b261ed3950_68
                    value_71 = local_t2p_l30393_8d70b8afac_59
                    value_72 = local_t2p_l30394_77319a43c7_64
                    def value_73():
                        nonlocal local_t2p_l30382_ab51744e63_0
                        value_74 = local_t2p_l30392_7a0d46d283_57._value if not local_t2p_l30392_7a0d46d283_57._state else local_t2p_l30392_7a0d46d283_57.get()
                        value_75 = _Cell(value_74)
                        value_76 = _Vector([value_75], 1)
                        local_t2p_l30396_1882b3bf12_76 = _Cell(value_76)
                        value_78 = local_t2p_l30396_1882b3bf12_76
                        value_79 = value_78
                        return value_79
                    value_80 = value_73()
                    value_81 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_70, value_71, value_72, value_80, True)
                    value_82 = value_81
                else:
                    raise
        except BaseException as value_34:
            value_33 = value_34
        if not isinstance(value_33, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_33):
                    pass
            except BaseException as value_34:
                value_33 = value_34
        if value_33 is not None:
            raise value_33
        value_83 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_83)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_dom_client_mjs_t2p_call_194__fbbc5ab168 = False
def fn_chunk_react_dom_client_mjs_t2p_call_194__fbbc5ab168(state, local_t2p_l30459_88905b0723_0, local_t2p_l30460_3fc89c2660_1, local_t2p_l30461_2d1c55975d_2, local_t2p_l30462_927396ffab_3, _by_value=False):
    "Generated function: fn_chunk_react_dom_client_mjs_t2p_call_194__fbbc5ab168"
    if not _by_value:
        local_t2p_l30459_88905b0723_0 = local_t2p_l30459_88905b0723_0._value if not local_t2p_l30459_88905b0723_0._state else local_t2p_l30459_88905b0723_0.get()
        local_t2p_l30460_3fc89c2660_1 = local_t2p_l30460_3fc89c2660_1._value if not local_t2p_l30460_3fc89c2660_1._state else local_t2p_l30460_3fc89c2660_1.get()
        local_t2p_l30462_927396ffab_3 = local_t2p_l30462_927396ffab_3._value if not local_t2p_l30462_927396ffab_3._state else local_t2p_l30462_927396ffab_3.get()
    global _linked_fn_chunk_react_dom_client_mjs_t2p_call_194__fbbc5ab168, unit_51fda80c043a, unit_e3ac9d54b8f5
    if not _linked_fn_chunk_react_dom_client_mjs_t2p_call_194__fbbc5ab168:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.apps.web.bootstrap.chunk_react_dom_client_9b75e67564.functions import part_f as unit_e3ac9d54b8f5
        _linked_fn_chunk_react_dom_client_mjs_t2p_call_194__fbbc5ab168 = True
    try:
        value_5 = local_t2p_l30462_927396ffab_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l30459_88905b0723_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l30460_3fc89c2660_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l30462_927396ffab_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_e3ac9d54b8f5.fn_chunk_react_dom_client_mjs_t2p_fn_194____3d4157c452(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_dom_client_mjs__initializati_b40ff1b6d4 = False
def fn_chunk_react_dom_client_mjs__initializati_b40ff1b6d4(state) -> None:
    "Generated function: fn_chunk_react_dom_client_mjs__initializati_b40ff1b6d4"
    global _linked_fn_chunk_react_dom_client_mjs__initializati_b40ff1b6d4, unit_5f1acd6a945c, unit_93f291315193, unit_b4b7c03c12ae, unit_d31015af51aa, unit_e3ac9d54b8f5, unit_fa6768f26563
    if not _linked_fn_chunk_react_dom_client_mjs__initializati_b40ff1b6d4:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.apps.web.bootstrap import chunk_react_dom_client_9b75e67564 as unit_93f291315193
        from harness._translated.units.apps.web.bootstrap.chunk_react_dom_client_9b75e67564.functions import part_7 as unit_b4b7c03c12ae
        from harness._translated.units.apps.web.bootstrap.chunk_react_dom_client_9b75e67564.functions import part_e as unit_d31015af51aa
        from harness._translated.units.apps.web.bootstrap.chunk_react_dom_client_9b75e67564.functions import part_f as unit_e3ac9d54b8f5
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_chunk_react_dom_client_mjs__initializati_b40ff1b6d4 = True
    try:
        value_1 = state.global_chunk_react_dom_client_mjs_t2p_module_re_9500d5cf32
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke():
                return unit_b4b7c03c12ae.fn_chunk_react_dom_client_mjs_t2p_module_de_322e67216e(state)
            def clone():
                return value_2()
            return _Function(unit_b4b7c03c12ae.fn_chunk_react_dom_client_mjs_t2p_module_de_322e67216e, invoke, clone, state._function_code(unit_b4b7c03c12ae.fn_chunk_react_dom_client_mjs_t2p_module_de_322e67216e), (state, ))
        value_3 = value_2()
        def value_4():
            def invoke():
                return unit_e3ac9d54b8f5.fn_chunk_react_dom_client_mjs_t2p_module_bo_0603101a91(state)
            def clone():
                return value_4()
            return _Function(unit_e3ac9d54b8f5.fn_chunk_react_dom_client_mjs_t2p_module_bo_0603101a91, invoke, clone, state._function_code(unit_e3ac9d54b8f5.fn_chunk_react_dom_client_mjs_t2p_module_bo_0603101a91), (state, ))
        value_5 = value_4()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleConfigure_4875__aba4a9a57c(state, value_1, value_3, value_5, True)
        value_7 = state.global_chunk_react_dom_client_mjs_t2p_module_re_9500d5cf32
        value_7 = value_7._value if not value_7._state else value_7.get()
        def value_8():
            def invoke():
                return unit_d31015af51aa.fn_chunk_react_dom_client_mjs_t2p_module_ex_93f941fc11(state)
            def clone():
                return value_8()
            return _Function(unit_d31015af51aa.fn_chunk_react_dom_client_mjs_t2p_module_ex_93f941fc11, invoke, clone, state._function_code(unit_d31015af51aa.fn_chunk_react_dom_client_mjs_t2p_module_ex_93f941fc11), (state, ))
        value_9 = value_8()
        def value_10():
            def invoke():
                return unit_b4b7c03c12ae.fn_chunk_react_dom_client_mjs_t2p_module_im_6bfe0e4bf9(state)
            def clone():
                return value_10()
            return _Function(unit_b4b7c03c12ae.fn_chunk_react_dom_client_mjs_t2p_module_im_6bfe0e4bf9, invoke, clone, state._function_code(unit_b4b7c03c12ae.fn_chunk_react_dom_client_mjs_t2p_module_im_6bfe0e4bf9), (state, ))
        value_11 = value_10()
        value_12 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleExports_e8b085077c(state, value_7, value_9, value_11, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_dom_client_mjs_t2p_module_re_fdabcdd8f2 = False
def fn_chunk_react_dom_client_mjs_t2p_module_re_fdabcdd8f2(state):
    "Generated function: fn_chunk_react_dom_client_mjs_t2p_module_re_fdabcdd8f2"
    global _linked_fn_chunk_react_dom_client_mjs_t2p_module_re_fdabcdd8f2, unit_fa6768f26563
    if not _linked_fn_chunk_react_dom_client_mjs_t2p_module_re_fdabcdd8f2:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_chunk_react_dom_client_mjs_t2p_module_re_fdabcdd8f2 = True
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
