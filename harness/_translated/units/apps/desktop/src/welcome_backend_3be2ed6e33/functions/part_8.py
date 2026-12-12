# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_welcome_backend_operations_t2p_async_734_a21d0a0eee = False
def fn_welcome_backend_operations_t2p_async_734_a21d0a0eee(state, local_t2p_l20167_93207a2643_0, local_t2p_l20168_6109074450_1, local_t2p_l20169_fbdaaf497c_2) -> None:
    "Generated function: fn_welcome_backend_operations_t2p_async_734_a21d0a0eee"
    global _linked_fn_welcome_backend_operations_t2p_async_734_a21d0a0eee, unit_a28d0c353178, unit_e82cb14f5374
    if not _linked_fn_welcome_backend_operations_t2p_async_734_a21d0a0eee:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.welcome_backend_3be2ed6e33.functions import part_f as unit_e82cb14f5374
        _linked_fn_welcome_backend_operations_t2p_async_734_a21d0a0eee = True
    with state._heap.frame(state, (local_t2p_l20167_93207a2643_0, local_t2p_l20168_6109074450_1, local_t2p_l20169_fbdaaf497c_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l20169_fbdaaf497c_2.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell("apiKey_7347")
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l20169_fbdaaf497c_2.get()
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_5920___9e33b854ee(state, value_5, value_6, value_10)
            with _roots.heap.statement_context:
                value_12 = local_t2p_l20169_fbdaaf497c_2.get()
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = local_t2p_l20167_93207a2643_0.get()
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = local_t2p_l20168_6109074450_1.get()
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                def value_18(capture0, capture1):
                    def invoke(argument2):
                        return unit_e82cb14f5374.fn_welcome_backend_operations_t2p_async_734_7b57eb4175(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_19 = capture0.get()
                        value_20 = _Cell(value_19)
                        value_21 = capture1.get()
                        value_22 = _Cell(value_21)
                        return value_18(value_20, value_22)
                    return _Function(unit_e82cb14f5374.fn_welcome_backend_operations_t2p_async_734_7b57eb4175, invoke, clone, state._function_code(unit_e82cb14f5374.fn_welcome_backend_operations_t2p_async_734_7b57eb4175), (state, capture0, capture1,))
                value_23 = _roots.keep(value_18(value_15, value_17))
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_13, value_24)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_welcome_backend_operations_t2p_async_734_f2d98ce328 = False
def fn_welcome_backend_operations_t2p_async_734_f2d98ce328(state, local_t2p_l20238_49e8a3f4ca_0, local_t2p_l20239_c2d40d2d77_1, local_t2p_l20240_df175a6c87_2) -> None:
    "Generated function: fn_welcome_backend_operations_t2p_async_734_f2d98ce328"
    global _linked_fn_welcome_backend_operations_t2p_async_734_f2d98ce328, unit_a28d0c353178, unit_b25f96b6f6fa
    if not _linked_fn_welcome_backend_operations_t2p_async_734_f2d98ce328:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.welcome_backend_3be2ed6e33.functions import part_2 as unit_b25f96b6f6fa
        _linked_fn_welcome_backend_operations_t2p_async_734_f2d98ce328 = True
    with state._heap.frame(state, (local_t2p_l20238_49e8a3f4ca_0, local_t2p_l20239_c2d40d2d77_1, local_t2p_l20240_df175a6c87_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l20240_df175a6c87_2.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l20238_49e8a3f4ca_0.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l20239_c2d40d2d77_1.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                def value_10(capture0, capture1):
                    def invoke(argument2):
                        return unit_b25f96b6f6fa.fn_welcome_backend_operations_t2p_async_734_64b82efa3e(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_11 = capture0.get()
                        value_12 = _Cell(value_11)
                        value_13 = capture1.get()
                        value_14 = _Cell(value_13)
                        return value_10(value_12, value_14)
                    return _Function(unit_b25f96b6f6fa.fn_welcome_backend_operations_t2p_async_734_64b82efa3e, invoke, clone, state._function_code(unit_b25f96b6f6fa.fn_welcome_backend_operations_t2p_async_734_64b82efa3e), (state, capture0, capture1,))
                value_15 = _roots.keep(value_10(value_7, value_9))
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_5, value_16)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_welcome_backend_operations_t2p_async_734_6159b4b483 = False
def fn_welcome_backend_operations_t2p_async_734_6159b4b483(state, local_t2p_l20252_5d2fd147b4_0, local_t2p_l20253_72d1b40add_1, local_t2p_l20254_9dfd161c80_2) -> None:
    "Generated function: fn_welcome_backend_operations_t2p_async_734_6159b4b483"
    global _linked_fn_welcome_backend_operations_t2p_async_734_6159b4b483, unit_a28d0c353178
    if not _linked_fn_welcome_backend_operations_t2p_async_734_6159b4b483:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_welcome_backend_operations_t2p_async_734_6159b4b483 = True
    with state._heap.frame(state, (local_t2p_l20252_5d2fd147b4_0, local_t2p_l20253_72d1b40add_1, local_t2p_l20254_9dfd161c80_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l20254_9dfd161c80_2.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l20254_9dfd161c80_2.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_7)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_9986____3ad9493402(state, value_5, value_9)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_welcome_backend_operations_t2p_async_324_c34ad0f245 = False
def fn_welcome_backend_operations_t2p_async_324_c34ad0f245(state, local_t2p_l20312_9c211848e7_0, local_t2p_l20313_20feace984_1) -> None:
    "Generated function: fn_welcome_backend_operations_t2p_async_324_c34ad0f245"
    global _linked_fn_welcome_backend_operations_t2p_async_324_c34ad0f245, unit_519ce1447911, unit_a28d0c353178, unit_be1e21d1ef0d, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_welcome_backend_operations_t2p_async_324_c34ad0f245:
        from harness._translated.units.apps.desktop.src.welcome_backend_3be2ed6e33.functions import part_a as unit_519ce1447911
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_be1e21d1ef0d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_welcome_backend_operations_t2p_async_324_c34ad0f245 = True
    with state._heap.frame(state, (local_t2p_l20312_9c211848e7_0, local_t2p_l20313_20feace984_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l20313_20feace984_1.get()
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
                        value_9 = "desktop welcome: missing official DeepSeek credential reference"
                        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_9,))
                        value_11 = _Cell(value_10)
                        value_12 = _Vector([value_11], 1)
                        local_t2p_l20314_a1eca5c81a_12 = _roots.bind(_Cell(value_12))
                    finally:
                        _roots.heap.poll()
                    value_14 = _roots.keep(local_t2p_l20314_a1eca5c81a_12)
                    value_15 = _roots.keep(value_14)
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = unit_de618a50001c.fn_t2p_rt_core_ts_jsConstruct_74847____499d9d6628(state, value_8, value_16)
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_4, value_18)
            with _roots.heap.statement_context:
                value_20 = local_t2p_l20313_20feace984_1.get()
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                value_22 = local_t2p_l20312_9c211848e7_0.get()
                _roots.operands[-1].append(value_22)
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                def value_24(capture0):
                    def invoke(argument1):
                        return unit_519ce1447911.fn_welcome_backend_operations_t2p_async_324_d9d4e97d27(state, capture0, _Cell(argument1))
                    def clone():
                        value_25 = capture0.get()
                        value_26 = _Cell(value_25)
                        return value_24(value_26)
                    return _Function(unit_519ce1447911.fn_welcome_backend_operations_t2p_async_324_d9d4e97d27, invoke, clone, state._function_code(unit_519ce1447911.fn_welcome_backend_operations_t2p_async_324_d9d4e97d27), (state, capture0,))
                value_27 = _roots.keep(value_24(value_23))
                value_28 = _Cell(value_27)
                _roots.operands[-1].append(value_28)
                value_29 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_21, value_28)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_welcome_backend_operations_t2p_fn_3531___33a1437e8c = False
def fn_welcome_backend_operations_t2p_fn_3531___33a1437e8c(state, local_t2p_l20341_8115c15428_0, local_t2p_l20342_5da8ed61c5_1, local_t2p_l20343_7bdb70f484_2, local_t2p_l20344_91fe2bfeeb_3):
    "Generated function: fn_welcome_backend_operations_t2p_fn_3531___33a1437e8c"
    global _linked_fn_welcome_backend_operations_t2p_fn_3531___33a1437e8c, unit_0042dd30bf95, unit_232313f05355, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_d79bc5f7d0bd
    if not _linked_fn_welcome_backend_operations_t2p_fn_3531___33a1437e8c:
        from harness._translated.units.apps.desktop.src.welcome_backend_3be2ed6e33.functions import part_c as unit_0042dd30bf95
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_welcome_backend_operations_t2p_fn_3531___33a1437e8c = True
    with state._heap.frame(state, (local_t2p_l20341_8115c15428_0, local_t2p_l20342_5da8ed61c5_1, local_t2p_l20343_7bdb70f484_2, local_t2p_l20344_91fe2bfeeb_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_5 = _Cell("t2p_main_apps_desktop_src_welcome_backend_ts:1394")
                        _roots.operands[-1].append(value_5)
                        value_6 = _Cell("record")
                        _roots.operands[-1].append(value_6)
                        value_7 = _Cell(1.0)
                        _roots.operands[-1].append(value_7)
                        value_8 = _Cell("")
                        _roots.operands[-1].append(value_8)
                        value_9 = _Cell(True)
                        _roots.operands[-1].append(value_9)
                        value_10 = _Cell(True)
                        _roots.operands[-1].append(value_10)
                        def value_11():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_0042dd30bf95.fn_welcome_backend_operations_t2p_call_t2p__12c55d08ee(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_11()
                            return _Function(unit_0042dd30bf95.fn_welcome_backend_operations_t2p_call_t2p__12c55d08ee, invoke, clone, state._function_code(unit_0042dd30bf95.fn_welcome_backend_operations_t2p_call_t2p__12c55d08ee), (state, ))
                        value_12 = _roots.keep(value_11())
                        value_13 = _Cell(value_12)
                        _roots.operands[-1].append(value_13)
                        value_14 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_5, value_6, value_7, value_8, value_9, value_10, value_13)
                        _roots.operands[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _roots.operands[-1].append(value_15)
                        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                        _roots.operands[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _roots.operands[-1].append(value_17)
                        with _roots.heap.scope_context:
                            try:
                                value_18 = local_t2p_l20344_91fe2bfeeb_3.get()
                                value_19 = _storage._copy_37f69ecb266d05(value_18, False)
                                value_20 = _Cell(value_19)
                                value_21 = _Vector([value_20], 1)
                                local_t2p_l20345_b4023ac88a_21 = _roots.bind(_Cell(value_21))
                            finally:
                                _roots.heap.poll()
                            value_23 = _roots.keep(local_t2p_l20345_b4023ac88a_21)
                            value_24 = _roots.keep(value_23)
                        value_25 = _Cell(value_24)
                        _roots.operands[-1].append(value_25)
                        value_26 = _Cell("record")
                        _roots.operands[-1].append(value_26)
                        value_27 = _Cell(True)
                        _roots.operands[-1].append(value_27)
                        value_28 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_15, value_17, value_25, value_26, value_27)
                        _roots.operands[-1].append(value_28)
                        local_t2p_l20346_bbb39190d5_28 = _roots.bind(_Cell(value_28))
                    value_30 = local_t2p_l20346_bbb39190d5_28.get()
                    _roots.operands[-1].append(value_30)
                    value_31 = _storage._copy_37f69ecb266d05(value_30, False)
                    _roots.operands[-1].append(value_31)
                    value_32 = _Cell(value_31)
                    _roots.operands[-1].append(value_32)
                    value_33 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_32)
                    if value_33:
                        value_35 = local_t2p_l20344_91fe2bfeeb_3.get()
                        _roots.operands[-1].append(value_35)
                        value_36 = _storage._copy_37f69ecb266d05(value_35, False)
                        _roots.operands[-1].append(value_36)
                        value_37 = _Cell(value_36)
                        _roots.operands[-1].append(value_37)
                        value_38 = _Cell("ns")
                        _roots.operands[-1].append(value_38)
                        value_39 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_37, value_38)
                        _roots.operands[-1].append(value_39)
                        value_40 = _Cell(value_39)
                        _roots.operands[-1].append(value_40)
                        value_41 = "llm-deepseek"
                        value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_41,))
                        _roots.operands[-1].append(value_42)
                        value_43 = _Cell(value_42)
                        _roots.operands[-1].append(value_43)
                        value_44 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_40, value_43)
                        value_45 = value_44
                        value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_45,))
                        _roots.operands[-1].append(value_46)
                        value_34 = value_46
                    else:
                        value_47 = local_t2p_l20346_bbb39190d5_28.get()
                        _roots.operands[-1].append(value_47)
                        value_48 = _storage._copy_37f69ecb266d05(value_47, False)
                        _roots.operands[-1].append(value_48)
                        value_34 = value_48
                    value_49 = _roots.keep(value_34)
                _roots.operands[0].append(value_49)
                return value_49
            return None
        except _Return as returned:
            return returned.value

