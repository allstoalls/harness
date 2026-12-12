# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_welcome_backend_operations_t2p_async_734_94d72f143d = False
def fn_welcome_backend_operations_t2p_async_734_94d72f143d(state, local_t2p_l20173_f23f2733f0_0, local_t2p_l20174_1c1252e90b_1, local_t2p_l20175_6b17c16569_2) -> None:
    "Generated function: fn_welcome_backend_operations_t2p_async_734_94d72f143d"
    global _linked_fn_welcome_backend_operations_t2p_async_734_94d72f143d, unit_232313f05355, unit_851cbb19034b, unit_978244ecfe9e, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_e82cb14f5374, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_welcome_backend_operations_t2p_async_734_94d72f143d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_a as unit_851cbb19034b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.apps.desktop.src.welcome_backend_3be2ed6e33.functions import part_f as unit_e82cb14f5374
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_welcome_backend_operations_t2p_async_734_94d72f143d = True
    with state._heap.frame(state, (local_t2p_l20173_f23f2733f0_0, local_t2p_l20174_1c1252e90b_1, local_t2p_l20175_6b17c16569_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l20175_6b17c16569_2.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_6 = _Cell("/^[\\x21-\\x7e]+$/")
                        _roots.operands[-1].append(value_6)
                        value_7 = unit_851cbb19034b.fn_t2p_rt_regexp_ts_jsRegExpLiteral_35972___05d6ed0aeb(state, value_6)
                        _roots.operands[-1].append(value_7)
                        local_t2p_l20176_6ac51b8e05_7 = _roots.bind(_Cell(value_7))
                    with _roots.heap.statement_context:
                        value_9 = local_t2p_l20176_6ac51b8e05_7.get()
                        _roots.operands[-1].append(value_9)
                        value_10 = _storage._copy_37f69ecb266d05(value_9, False)
                        _roots.operands[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _roots.operands[-1].append(value_11)
                        value_12 = "test"
                        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_12,))
                        _roots.operands[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _roots.operands[-1].append(value_14)
                        value_15 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_11, value_14)
                        _roots.operands[-1].append(value_15)
                        local_t2p_l20177_03ef0d1756_15 = _roots.bind(_Cell(value_15))
                    with _roots.heap.statement_context:
                        value_17 = local_t2p_l20176_6ac51b8e05_7.get()
                        _roots.operands[-1].append(value_17)
                        value_18 = _storage._copy_37f69ecb266d05(value_17, False)
                        _roots.operands[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _roots.operands[-1].append(value_19)
                        value_20 = local_t2p_l20177_03ef0d1756_15.get()
                        _roots.operands[-1].append(value_20)
                        value_21 = _storage._copy_37f69ecb266d05(value_20, False)
                        _roots.operands[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _roots.operands[-1].append(value_22)
                        value_23 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_19, value_22)
                        _roots.operands[-1].append(value_23)
                        local_t2p_l20178_b60b65edbf_23 = _roots.bind(_Cell(value_23))
                    value_25 = local_t2p_l20178_b60b65edbf_23.get()
                    _roots.operands[-1].append(value_25)
                    value_26 = _storage._copy_37f69ecb266d05(value_25, False)
                    _roots.operands[-1].append(value_26)
                    value_27 = _Cell(value_26)
                    _roots.operands[-1].append(value_27)
                    value_28 = local_t2p_l20176_6ac51b8e05_7.get()
                    _roots.operands[-1].append(value_28)
                    value_29 = _storage._copy_37f69ecb266d05(value_28, False)
                    _roots.operands[-1].append(value_29)
                    value_30 = _Cell(value_29)
                    _roots.operands[-1].append(value_30)
                    value_31 = local_t2p_l20177_03ef0d1756_15.get()
                    _roots.operands[-1].append(value_31)
                    value_32 = _storage._copy_37f69ecb266d05(value_31, False)
                    _roots.operands[-1].append(value_32)
                    value_33 = _Cell(value_32)
                    _roots.operands[-1].append(value_33)
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_34 = local_t2p_l20175_6b17c16569_2.get()
                            _roots.operands[-1].append(value_34)
                            value_35 = _Cell(value_34)
                            _roots.operands[-1].append(value_35)
                            value_36 = _Cell("apiKey_7347")
                            _roots.operands[-1].append(value_36)
                            value_37 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_35, value_36)
                            _roots.operands[-1].append(value_37)
                            value_38 = _Cell(value_37)
                            _roots.operands[-1].append(value_38)
                            value_39 = _roots.keep(_Vector([value_38], 1))
                            local_t2p_l20179_f5fa52a11b_39 = _roots.bind(_Cell(value_39))
                        value_41 = _roots.keep(local_t2p_l20179_f5fa52a11b_39)
                        value_42 = _roots.keep(value_41)
                    value_43 = _Cell(value_42)
                    _roots.operands[-1].append(value_43)
                    value_44 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_27, value_30, value_33, value_43)
                    _roots.operands[-1].append(value_44)
                    value_45 = _roots.keep(value_44)
                value_46 = _Cell(value_45)
                _roots.operands[-1].append(value_46)
                value_47 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_46)
                value_48 = _roots.keep(not (value_47))
                value_49 = value_48
                value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_49,))
                _roots.operands[-1].append(value_50)
                value_51 = _Cell(value_50)
                _roots.operands[-1].append(value_51)
                value_52 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_5, value_51)
            with _roots.heap.statement_context:
                value_53 = local_t2p_l20175_6b17c16569_2.get()
                _roots.operands[-1].append(value_53)
                value_54 = _Cell(value_53)
                _roots.operands[-1].append(value_54)
                value_55 = local_t2p_l20173_f23f2733f0_0.get()
                _roots.operands[-1].append(value_55)
                value_56 = _Cell(value_55)
                _roots.operands[-1].append(value_56)
                value_57 = local_t2p_l20174_1c1252e90b_1.get()
                _roots.operands[-1].append(value_57)
                value_58 = _Cell(value_57)
                _roots.operands[-1].append(value_58)
                def value_59(capture0, capture1):
                    def invoke(argument2):
                        return unit_e82cb14f5374.fn_welcome_backend_operations_t2p_async_734_4a342b4f0f(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_60 = capture0.get()
                        value_61 = _Cell(value_60)
                        value_62 = capture1.get()
                        value_63 = _Cell(value_62)
                        return value_59(value_61, value_63)
                    return _Function(unit_e82cb14f5374.fn_welcome_backend_operations_t2p_async_734_4a342b4f0f, invoke, clone, state._function_code(unit_e82cb14f5374.fn_welcome_backend_operations_t2p_async_734_4a342b4f0f), (state, capture0, capture1,))
                value_64 = _roots.keep(value_59(value_56, value_58))
                value_65 = _Cell(value_64)
                _roots.operands[-1].append(value_65)
                value_66 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_54, value_65)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_welcome_backend_operations_t2p_async_734_f1b3732465 = False
