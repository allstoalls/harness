# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_welcome_backend_operations_t2p_async_734_cc10805855 = False
def fn_welcome_backend_operations_t2p_async_734_cc10805855(state, local_t2p_l20164_cd4f72c46b_0, local_t2p_l20165_3472762d5b_1, local_t2p_l20166_2ed8938038_2) -> None:
    "Generated function: fn_welcome_backend_operations_t2p_async_734_cc10805855"
    global _linked_fn_welcome_backend_operations_t2p_async_734_cc10805855, unit_45f7db106220, unit_a28d0c353178
    if not _linked_fn_welcome_backend_operations_t2p_async_734_cc10805855:
        from harness._translated.units.apps.desktop.src.welcome_backend_3be2ed6e33.functions import part_8 as unit_45f7db106220
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_welcome_backend_operations_t2p_async_734_cc10805855 = True
    with state._heap.frame(state, (local_t2p_l20164_cd4f72c46b_0, local_t2p_l20165_3472762d5b_1, local_t2p_l20166_2ed8938038_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l20166_2ed8938038_2.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l20166_2ed8938038_2.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell("@t2:async:7347:7353:parameterInput")
                _roots.operands[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_7, value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_5, value_10)
            with _roots.heap.statement_context:
                value_12 = local_t2p_l20166_2ed8938038_2.get()
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = local_t2p_l20164_cd4f72c46b_0.get()
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = local_t2p_l20165_3472762d5b_1.get()
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                def value_18(capture0, capture1):
                    def invoke(argument2):
                        return unit_45f7db106220.fn_welcome_backend_operations_t2p_async_734_a21d0a0eee(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_19 = capture0.get()
                        value_20 = _Cell(value_19)
                        value_21 = capture1.get()
                        value_22 = _Cell(value_21)
                        return value_18(value_20, value_22)
                    return _Function(unit_45f7db106220.fn_welcome_backend_operations_t2p_async_734_a21d0a0eee, invoke, clone, state._function_code(unit_45f7db106220.fn_welcome_backend_operations_t2p_async_734_a21d0a0eee), (state, capture0, capture1,))
                value_23 = _roots.keep(value_18(value_15, value_17))
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_13, value_24)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_welcome_backend_operations_t2p_async_734_1375bd6f47 = False
def fn_welcome_backend_operations_t2p_async_734_1375bd6f47(state, local_t2p_l20186_05a4f3c319_0, local_t2p_l20187_7847986fff_1, local_t2p_l20188_da9fd5e006_2) -> None:
    "Generated function: fn_welcome_backend_operations_t2p_async_734_1375bd6f47"
    global _linked_fn_welcome_backend_operations_t2p_async_734_1375bd6f47, unit_a28d0c353178, unit_e82cb14f5374
    if not _linked_fn_welcome_backend_operations_t2p_async_734_1375bd6f47:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.welcome_backend_3be2ed6e33.functions import part_f as unit_e82cb14f5374
        _linked_fn_welcome_backend_operations_t2p_async_734_1375bd6f47 = True
    with state._heap.frame(state, (local_t2p_l20186_05a4f3c319_0, local_t2p_l20187_7847986fff_1, local_t2p_l20188_da9fd5e006_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l20188_da9fd5e006_2.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell("ref_7448")
                _roots.operands[-1].append(value_6)
                value_7 = _Cell("ref")
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(False)
                _roots.operands[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_4329____2c31de7960(state, value_5, value_6, value_7, value_8)
            with _roots.heap.statement_context:
                value_10 = local_t2p_l20188_da9fd5e006_2.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = local_t2p_l20186_05a4f3c319_0.get()
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = local_t2p_l20187_7847986fff_1.get()
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                def value_16(capture0, capture1):
                    def invoke(argument2):
                        return unit_e82cb14f5374.fn_welcome_backend_operations_t2p_async_734_5fa8735102(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_17 = capture0.get()
                        value_18 = _Cell(value_17)
                        value_19 = capture1.get()
                        value_20 = _Cell(value_19)
                        return value_16(value_18, value_20)
                    return _Function(unit_e82cb14f5374.fn_welcome_backend_operations_t2p_async_734_5fa8735102, invoke, clone, state._function_code(unit_e82cb14f5374.fn_welcome_backend_operations_t2p_async_734_5fa8735102), (state, capture0, capture1,))
                value_21 = _roots.keep(value_16(value_13, value_15))
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_11, value_22)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_welcome_backend_operations_t2p_async_734_c1b463fe73 = False
def fn_welcome_backend_operations_t2p_async_734_c1b463fe73(state, local_t2p_l20209_2e82b4c1e6_0, local_t2p_l20210_d847fd3fd4_1, local_t2p_l20211_000a90d550_2) -> None:
    "Generated function: fn_welcome_backend_operations_t2p_async_734_c1b463fe73"
    global _linked_fn_welcome_backend_operations_t2p_async_734_c1b463fe73, unit_7b3fe7ddb961, unit_a28d0c353178, unit_be1e21d1ef0d, unit_d79bc5f7d0bd
    if not _linked_fn_welcome_backend_operations_t2p_async_734_c1b463fe73:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_be1e21d1ef0d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_welcome_backend_operations_t2p_async_734_c1b463fe73 = True
    with state._heap.frame(state, (local_t2p_l20209_2e82b4c1e6_0, local_t2p_l20210_d847fd3fd4_1, local_t2p_l20211_000a90d550_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l20211_000a90d550_2.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l20211_000a90d550_2.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell("ref_7448")
                _roots.operands[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_7, value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = _Cell("undefined")
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(True)
                _roots.operands[-1].append(value_12)
                value_13 = unit_be1e21d1ef0d.fn_t2p_rt_globals_ts_jsGlobalRead_9648____15dcfbb72f(state, value_11, value_12)
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_10, value_14)
                value_16 = value_15
                value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_16,))
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_5, value_18)
            with _roots.heap.statement_context:
                value_20 = local_t2p_l20211_000a90d550_2.get()
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                value_22 = local_t2p_l20209_2e82b4c1e6_0.get()
                _roots.operands[-1].append(value_22)
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                value_24 = local_t2p_l20210_d847fd3fd4_1.get()
                _roots.operands[-1].append(value_24)
                value_25 = _Cell(value_24)
                _roots.operands[-1].append(value_25)
                def value_26(capture0, capture1):
                    def invoke(argument2):
                        return fn_welcome_backend_operations_t2p_async_734_90614fbecf(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_27 = capture0.get()
                        value_28 = _Cell(value_27)
                        value_29 = capture1.get()
                        value_30 = _Cell(value_29)
                        return value_26(value_28, value_30)
                    return _Function(fn_welcome_backend_operations_t2p_async_734_90614fbecf, invoke, clone, state._function_code(fn_welcome_backend_operations_t2p_async_734_90614fbecf), (state, capture0, capture1,))
                value_31 = _roots.keep(value_26(value_23, value_25))
                value_32 = _Cell(value_31)
                _roots.operands[-1].append(value_32)
                value_33 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_21, value_32)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_welcome_backend_operations_t2p_async_734_90614fbecf = False
def fn_welcome_backend_operations_t2p_async_734_90614fbecf(state, local_t2p_l20212_0561b58642_0, local_t2p_l20213_24005b3124_1, local_t2p_l20214_44aad28fa9_2) -> None:
    "Generated function: fn_welcome_backend_operations_t2p_async_734_90614fbecf"
    global _linked_fn_welcome_backend_operations_t2p_async_734_90614fbecf, unit_3ac9ef8ae8c9, unit_978244ecfe9e, unit_a28d0c353178, unit_d25cff9187c9
    if not _linked_fn_welcome_backend_operations_t2p_async_734_90614fbecf:
        from harness._translated.units.apps.desktop.src.welcome_backend_3be2ed6e33.functions import part_1 as unit_3ac9ef8ae8c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.welcome_backend_3be2ed6e33.functions import part_e as unit_d25cff9187c9
        _linked_fn_welcome_backend_operations_t2p_async_734_90614fbecf = True
    with state._heap.frame(state, (local_t2p_l20212_0561b58642_0, local_t2p_l20213_24005b3124_1, local_t2p_l20214_44aad28fa9_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l20214_44aad28fa9_2.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_5)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_7)
                if value_8:
                    with _roots.heap.statement_context:
                        value_9 = local_t2p_l20214_44aad28fa9_2.get()
                        _roots.operands[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _roots.operands[-1].append(value_10)
                        value_11 = local_t2p_l20212_0561b58642_0.get()
                        _roots.operands[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _roots.operands[-1].append(value_12)
                        value_13 = local_t2p_l20213_24005b3124_1.get()
                        _roots.operands[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _roots.operands[-1].append(value_14)
                        def value_15(capture0, capture1):
                            def invoke(argument2):
                                return unit_d25cff9187c9.fn_welcome_backend_operations_t2p_async_734_98771bc302(state, capture0, capture1, _Cell(argument2))
                            def clone():
                                value_16 = capture0.get()
                                value_17 = _Cell(value_16)
                                value_18 = capture1.get()
                                value_19 = _Cell(value_18)
                                return value_15(value_17, value_19)
                            return _Function(unit_d25cff9187c9.fn_welcome_backend_operations_t2p_async_734_98771bc302, invoke, clone, state._function_code(unit_d25cff9187c9.fn_welcome_backend_operations_t2p_async_734_98771bc302), (state, capture0, capture1,))
                        value_20 = _roots.keep(value_15(value_12, value_14))
                        value_21 = _Cell(value_20)
                        _roots.operands[-1].append(value_21)
                        value_22 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_10, value_21)
                else:
                    with _roots.heap.statement_context:
                        value_23 = local_t2p_l20214_44aad28fa9_2.get()
                        _roots.operands[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _roots.operands[-1].append(value_24)
                        value_25 = local_t2p_l20212_0561b58642_0.get()
                        _roots.operands[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _roots.operands[-1].append(value_26)
                        value_27 = local_t2p_l20213_24005b3124_1.get()
                        _roots.operands[-1].append(value_27)
                        value_28 = _Cell(value_27)
                        _roots.operands[-1].append(value_28)
                        def value_29(capture0, capture1):
                            def invoke(argument2):
                                return unit_3ac9ef8ae8c9.fn_welcome_backend_operations_t2p_async_734_f1b3732465(state, capture0, capture1, _Cell(argument2))
                            def clone():
                                value_30 = capture0.get()
                                value_31 = _Cell(value_30)
                                value_32 = capture1.get()
                                value_33 = _Cell(value_32)
                                return value_29(value_31, value_33)
                            return _Function(unit_3ac9ef8ae8c9.fn_welcome_backend_operations_t2p_async_734_f1b3732465, invoke, clone, state._function_code(unit_3ac9ef8ae8c9.fn_welcome_backend_operations_t2p_async_734_f1b3732465), (state, capture0, capture1,))
                        value_34 = _roots.keep(value_29(value_26, value_28))
                        value_35 = _Cell(value_34)
                        _roots.operands[-1].append(value_35)
                        value_36 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_24, value_35)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_welcome_backend_operations_t2p_async_324_e13e85474c = False
def fn_welcome_backend_operations_t2p_async_324_e13e85474c(state, local_t2p_l20284_51e2b8236d_0, local_t2p_l20285_81f93931ab_1) -> None:
    "Generated function: fn_welcome_backend_operations_t2p_async_324_e13e85474c"
    global _linked_fn_welcome_backend_operations_t2p_async_324_e13e85474c, unit_232313f05355, unit_8bbb157562b1, unit_a28d0c353178, unit_b25f96b6f6fa, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_welcome_backend_operations_t2p_async_324_e13e85474c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.welcome_backend_3be2ed6e33.functions import part_2 as unit_b25f96b6f6fa
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_welcome_backend_operations_t2p_async_324_e13e85474c = True
    with state._heap.frame(state, (local_t2p_l20284_51e2b8236d_0, local_t2p_l20285_81f93931ab_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l20285_81f93931ab_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_5 = local_t2p_l20285_81f93931ab_1.get()
                        _roots.operands[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _roots.operands[-1].append(value_6)
                        value_7 = _Cell("settings_3265")
                        _roots.operands[-1].append(value_7)
                        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_6, value_7)
                        _roots.operands[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _roots.operands[-1].append(value_9)
                        value_10 = _Cell("namespaces")
                        _roots.operands[-1].append(value_10)
                        value_11 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_9, value_10)
                        _roots.operands[-1].append(value_11)
                        local_t2p_l20286_b09c03ba0a_11 = _roots.bind(_Cell(value_11))
                    with _roots.heap.statement_context:
                        value_13 = local_t2p_l20286_b09c03ba0a_11.get()
                        _roots.operands[-1].append(value_13)
                        value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                        _roots.operands[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _roots.operands[-1].append(value_15)
                        value_16 = "find"
                        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_16,))
                        _roots.operands[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _roots.operands[-1].append(value_18)
                        value_19 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_15, value_18)
                        _roots.operands[-1].append(value_19)
                        local_t2p_l20287_bbae14e4e7_19 = _roots.bind(_Cell(value_19))
                    with _roots.heap.statement_context:
                        value_21 = local_t2p_l20286_b09c03ba0a_11.get()
                        _roots.operands[-1].append(value_21)
                        value_22 = _storage._copy_37f69ecb266d05(value_21, False)
                        _roots.operands[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _roots.operands[-1].append(value_23)
                        value_24 = local_t2p_l20287_bbae14e4e7_19.get()
                        _roots.operands[-1].append(value_24)
                        value_25 = _storage._copy_37f69ecb266d05(value_24, False)
                        _roots.operands[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _roots.operands[-1].append(value_26)
                        value_27 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_23, value_26)
                        _roots.operands[-1].append(value_27)
                        local_t2p_l20288_fa31cb9ff2_27 = _roots.bind(_Cell(value_27))
                    value_29 = local_t2p_l20288_fa31cb9ff2_27.get()
                    _roots.operands[-1].append(value_29)
                    value_30 = _storage._copy_37f69ecb266d05(value_29, False)
                    _roots.operands[-1].append(value_30)
                    value_31 = _Cell(value_30)
                    _roots.operands[-1].append(value_31)
                    value_32 = local_t2p_l20286_b09c03ba0a_11.get()
                    _roots.operands[-1].append(value_32)
                    value_33 = _storage._copy_37f69ecb266d05(value_32, False)
                    _roots.operands[-1].append(value_33)
                    value_34 = _Cell(value_33)
                    _roots.operands[-1].append(value_34)
                    value_35 = local_t2p_l20287_bbae14e4e7_19.get()
                    _roots.operands[-1].append(value_35)
                    value_36 = _storage._copy_37f69ecb266d05(value_35, False)
                    _roots.operands[-1].append(value_36)
                    value_37 = _Cell(value_36)
                    _roots.operands[-1].append(value_37)
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_38 = _Cell("")
                            _roots.operands[-1].append(value_38)
                            value_39 = _Cell(1.0)
                            _roots.operands[-1].append(value_39)
                            value_40 = _Cell("")
                            _roots.operands[-1].append(value_40)
                            value_41 = _Cell(False)
                            _roots.operands[-1].append(value_41)
                            value_42 = _Cell(True)
                            _roots.operands[-1].append(value_42)
                            def value_43():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return unit_b25f96b6f6fa.fn_welcome_backend_operations_t2p_call_3531_4223871808(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_43()
                                return _Function(unit_b25f96b6f6fa.fn_welcome_backend_operations_t2p_call_3531_4223871808, invoke, clone, state._function_code(unit_b25f96b6f6fa.fn_welcome_backend_operations_t2p_call_3531_4223871808), (state, ))
                            value_44 = _roots.keep(value_43())
                            value_45 = _Cell(value_44)
                            _roots.operands[-1].append(value_45)
                            value_46 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSourceCallable_58683____e8812f9571(state, value_38, value_39, value_40, value_41, value_42, value_45)
                            _roots.operands[-1].append(value_46)
                            value_47 = _Cell(value_46)
                            _roots.operands[-1].append(value_47)
                            value_48 = _roots.keep(_Vector([value_47], 1))
                            local_t2p_l20289_7f0b911811_48 = _roots.bind(_Cell(value_48))
                        value_50 = _roots.keep(local_t2p_l20289_7f0b911811_48)
                        value_51 = _roots.keep(value_50)
                    value_52 = _Cell(value_51)
                    _roots.operands[-1].append(value_52)
                    value_53 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_31, value_34, value_37, value_52)
                    _roots.operands[-1].append(value_53)
                    value_54 = _roots.keep(value_53)
                value_55 = _Cell(value_54)
                _roots.operands[-1].append(value_55)
                value_56 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_4, value_55)
            with _roots.heap.statement_context:
                value_57 = local_t2p_l20285_81f93931ab_1.get()
                _roots.operands[-1].append(value_57)
                value_58 = _Cell(value_57)
                _roots.operands[-1].append(value_58)
                value_59 = local_t2p_l20284_51e2b8236d_0.get()
                _roots.operands[-1].append(value_59)
                value_60 = _Cell(value_59)
                _roots.operands[-1].append(value_60)
                def value_61(capture0):
                    def invoke(argument1):
                        return unit_b25f96b6f6fa.fn_welcome_backend_operations_t2p_async_324_527794a8d4(state, capture0, _Cell(argument1))
                    def clone():
                        value_62 = capture0.get()
                        value_63 = _Cell(value_62)
                        return value_61(value_63)
                    return _Function(unit_b25f96b6f6fa.fn_welcome_backend_operations_t2p_async_324_527794a8d4, invoke, clone, state._function_code(unit_b25f96b6f6fa.fn_welcome_backend_operations_t2p_async_324_527794a8d4), (state, capture0,))
                value_64 = _roots.keep(value_61(value_60))
                value_65 = _Cell(value_64)
                _roots.operands[-1].append(value_65)
                value_66 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_58, value_65)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_welcome_backend_operations_installOrigin_29b3bec86c = False
def fn_welcome_backend_operations_installOrigin_29b3bec86c(state, local_t2p_l20352_3d162279fc_0, local_t2p_l20353_e393480640_1) -> None:
    "Generated function: fn_welcome_backend_operations_installOrigin_29b3bec86c"
    global _linked_fn_welcome_backend_operations_installOrigin_29b3bec86c, unit_4d89f1d7a209, unit_51fda80c043a, unit_897e3c84135f, unit_b4c16337623f, unit_fa6768f26563
    if not _linked_fn_welcome_backend_operations_installOrigin_29b3bec86c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.apps.desktop.src.welcome_backend_3be2ed6e33.functions import part_3 as unit_897e3c84135f
        from harness._translated.units.apps.desktop.src.welcome_backend_3be2ed6e33.functions import part_7 as unit_b4c16337623f
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_welcome_backend_operations_installOrigin_29b3bec86c = True
    with state._heap.frame(state, (local_t2p_l20352_3d162279fc_0, local_t2p_l20353_e393480640_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = _Cell("settingsAndReference")
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(False)
                _roots.operands[-1].append(value_4)
                value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_3, value_4)
                _roots.operands[-1].append(value_5)
                local_t2p_l20354_c5d0db0b25_5 = _roots.bind(_Cell(value_5))
            with _roots.heap.statement_context:
                value_7 = local_t2p_l20354_c5d0db0b25_5.get()
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell("settingsAndReference")
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(0.0)
                _roots.operands[-1].append(value_10)
                value_11 = local_t2p_l20353_e393480640_1.get()
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                def value_13(capture0):
                    def invoke(argument1, argument2):
                        return unit_b4c16337623f.fn_welcome_backend_operations_t2p_async_arr_744e274501(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_14 = capture0.get()
                        value_15 = _Cell(value_14)
                        return value_13(value_15)
                    return _Function(unit_b4c16337623f.fn_welcome_backend_operations_t2p_async_arr_744e274501, invoke, clone, state._function_code(unit_b4c16337623f.fn_welcome_backend_operations_t2p_async_arr_744e274501), (state, capture0,))
                value_16 = _roots.keep(value_13(value_12))
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsAsyncFunction_61617____77aeb67e16(state, value_9, value_10, value_17)
                _roots.operands[-1].append(value_18)
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_8, value_19)
            with _roots.heap.statement_context:
                value_21 = local_t2p_l20352_3d162279fc_0.get()
                _roots.operands[-1].append(value_21)
                value_22 = _storage._copy_37f69ecb266d05(value_21, False)
                _roots.operands[-1].append(value_22)
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                value_24 = _Cell("save")
                _roots.operands[-1].append(value_24)
                value_25 = _Cell("save")
                _roots.operands[-1].append(value_25)
                value_26 = _Cell(1.0)
                _roots.operands[-1].append(value_26)
                value_27 = local_t2p_l20353_e393480640_1.get()
                _roots.operands[-1].append(value_27)
                value_28 = _Cell(value_27)
                _roots.operands[-1].append(value_28)
                value_29 = local_t2p_l20354_c5d0db0b25_5.get()
                _roots.operands[-1].append(value_29)
                value_30 = _Cell(value_29)
                _roots.operands[-1].append(value_30)
                def value_31(capture0, capture1):
                    def invoke(argument2, argument3):
                        return unit_897e3c84135f.fn_welcome_backend_operations_t2p_async_met_45a8eb099d(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_32 = capture0.get()
                        value_33 = _Cell(value_32)
                        value_34 = capture1.get()
                        value_35 = _Cell(value_34)
                        return value_31(value_33, value_35)
                    return _Function(unit_897e3c84135f.fn_welcome_backend_operations_t2p_async_met_45a8eb099d, invoke, clone, state._function_code(unit_897e3c84135f.fn_welcome_backend_operations_t2p_async_met_45a8eb099d), (state, capture0, capture1,))
                value_36 = _roots.keep(value_31(value_28, value_30))
                value_37 = _Cell(value_36)
                _roots.operands[-1].append(value_37)
                value_38 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsAsyncFunction_61617____77aeb67e16(state, value_25, value_26, value_37)
                _roots.operands[-1].append(value_38)
                value_39 = _Cell(value_38)
                _roots.operands[-1].append(value_39)
                value_40 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_23, value_24, value_39)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_welcome_backend_operations_t2p_async_218_59d0714a2b = False
def fn_welcome_backend_operations_t2p_async_218_59d0714a2b(state, local_t2p_l20362_dc84c6fa4b_0, local_t2p_l20363_950a3062d6_1, local_t2p_l20364_7c5cf8caf1_2, local_t2p_l20365_529833f971_3) -> None:
    "Generated function: fn_welcome_backend_operations_t2p_async_218_59d0714a2b"
    global _linked_fn_welcome_backend_operations_t2p_async_218_59d0714a2b, unit_519ce1447911, unit_a28d0c353178
    if not _linked_fn_welcome_backend_operations_t2p_async_218_59d0714a2b:
        from harness._translated.units.apps.desktop.src.welcome_backend_3be2ed6e33.functions import part_a as unit_519ce1447911
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_welcome_backend_operations_t2p_async_218_59d0714a2b = True
    with state._heap.frame(state, (local_t2p_l20362_dc84c6fa4b_0, local_t2p_l20363_950a3062d6_1, local_t2p_l20364_7c5cf8caf1_2, local_t2p_l20365_529833f971_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l20365_529833f971_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l20365_529833f971_3.get()
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell("@t2:async:2199:2276:parameterInput")
                _roots.operands[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_8, value_9)
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_6, value_11)
            with _roots.heap.statement_context:
                value_13 = local_t2p_l20365_529833f971_3.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = local_t2p_l20362_dc84c6fa4b_0.get()
                _roots.operands[-1].append(value_15)
                value_16 = _storage._copy_37f69ecb266d05(value_15, False)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = local_t2p_l20363_950a3062d6_1.get()
                _roots.operands[-1].append(value_18)
                value_19 = _storage._copy_37f69ecb266d05(value_18, False)
                _roots.operands[-1].append(value_19)
                value_20 = _Cell(value_19)
                _roots.operands[-1].append(value_20)
                value_21 = local_t2p_l20364_7c5cf8caf1_2.get()
                _roots.operands[-1].append(value_21)
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                def value_23(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_519ce1447911.fn_welcome_backend_operations_t2p_async_218_9d49c4079b(state, capture0, capture1, capture2, _Cell(argument3))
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
                    return _Function(unit_519ce1447911.fn_welcome_backend_operations_t2p_async_218_9d49c4079b, invoke, clone, state._function_code(unit_519ce1447911.fn_welcome_backend_operations_t2p_async_218_9d49c4079b), (state, capture0, capture1, capture2,))
                value_32 = _roots.keep(value_23(value_17, value_20, value_22))
                value_33 = _Cell(value_32)
                _roots.operands[-1].append(value_33)
                value_34 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_14, value_33)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_welcome_backend_operations_t2p_async_218_f9f438a462 = False
def fn_welcome_backend_operations_t2p_async_218_f9f438a462(state, local_t2p_l20423_0e7663bb7d_0, local_t2p_l20424_6cb9343f3c_1, local_t2p_l20425_f1f079ad0d_2, local_t2p_l20426_4258dec8e9_3) -> None:
    "Generated function: fn_welcome_backend_operations_t2p_async_218_f9f438a462"
    global _linked_fn_welcome_backend_operations_t2p_async_218_f9f438a462, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_d25cff9187c9, unit_d79bc5f7d0bd
    if not _linked_fn_welcome_backend_operations_t2p_async_218_f9f438a462:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.welcome_backend_3be2ed6e33.functions import part_e as unit_d25cff9187c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_welcome_backend_operations_t2p_async_218_f9f438a462 = True
    with state._heap.frame(state, (local_t2p_l20423_0e7663bb7d_0, local_t2p_l20424_6cb9343f3c_1, local_t2p_l20425_f1f079ad0d_2, local_t2p_l20426_4258dec8e9_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l20426_4258dec8e9_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l20426_4258dec8e9_3.get()
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell("response_2432")
                _roots.operands[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_8, value_9)
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell("ok")
                _roots.operands[-1].append(value_12)
                value_13 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_11, value_12)
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_14)
                value_16 = _roots.keep(not (value_15))
                value_17 = value_16
                value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_17,))
                _roots.operands[-1].append(value_18)
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_6, value_19)
            with _roots.heap.statement_context:
                value_21 = local_t2p_l20426_4258dec8e9_3.get()
                _roots.operands[-1].append(value_21)
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                value_23 = local_t2p_l20423_0e7663bb7d_0.get()
                _roots.operands[-1].append(value_23)
                value_24 = _storage._copy_37f69ecb266d05(value_23, False)
                _roots.operands[-1].append(value_24)
                value_25 = _Cell(value_24)
                _roots.operands[-1].append(value_25)
                value_26 = local_t2p_l20424_6cb9343f3c_1.get()
                _roots.operands[-1].append(value_26)
                value_27 = _storage._copy_37f69ecb266d05(value_26, False)
                _roots.operands[-1].append(value_27)
                value_28 = _Cell(value_27)
                _roots.operands[-1].append(value_28)
                value_29 = local_t2p_l20425_f1f079ad0d_2.get()
                _roots.operands[-1].append(value_29)
                value_30 = _Cell(value_29)
                _roots.operands[-1].append(value_30)
                def value_31(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_d25cff9187c9.fn_welcome_backend_operations_t2p_async_218_a0c9e99a41(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_32 = capture0.get()
                        value_33 = _storage._copy_37f69ecb266d05(value_32, True)
                        value_34 = _Cell(value_33)
                        value_35 = capture1.get()
                        value_36 = _storage._copy_37f69ecb266d05(value_35, True)
                        value_37 = _Cell(value_36)
                        value_38 = capture2.get()
                        value_39 = _Cell(value_38)
                        return value_31(value_34, value_37, value_39)
                    return _Function(unit_d25cff9187c9.fn_welcome_backend_operations_t2p_async_218_a0c9e99a41, invoke, clone, state._function_code(unit_d25cff9187c9.fn_welcome_backend_operations_t2p_async_218_a0c9e99a41), (state, capture0, capture1, capture2,))
                value_40 = _roots.keep(value_31(value_25, value_28, value_30))
                value_41 = _Cell(value_40)
                _roots.operands[-1].append(value_41)
                value_42 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_22, value_41)
            return None
        except _Return as returned:
            return returned.value