_linked_fn_welcome_backend_operations_t2p_async_218_0a22b25195 = False
def fn_welcome_backend_operations_t2p_async_218_0a22b25195(state, local_t2p_l20443_af0d05cd4b_0, local_t2p_l20444_2508422d14_1, local_t2p_l20445_3e00aac411_2, local_t2p_l20446_e43ca8d645_3) -> None:
    "Generated function: fn_welcome_backend_operations_t2p_async_218_0a22b25195"
    global _linked_fn_welcome_backend_operations_t2p_async_218_0a22b25195, unit_745a56857573, unit_a28d0c353178
    if not _linked_fn_welcome_backend_operations_t2p_async_218_0a22b25195:
        from harness._translated.units.apps.desktop.src.welcome_backend_3be2ed6e33.functions import part_b as unit_745a56857573
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_welcome_backend_operations_t2p_async_218_0a22b25195 = True
    with state._heap.frame(state, (local_t2p_l20443_af0d05cd4b_0, local_t2p_l20444_2508422d14_1, local_t2p_l20445_3e00aac411_2, local_t2p_l20446_e43ca8d645_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l20446_e43ca8d645_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell("envelope_2843")
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l20446_e43ca8d645_3.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_9)
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_5920___9e33b854ee(state, value_6, value_7, value_11)
            with _roots.heap.statement_context:
                value_13 = local_t2p_l20446_e43ca8d645_3.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = local_t2p_l20443_af0d05cd4b_0.get()
                _roots.operands[-1].append(value_15)
                value_16 = _storage._copy_37f69ecb266d05(value_15, False)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = local_t2p_l20444_2508422d14_1.get()
                _roots.operands[-1].append(value_18)
                value_19 = _storage._copy_37f69ecb266d05(value_18, False)
                _roots.operands[-1].append(value_19)
                value_20 = _Cell(value_19)
                _roots.operands[-1].append(value_20)
                value_21 = local_t2p_l20445_3e00aac411_2.get()
                _roots.operands[-1].append(value_21)
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                def value_23(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_745a56857573.fn_welcome_backend_operations_t2p_async_218_ae7248b0b2(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_24 = capture0.get()
                        value_25 = _storage._copy_37f69ecb266d05(value_24, True)
                        value_26 = _Cell(value_25)
                        value_27 = capture1.get()
                        value_28 = _storage._copy_37f69ecb266d05(value_27, True)
                        value_29 = _Cell(value_28)
                        value_30 = capture2.get()
                        value_31 = _Cell(value_30)
                        return value_23(value_26, value_29, value_31)
                    return _Function(unit_745a56857573.fn_welcome_backend_operations_t2p_async_218_ae7248b0b2, invoke, clone, state._function_code(unit_745a56857573.fn_welcome_backend_operations_t2p_async_218_ae7248b0b2), (state, capture0, capture1, capture2,))
                value_32 = _roots.keep(value_23(value_17, value_20, value_22))
                value_33 = _Cell(value_32)
                _roots.operands[-1].append(value_33)
                value_34 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_14, value_33)
            return None
        except _Return as returned:
            return returned.value