def fn_welcome_backend_operations_t2p_async_734_f1b3732465(state, local_t2p_l20215_d7bb933a3a_0, local_t2p_l20216_93f9f88fcf_1, local_t2p_l20217_17357ae2e2_2) -> None:
    "Generated function: fn_welcome_backend_operations_t2p_async_734_f1b3732465"
    global _linked_fn_welcome_backend_operations_t2p_async_734_f1b3732465, unit_51fda80c043a, unit_745a56857573, unit_8bbb157562b1, unit_a28d0c353178, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_welcome_backend_operations_t2p_async_734_f1b3732465:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.apps.desktop.src.welcome_backend_3be2ed6e33.functions import part_b as unit_745a56857573
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_welcome_backend_operations_t2p_async_734_f1b3732465 = True
    with state._heap.frame(state, (local_t2p_l20215_d7bb933a3a_0, local_t2p_l20216_93f9f88fcf_1, local_t2p_l20217_17357ae2e2_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l20217_17357ae2e2_2.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l20215_d7bb933a3a_0.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_7)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                value_12 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                                _roots.operands[-1].append(value_12)
                                local_t2p_l20218_4d48fc86a2_12 = _roots.bind(_Cell(value_12))
                            with _roots.heap.statement_context:
                                value_14 = local_t2p_l20218_4d48fc86a2_12.get()
                                _roots.operands[-1].append(value_14)
                                value_15 = _storage._copy_37f69ecb266d05(value_14, False)
                                _roots.operands[-1].append(value_15)
                                value_16 = _Cell(value_15)
                                _roots.operands[-1].append(value_16)
                                value_17 = _Cell("namespace")
                                _roots.operands[-1].append(value_17)
                                value_18 = "credentials"
                                value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_18,))
                                _roots.operands[-1].append(value_19)
                                value_20 = _Cell(value_19)
                                _roots.operands[-1].append(value_20)
                                value_21 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_16, value_17, value_20)
                            with _roots.heap.statement_context:
                                value_22 = local_t2p_l20218_4d48fc86a2_12.get()
                                _roots.operands[-1].append(value_22)
                                value_23 = _storage._copy_37f69ecb266d05(value_22, False)
                                _roots.operands[-1].append(value_23)
                                value_24 = _Cell(value_23)
                                _roots.operands[-1].append(value_24)
                                value_25 = _Cell("method")
                                _roots.operands[-1].append(value_25)
                                value_26 = "set"
                                value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_26,))
                                _roots.operands[-1].append(value_27)
                                value_28 = _Cell(value_27)
                                _roots.operands[-1].append(value_28)
                                value_29 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_24, value_25, value_28)
                            with _roots.heap.statement_context:
                                value_30 = local_t2p_l20218_4d48fc86a2_12.get()
                                _roots.operands[-1].append(value_30)
                                value_31 = _storage._copy_37f69ecb266d05(value_30, False)
                                _roots.operands[-1].append(value_31)
                                value_32 = _Cell(value_31)
                                _roots.operands[-1].append(value_32)
                                value_33 = _Cell("args")
                                _roots.operands[-1].append(value_33)
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_34 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                                        _roots.operands[-1].append(value_34)
                                        local_t2p_l20219_600777aab5_34 = _roots.bind(_Cell(value_34))
                                    with _roots.heap.statement_context:
                                        value_36 = local_t2p_l20219_600777aab5_34.get()
                                        _roots.operands[-1].append(value_36)
                                        value_37 = _storage._copy_37f69ecb266d05(value_36, False)
                                        _roots.operands[-1].append(value_37)
                                        value_38 = _Cell(value_37)
                                        _roots.operands[-1].append(value_38)
                                        value_39 = _Cell("ref")
                                        _roots.operands[-1].append(value_39)
                                        value_40 = local_t2p_l20217_17357ae2e2_2.get()
                                        _roots.operands[-1].append(value_40)
                                        value_41 = _Cell(value_40)
                                        _roots.operands[-1].append(value_41)
                                        value_42 = _Cell("ref_7448")
                                        _roots.operands[-1].append(value_42)
                                        value_43 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_41, value_42)
                                        _roots.operands[-1].append(value_43)
                                        value_44 = _Cell(value_43)
                                        _roots.operands[-1].append(value_44)
                                        value_45 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_38, value_39, value_44)
                                    with _roots.heap.statement_context:
                                        value_46 = local_t2p_l20219_600777aab5_34.get()
                                        _roots.operands[-1].append(value_46)
                                        value_47 = _storage._copy_37f69ecb266d05(value_46, False)
                                        _roots.operands[-1].append(value_47)
                                        value_48 = _Cell(value_47)
                                        _roots.operands[-1].append(value_48)
                                        value_49 = _Cell("value")
                                        _roots.operands[-1].append(value_49)
                                        value_50 = local_t2p_l20217_17357ae2e2_2.get()
                                        _roots.operands[-1].append(value_50)
                                        value_51 = _Cell(value_50)
                                        _roots.operands[-1].append(value_51)
                                        value_52 = _Cell("apiKey_7347")
                                        _roots.operands[-1].append(value_52)
                                        value_53 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_51, value_52)
                                        _roots.operands[-1].append(value_53)
                                        value_54 = _Cell(value_53)
                                        _roots.operands[-1].append(value_54)
                                        value_55 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_48, value_49, value_54)
                                    value_56 = local_t2p_l20219_600777aab5_34.get()
                                    _roots.operands[-1].append(value_56)
                                    value_57 = _storage._copy_37f69ecb266d05(value_56, False)
                                    _roots.operands[-1].append(value_57)
                                    value_58 = _roots.keep(value_57)
                                value_59 = _Cell(value_58)
                                _roots.operands[-1].append(value_59)
                                value_60 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_32, value_33, value_59)
                            value_61 = local_t2p_l20218_4d48fc86a2_12.get()
                            _roots.operands[-1].append(value_61)
                            value_62 = _storage._copy_37f69ecb266d05(value_61, False)
                            _roots.operands[-1].append(value_62)
                            value_63 = _roots.keep(value_62)
                        value_64 = _Cell(value_63)
                        _roots.operands[-1].append(value_64)
                        value_65 = _roots.keep(_Vector([value_64], 1))
                        local_t2p_l20220_1c3a8b4474_65 = _roots.bind(_Cell(value_65))
                    value_67 = _roots.keep(local_t2p_l20220_1c3a8b4474_65)
                    value_68 = _roots.keep(value_67)
                value_69 = _Cell(value_68)
                _roots.operands[-1].append(value_69)
                value_70 = _Cell("invoke")
                _roots.operands[-1].append(value_70)
                value_71 = _Cell(True)
                _roots.operands[-1].append(value_71)
                value_72 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_9, value_11, value_69, value_70, value_71)
                _roots.operands[-1].append(value_72)
                value_73 = _Cell(value_72)
                _roots.operands[-1].append(value_73)
                value_74 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_5, value_73)
            with _roots.heap.statement_context:
                value_75 = local_t2p_l20217_17357ae2e2_2.get()
                _roots.operands[-1].append(value_75)
                value_76 = _Cell(value_75)
                _roots.operands[-1].append(value_76)
                value_77 = local_t2p_l20215_d7bb933a3a_0.get()
                _roots.operands[-1].append(value_77)
                value_78 = _Cell(value_77)
                _roots.operands[-1].append(value_78)
                value_79 = local_t2p_l20216_93f9f88fcf_1.get()
                _roots.operands[-1].append(value_79)
                value_80 = _Cell(value_79)
                _roots.operands[-1].append(value_80)
                def value_81(capture0, capture1):
                    def invoke(argument2):
                        return unit_745a56857573.fn_welcome_backend_operations_t2p_async_734_f2770de897(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_82 = capture0.get()
                        value_83 = _Cell(value_82)
                        value_84 = capture1.get()
                        value_85 = _Cell(value_84)
                        return value_81(value_83, value_85)
                    return _Function(unit_745a56857573.fn_welcome_backend_operations_t2p_async_734_f2770de897, invoke, clone, state._function_code(unit_745a56857573.fn_welcome_backend_operations_t2p_async_734_f2770de897), (state, capture0, capture1,))
                value_86 = _roots.keep(value_81(value_78, value_80))
                value_87 = _Cell(value_86)
                _roots.operands[-1].append(value_87)
                value_88 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_76, value_87)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_welcome_backend_operations_t2p_async_324_2005a4bd1d = False
