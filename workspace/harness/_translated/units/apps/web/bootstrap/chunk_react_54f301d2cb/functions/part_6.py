# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_chunk_react_mjs_t2p_call_1260____7ad0179021 = False
def fn_chunk_react_mjs_t2p_call_1260____7ad0179021(state, local_t2p_l22_ac72df1520_0, local_t2p_l23_70c7383ef8_1, local_t2p_l24_80c640f929_2, local_t2p_l25_e68f9c066f_3, local_t2p_l26_3953cfda15_4, _by_value=False):
    "Generated function: fn_chunk_react_mjs_t2p_call_1260____7ad0179021"
    if not _by_value:
        local_t2p_l22_ac72df1520_0 = local_t2p_l22_ac72df1520_0._value if not local_t2p_l22_ac72df1520_0._state else local_t2p_l22_ac72df1520_0.get()
        local_t2p_l23_70c7383ef8_1 = local_t2p_l23_70c7383ef8_1._value if not local_t2p_l23_70c7383ef8_1._state else local_t2p_l23_70c7383ef8_1.get()
        local_t2p_l24_80c640f929_2 = local_t2p_l24_80c640f929_2._value if not local_t2p_l24_80c640f929_2._state else local_t2p_l24_80c640f929_2.get()
        local_t2p_l25_e68f9c066f_3 = local_t2p_l25_e68f9c066f_3._value if not local_t2p_l25_e68f9c066f_3._state else local_t2p_l25_e68f9c066f_3.get()
        local_t2p_l26_3953cfda15_4 = local_t2p_l26_3953cfda15_4._value if not local_t2p_l26_3953cfda15_4._state else local_t2p_l26_3953cfda15_4.get()
    global _linked_fn_chunk_react_mjs_t2p_call_1260____7ad0179021, unit_1cfbceb24bad, unit_51fda80c043a
    if not _linked_fn_chunk_react_mjs_t2p_call_1260____7ad0179021:
        from harness._translated.units.apps.web.bootstrap.chunk_react_54f301d2cb.functions import part_3 as unit_1cfbceb24bad
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_chunk_react_mjs_t2p_call_1260____7ad0179021 = True
    try:
        value_6 = local_t2p_l22_ac72df1520_0
        value_7 = local_t2p_l26_3953cfda15_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l23_70c7383ef8_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l24_80c640f929_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l25_e68f9c066f_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l26_3953cfda15_4
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 0.0, True)
        value_17 = _Cell(value_16)
        value_18 = unit_1cfbceb24bad.fn_chunk_react_mjs_t2p_fn_1260____408f92b380(state, value_6, value_8, value_10, value_12, value_14, value_17, True)
        return value_18
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_mjs_t2p_fn_6307____94f5780143 = False
def fn_chunk_react_mjs_t2p_fn_6307____94f5780143(state, local_t2p_l403_6b35d8057f_0, local_t2p_l404_5f22ac6c13_1, local_t2p_l405_1e5446f27f_2, local_t2p_l406_d8306e591d_3, local_t2p_l407_abe4c55afc_4, local_t2p_l408_0278637f05_5, local_t2p_l409_9f61996219_6, local_t2p_l410_988862de5b_7, _by_value=False):
    "Generated function: fn_chunk_react_mjs_t2p_fn_6307____94f5780143"
    if not _by_value:
        local_t2p_l403_6b35d8057f_0 = local_t2p_l403_6b35d8057f_0._value if not local_t2p_l403_6b35d8057f_0._state else local_t2p_l403_6b35d8057f_0.get()
        local_t2p_l408_0278637f05_5 = local_t2p_l408_0278637f05_5._value if not local_t2p_l408_0278637f05_5._state else local_t2p_l408_0278637f05_5.get()
        local_t2p_l409_9f61996219_6 = local_t2p_l409_9f61996219_6._value if not local_t2p_l409_9f61996219_6._state else local_t2p_l409_9f61996219_6.get()
        local_t2p_l410_988862de5b_7 = local_t2p_l410_988862de5b_7._value if not local_t2p_l410_988862de5b_7._state else local_t2p_l410_988862de5b_7.get()
    global _linked_fn_chunk_react_mjs_t2p_fn_6307____94f5780143, unit_1cfbceb24bad, unit_51fda80c043a, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_chunk_react_mjs_t2p_fn_6307____94f5780143:
        from harness._translated.units.apps.web.bootstrap.chunk_react_54f301d2cb.functions import part_3 as unit_1cfbceb24bad
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_chunk_react_mjs_t2p_fn_6307____94f5780143 = True
    try:
        value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "result", True, True)
        local_t2p_l411_d1da75cbbd_9 = value_9
        value_11 = local_t2p_l411_d1da75cbbd_9
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_11, value_12, True)
        value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "count", True, True)
        local_t2p_l412_d6f2a82f83_14 = value_14
        value_16 = local_t2p_l412_d6f2a82f83_14
        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_18 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_16, value_17, True)
        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        value_20 = _Cell(value_19)
        value_21 = local_t2p_l408_0278637f05_5
        value_22 = _Cell(value_21)
        value_23 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsLooseEqual_118140____381cfa57de(state, value_20, value_22)
        value_24 = value_23
        value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_24,))
        value_26 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_25, True)
        if value_26:
            value_27 = local_t2p_l408_0278637f05_5
            return value_27
        else:
            pass
        value_28 = local_t2p_l411_d1da75cbbd_9
        value_29 = _Vector([], 0)
        local_t2p_l413_db0194291d_29 = _Cell(value_29)
        value_31 = local_t2p_l413_db0194291d_29
        value_32 = value_31
        value_33 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_32, True)
        value_34 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_28, value_33, True)
        value_35 = local_t2p_l412_d6f2a82f83_14
        value_36 = 0.0
        value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_36,))
        value_38 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_35, value_37, True)
        value_39 = local_t2p_l403_6b35d8057f_0
        value_40 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_39, True)
        value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_42 = local_t2p_l408_0278637f05_5
        value_43 = _Cell(value_42)
        value_44 = local_t2p_l411_d1da75cbbd_9
        value_45 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_44, True)
        value_46 = _Cell(value_45)
        value_47 = ""
        value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_47,))
        value_49 = _Cell(value_48)
        value_50 = ""
        value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_50,))
        value_52 = _Cell(value_51)
        value_53 = local_t2p_l409_9f61996219_6
        value_54 = _Cell(value_53)
        value_55 = local_t2p_l410_988862de5b_7
        value_56 = _Cell(value_55)
        value_57 = local_t2p_l412_d6f2a82f83_14
        value_58 = _Cell(value_57)
        def value_59(capture0, capture1, capture2):
            def invoke(argument3, argument4, argument5, argument6):
                return unit_1cfbceb24bad.fn_chunk_react_mjs_t2p_call_6442____f46a3f1554(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
            def clone():
                value_60 = capture0._value if not capture0._state else capture0.get()
                value_61 = _storage._copy_e18b50ad06c684(value_60, True)
                value_62 = _Cell(value_61)
                value_63 = capture1._value if not capture1._state else capture1.get()
                value_64 = _storage._copy_e18b50ad06c684(value_63, True)
                value_65 = _Cell(value_64)
                value_66 = capture2._value if not capture2._state else capture2.get()
                value_67 = _Cell(value_66)
                return value_59(value_62, value_65, value_67)
            return _Function(unit_1cfbceb24bad.fn_chunk_react_mjs_t2p_call_6442____f46a3f1554, invoke, clone, state._function_code(unit_1cfbceb24bad.fn_chunk_react_mjs_t2p_call_6442____f46a3f1554), (state, capture0, capture1, capture2,))
        value_68 = value_59(value_54, value_56, value_58)
        value_69 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "function(child){return func.call(context,child,count++)}", True, True, value_68, True)
        value_70 = _Cell(value_69)
        value_71 = _Vector([value_43, value_46, value_49, value_52, value_70], 5)
        local_t2p_l414_2e85eb511f_71 = _Cell(value_71)
        value_73 = local_t2p_l414_2e85eb511f_71
        value_74 = value_73
        value_75 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_40, value_41, value_74, "mapIntoArray", True, True)
        value_76 = local_t2p_l411_d1da75cbbd_9
        value_77 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_76, True)
        return value_77
        value_78 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_78
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_mjs_t2p_call_8354____cdb7f208a2 = False
def fn_chunk_react_mjs_t2p_call_8354____cdb7f208a2(state, local_t2p_l568_4d938ee070_0, local_t2p_l569_e4066fede4_1, local_t2p_l570_031a6232cd_2, local_t2p_l571_1d9b267f7c_3, local_t2p_l572_9c6a68fa26_4, local_t2p_l573_faea95a5e7_5, local_t2p_l574_0796ad2be3_6, _by_value=False):
    "Generated function: fn_chunk_react_mjs_t2p_call_8354____cdb7f208a2"
    if not _by_value:
        local_t2p_l568_4d938ee070_0 = local_t2p_l568_4d938ee070_0._value if not local_t2p_l568_4d938ee070_0._state else local_t2p_l568_4d938ee070_0.get()
        local_t2p_l569_e4066fede4_1 = local_t2p_l569_e4066fede4_1._value if not local_t2p_l569_e4066fede4_1._state else local_t2p_l569_e4066fede4_1.get()
        local_t2p_l570_031a6232cd_2 = local_t2p_l570_031a6232cd_2._value if not local_t2p_l570_031a6232cd_2._state else local_t2p_l570_031a6232cd_2.get()
        local_t2p_l571_1d9b267f7c_3 = local_t2p_l571_1d9b267f7c_3._value if not local_t2p_l571_1d9b267f7c_3._state else local_t2p_l571_1d9b267f7c_3.get()
        local_t2p_l572_9c6a68fa26_4 = local_t2p_l572_9c6a68fa26_4._value if not local_t2p_l572_9c6a68fa26_4._state else local_t2p_l572_9c6a68fa26_4.get()
        local_t2p_l573_faea95a5e7_5 = local_t2p_l573_faea95a5e7_5._value if not local_t2p_l573_faea95a5e7_5._state else local_t2p_l573_faea95a5e7_5.get()
        local_t2p_l574_0796ad2be3_6 = local_t2p_l574_0796ad2be3_6._value if not local_t2p_l574_0796ad2be3_6._state else local_t2p_l574_0796ad2be3_6.get()
    global _linked_fn_chunk_react_mjs_t2p_call_8354____cdb7f208a2, unit_1cfbceb24bad, unit_51fda80c043a
    if not _linked_fn_chunk_react_mjs_t2p_call_8354____cdb7f208a2:
        from harness._translated.units.apps.web.bootstrap.chunk_react_54f301d2cb.functions import part_3 as unit_1cfbceb24bad
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_chunk_react_mjs_t2p_call_8354____cdb7f208a2 = True
    try:
        value_8 = local_t2p_l568_4d938ee070_0
        value_9 = local_t2p_l569_e4066fede4_1
        value_10 = local_t2p_l570_031a6232cd_2
        value_11 = local_t2p_l574_0796ad2be3_6
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l571_1d9b267f7c_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l572_9c6a68fa26_4
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l573_faea95a5e7_5
        value_18 = _Cell(value_17)
        value_19 = local_t2p_l574_0796ad2be3_6
        value_20 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_19, 0.0, True)
        value_21 = unit_1cfbceb24bad.fn_chunk_react_mjs_t2p_fn_8354____dbb828e93a(state, value_8, value_9, value_10, value_12, value_14, value_16, value_18, value_20, True)
        return value_21
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_mjs_t2p_call_8824____0a5f397396 = False
def fn_chunk_react_mjs_t2p_call_8824____0a5f397396(state, local_t2p_l715_cfe8407563_0, local_t2p_l716_627dc18c6e_1, local_t2p_l717_52e2ccf3b4_2, local_t2p_l718_7619bdef54_3, local_t2p_l719_923b901014_4, _by_value=False):
    "Generated function: fn_chunk_react_mjs_t2p_call_8824____0a5f397396"
    if not _by_value:
        local_t2p_l715_cfe8407563_0 = local_t2p_l715_cfe8407563_0._value if not local_t2p_l715_cfe8407563_0._state else local_t2p_l715_cfe8407563_0.get()
        local_t2p_l716_627dc18c6e_1 = local_t2p_l716_627dc18c6e_1._value if not local_t2p_l716_627dc18c6e_1._state else local_t2p_l716_627dc18c6e_1.get()
        local_t2p_l717_52e2ccf3b4_2 = local_t2p_l717_52e2ccf3b4_2._value if not local_t2p_l717_52e2ccf3b4_2._state else local_t2p_l717_52e2ccf3b4_2.get()
        local_t2p_l718_7619bdef54_3 = local_t2p_l718_7619bdef54_3._value if not local_t2p_l718_7619bdef54_3._state else local_t2p_l718_7619bdef54_3.get()
        local_t2p_l719_923b901014_4 = local_t2p_l719_923b901014_4._value if not local_t2p_l719_923b901014_4._state else local_t2p_l719_923b901014_4.get()
    global _linked_fn_chunk_react_mjs_t2p_call_8824____0a5f397396, unit_1cfbceb24bad, unit_51fda80c043a
    if not _linked_fn_chunk_react_mjs_t2p_call_8824____0a5f397396:
        from harness._translated.units.apps.web.bootstrap.chunk_react_54f301d2cb.functions import part_3 as unit_1cfbceb24bad
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_chunk_react_mjs_t2p_call_8824____0a5f397396 = True
    try:
        value_6 = local_t2p_l715_cfe8407563_0
        value_7 = local_t2p_l719_923b901014_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l716_627dc18c6e_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l717_52e2ccf3b4_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l718_7619bdef54_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l719_923b901014_4
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 0.0, True)
        value_17 = unit_1cfbceb24bad.fn_chunk_react_mjs_t2p_fn_8824____67a84cbd1d(state, value_6, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_mjs_t2p_fn_11801____2e37922a3c = False
def fn_chunk_react_mjs_t2p_fn_11801____2e37922a3c(state, local_t2p_l955_ed4038ec66_0, local_t2p_l956_b36f784e82_1, local_t2p_l957_c869e195b8_2, local_t2p_l958_98f1915cd5_3, local_t2p_l959_2bb5b029e5_4, local_t2p_l960_822107ecc4_5, local_t2p_l961_2d46d8b4ae_6, _by_value=False):
    "Generated function: fn_chunk_react_mjs_t2p_fn_11801____2e37922a3c"
    if not _by_value:
        local_t2p_l955_ed4038ec66_0 = local_t2p_l955_ed4038ec66_0._value if not local_t2p_l955_ed4038ec66_0._state else local_t2p_l955_ed4038ec66_0.get()
        local_t2p_l956_b36f784e82_1 = local_t2p_l956_b36f784e82_1._value if not local_t2p_l956_b36f784e82_1._state else local_t2p_l956_b36f784e82_1.get()
        local_t2p_l961_2d46d8b4ae_6 = local_t2p_l961_2d46d8b4ae_6._value if not local_t2p_l961_2d46d8b4ae_6._state else local_t2p_l961_2d46d8b4ae_6.get()
    global _linked_fn_chunk_react_mjs_t2p_fn_11801____2e37922a3c, unit_232313f05355, unit_7b3fe7ddb961, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_chunk_react_mjs_t2p_fn_11801____2e37922a3c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_chunk_react_mjs_t2p_fn_11801____2e37922a3c = True
    try:
        value_8 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l962_0bd80b9ec5_8 = value_8
        value_10 = local_t2p_l962_0bd80b9ec5_8
        value_11 = local_t2p_l955_ed4038ec66_0
        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_11, True)
        value_13 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_10, "$$typeof", value_12, True)
        value_14 = local_t2p_l962_0bd80b9ec5_8
        value_15 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l963_56f6105e34_15 = value_15
        value_17 = local_t2p_l963_56f6105e34_15
        value_18 = 1.0
        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_18,))
        value_20 = unit_de618a50001c.fn_t2p_rt_core_ts_jsNegate_157033____b480cfc7b5(state, value_19, True)
        value_21 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_17, "_status", value_20, True)
        value_22 = local_t2p_l963_56f6105e34_15
        value_23 = local_t2p_l961_2d46d8b4ae_6
        value_24 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_22, "_result", value_23, True)
        value_25 = local_t2p_l963_56f6105e34_15
        value_26 = value_25
        value_27 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_14, "_payload", value_26, True)
        value_28 = local_t2p_l962_0bd80b9ec5_8
        value_29 = local_t2p_l956_b36f784e82_1
        value_30 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_29, True)
        value_31 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_28, "_init", value_30, True)
        value_32 = local_t2p_l962_0bd80b9ec5_8
        value_33 = value_32
        return value_33
        value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_34
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_mjs_t2p_call_11801____731a4c2ce8 = False
def fn_chunk_react_mjs_t2p_call_11801____731a4c2ce8(state, local_t2p_l964_7a71a6f838_0, local_t2p_l965_1be1a4cd78_1, local_t2p_l966_8e3c83d514_2, local_t2p_l967_d5ebaad8cd_3, local_t2p_l968_65a52202e9_4, local_t2p_l969_1e297a988f_5, _by_value=False):
    "Generated function: fn_chunk_react_mjs_t2p_call_11801____731a4c2ce8"
    if not _by_value:
        local_t2p_l964_7a71a6f838_0 = local_t2p_l964_7a71a6f838_0._value if not local_t2p_l964_7a71a6f838_0._state else local_t2p_l964_7a71a6f838_0.get()
        local_t2p_l965_1be1a4cd78_1 = local_t2p_l965_1be1a4cd78_1._value if not local_t2p_l965_1be1a4cd78_1._state else local_t2p_l965_1be1a4cd78_1.get()
        local_t2p_l966_8e3c83d514_2 = local_t2p_l966_8e3c83d514_2._value if not local_t2p_l966_8e3c83d514_2._state else local_t2p_l966_8e3c83d514_2.get()
        local_t2p_l967_d5ebaad8cd_3 = local_t2p_l967_d5ebaad8cd_3._value if not local_t2p_l967_d5ebaad8cd_3._state else local_t2p_l967_d5ebaad8cd_3.get()
        local_t2p_l968_65a52202e9_4 = local_t2p_l968_65a52202e9_4._value if not local_t2p_l968_65a52202e9_4._state else local_t2p_l968_65a52202e9_4.get()
        local_t2p_l969_1e297a988f_5 = local_t2p_l969_1e297a988f_5._value if not local_t2p_l969_1e297a988f_5._state else local_t2p_l969_1e297a988f_5.get()
    global _linked_fn_chunk_react_mjs_t2p_call_11801____731a4c2ce8, unit_51fda80c043a
    if not _linked_fn_chunk_react_mjs_t2p_call_11801____731a4c2ce8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_chunk_react_mjs_t2p_call_11801____731a4c2ce8 = True
    try:
        value_7 = local_t2p_l964_7a71a6f838_0
        value_8 = local_t2p_l965_1be1a4cd78_1
        value_9 = local_t2p_l969_1e297a988f_5
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l966_8e3c83d514_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l967_d5ebaad8cd_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l968_65a52202e9_4
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l969_1e297a988f_5
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 0.0, True)
        value_19 = fn_chunk_react_mjs_t2p_fn_11801____2e37922a3c(state, value_7, value_8, value_10, value_12, value_14, value_16, value_18, True)
        return value_19
        return None
    except _Return as returned:
        return returned.value