def fn_welcome_backend_operations_t2p_async_324_2005a4bd1d(state, local_t2p_l20347_c3bd0cec14_0, local_t2p_l20348_e727be10bc_1) -> None:
    "Generated function: fn_welcome_backend_operations_t2p_async_324_2005a4bd1d"
    global _linked_fn_welcome_backend_operations_t2p_async_324_2005a4bd1d, unit_864ee1baa6b1, unit_a28d0c353178, unit_be1e21d1ef0d, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_welcome_backend_operations_t2p_async_324_2005a4bd1d:
        from harness._translated.units.apps.desktop.src.welcome_backend_3be2ed6e33.functions import part_9 as unit_864ee1baa6b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_be1e21d1ef0d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_welcome_backend_operations_t2p_async_324_2005a4bd1d = True
    with state._heap.frame(state, (local_t2p_l20347_c3bd0cec14_0, local_t2p_l20348_e727be10bc_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l20348_e727be10bc_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell("Error")
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(True)
                _roots.operands[-1].append(value_6)
                value_7 = unit_be1e21d1ef0d.fn_t2p_rt_globals_ts_jsGlobalRead_9648____15dcfbb72f(state, value_5, value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                with _roots.heap.scope_context:
                    try:
                        value_9 = "desktop welcome: missing settings namespaces"
                        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_9,))
                        value_11 = _Cell(value_10)
                        value_12 = _Vector([value_11], 1)
                        local_t2p_l20349_c2c677d4b6_12 = _roots.bind(_Cell(value_12))
                    finally:
                        _roots.heap.poll()
                    value_14 = _roots.keep(local_t2p_l20349_c2c677d4b6_12)
                    value_15 = _roots.keep(value_14)
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = unit_de618a50001c.fn_t2p_rt_core_ts_jsConstruct_74847____499d9d6628(state, value_8, value_16)
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_4, value_18)
            with _roots.heap.statement_context:
                value_20 = local_t2p_l20348_e727be10bc_1.get()
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                value_22 = local_t2p_l20347_c3bd0cec14_0.get()
                _roots.operands[-1].append(value_22)
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                def value_24(capture0):
                    def invoke(argument1):
                        return unit_864ee1baa6b1.fn_welcome_backend_operations_t2p_async_324_b4a043f820(state, capture0, _Cell(argument1))
                    def clone():
                        value_25 = capture0.get()
                        value_26 = _Cell(value_25)
                        return value_24(value_26)
                    return _Function(unit_864ee1baa6b1.fn_welcome_backend_operations_t2p_async_324_b4a043f820, invoke, clone, state._function_code(unit_864ee1baa6b1.fn_welcome_backend_operations_t2p_async_324_b4a043f820), (state, capture0,))
                value_27 = _roots.keep(value_24(value_23))
                value_28 = _Cell(value_27)
                _roots.operands[-1].append(value_28)
                value_29 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_21, value_28)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_welcome_backend_operations_t2p_async_218_e94041e7fc = False
def fn_welcome_backend_operations_t2p_async_218_e94041e7fc(state, local_t2p_l20415_25b33d2d10_0, local_t2p_l20416_ce39d68bc9_1, local_t2p_l20417_42f561a227_2, local_t2p_l20418_01bddbfab8_3) -> None:
    "Generated function: fn_welcome_backend_operations_t2p_async_218_e94041e7fc"
    global _linked_fn_welcome_backend_operations_t2p_async_218_e94041e7fc, unit_0dbb823a3b2b, unit_a28d0c353178
    if not _linked_fn_welcome_backend_operations_t2p_async_218_e94041e7fc:
        from harness._translated.units.apps.desktop.src.welcome_backend_3be2ed6e33.functions import part_4 as unit_0dbb823a3b2b
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_welcome_backend_operations_t2p_async_218_e94041e7fc = True
    with state._heap.frame(state, (local_t2p_l20415_25b33d2d10_0, local_t2p_l20416_ce39d68bc9_1, local_t2p_l20417_42f561a227_2, local_t2p_l20418_01bddbfab8_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l20418_01bddbfab8_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l20418_01bddbfab8_3.get()
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = local_t2p_l20415_25b33d2d10_0.get()
                _roots.operands[-1].append(value_11)
                value_12 = _storage._copy_37f69ecb266d05(value_11, False)
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = local_t2p_l20416_ce39d68bc9_1.get()
                _roots.operands[-1].append(value_14)
                value_15 = _storage._copy_37f69ecb266d05(value_14, False)
                _roots.operands[-1].append(value_15)
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = local_t2p_l20417_42f561a227_2.get()
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                def value_19(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_0dbb823a3b2b.fn_welcome_backend_operations_t2p_async_218_3cf27d7863(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_20 = capture0.get()
                        value_21 = _storage._copy_37f69ecb266d05(value_20, True)
                        value_22 = _Cell(value_21)
                        value_23 = capture1.get()
                        value_24 = _storage._copy_37f69ecb266d05(value_23, True)
                        value_25 = _Cell(value_24)
                        value_26 = capture2.get()
                        value_27 = _Cell(value_26)
                        return value_19(value_22, value_25, value_27)
                    return _Function(unit_0dbb823a3b2b.fn_welcome_backend_operations_t2p_async_218_3cf27d7863, invoke, clone, state._function_code(unit_0dbb823a3b2b.fn_welcome_backend_operations_t2p_async_218_3cf27d7863), (state, capture0, capture1, capture2,))
                value_28 = _roots.keep(value_19(value_13, value_16, value_18))
                value_29 = _Cell(value_28)
                _roots.operands[-1].append(value_29)
                value_30 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_13166____59ea1850e2(state, value_6, value_10, value_29)
            return None
        except _Return as returned:
            return returned.value
