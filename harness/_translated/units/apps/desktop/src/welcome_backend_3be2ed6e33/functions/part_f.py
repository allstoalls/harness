# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_welcome_backend_operations_t2p_async_734_7b57eb4175 = False
def fn_welcome_backend_operations_t2p_async_734_7b57eb4175(state, local_t2p_l20170_0633bb1d8b_0, local_t2p_l20171_d6f2f36c82_1, local_t2p_l20172_88205526d7_2) -> None:
    "Generated function: fn_welcome_backend_operations_t2p_async_734_7b57eb4175"
    global _linked_fn_welcome_backend_operations_t2p_async_734_7b57eb4175, unit_3ac9ef8ae8c9, unit_a28d0c353178
    if not _linked_fn_welcome_backend_operations_t2p_async_734_7b57eb4175:
        from harness._translated.units.apps.desktop.src.welcome_backend_3be2ed6e33.functions import part_1 as unit_3ac9ef8ae8c9
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_welcome_backend_operations_t2p_async_734_7b57eb4175 = True
    with state._heap.frame(state, (local_t2p_l20170_0633bb1d8b_0, local_t2p_l20171_d6f2f36c82_1, local_t2p_l20172_88205526d7_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l20172_88205526d7_2.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l20170_0633bb1d8b_0.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l20171_d6f2f36c82_1.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                def value_10(capture0, capture1):
                    def invoke(argument2):
                        return unit_3ac9ef8ae8c9.fn_welcome_backend_operations_t2p_async_734_94d72f143d(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_11 = capture0.get()
                        value_12 = _Cell(value_11)
                        value_13 = capture1.get()
                        value_14 = _Cell(value_13)
                        return value_10(value_12, value_14)
                    return _Function(unit_3ac9ef8ae8c9.fn_welcome_backend_operations_t2p_async_734_94d72f143d, invoke, clone, state._function_code(unit_3ac9ef8ae8c9.fn_welcome_backend_operations_t2p_async_734_94d72f143d), (state, capture0, capture1,))
                value_15 = _roots.keep(value_10(value_7, value_9))
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_5, value_16)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_welcome_backend_operations_t2p_async_734_4a342b4f0f = False
def fn_welcome_backend_operations_t2p_async_734_4a342b4f0f(state, local_t2p_l20180_f7409a6140_0, local_t2p_l20181_e610659f9d_1, local_t2p_l20182_4f1d05eda8_2) -> None:
    "Generated function: fn_welcome_backend_operations_t2p_async_734_4a342b4f0f"
    global _linked_fn_welcome_backend_operations_t2p_async_734_4a342b4f0f, unit_39b93a5866bf, unit_897e3c84135f, unit_978244ecfe9e, unit_a28d0c353178
    if not _linked_fn_welcome_backend_operations_t2p_async_734_4a342b4f0f:
        from harness._translated.units.apps.desktop.src.welcome_backend_3be2ed6e33.functions import part_0 as unit_39b93a5866bf
        from harness._translated.units.apps.desktop.src.welcome_backend_3be2ed6e33.functions import part_3 as unit_897e3c84135f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_welcome_backend_operations_t2p_async_734_4a342b4f0f = True
    with state._heap.frame(state, (local_t2p_l20180_f7409a6140_0, local_t2p_l20181_e610659f9d_1, local_t2p_l20182_4f1d05eda8_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l20182_4f1d05eda8_2.get()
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
                        value_9 = local_t2p_l20182_4f1d05eda8_2.get()
                        _roots.operands[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _roots.operands[-1].append(value_10)
                        value_11 = local_t2p_l20180_f7409a6140_0.get()
                        _roots.operands[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _roots.operands[-1].append(value_12)
                        value_13 = local_t2p_l20181_e610659f9d_1.get()
                        _roots.operands[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _roots.operands[-1].append(value_14)
                        def value_15(capture0, capture1):
                            def invoke(argument2):
                                return unit_39b93a5866bf.fn_welcome_backend_operations_t2p_async_734_c2a2e06002(state, capture0, capture1, _Cell(argument2))
                            def clone():
                                value_16 = capture0.get()
                                value_17 = _Cell(value_16)
                                value_18 = capture1.get()
                                value_19 = _Cell(value_18)
                                return value_15(value_17, value_19)
                            return _Function(unit_39b93a5866bf.fn_welcome_backend_operations_t2p_async_734_c2a2e06002, invoke, clone, state._function_code(unit_39b93a5866bf.fn_welcome_backend_operations_t2p_async_734_c2a2e06002), (state, capture0, capture1,))
                        value_20 = _roots.keep(value_15(value_12, value_14))
                        value_21 = _Cell(value_20)
                        _roots.operands[-1].append(value_21)
                        value_22 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_10, value_21)
                else:
                    with _roots.heap.statement_context:
                        value_23 = local_t2p_l20182_4f1d05eda8_2.get()
                        _roots.operands[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _roots.operands[-1].append(value_24)
                        value_25 = local_t2p_l20180_f7409a6140_0.get()
                        _roots.operands[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _roots.operands[-1].append(value_26)
                        value_27 = local_t2p_l20181_e610659f9d_1.get()
                        _roots.operands[-1].append(value_27)
                        value_28 = _Cell(value_27)
                        _roots.operands[-1].append(value_28)
                        def value_29(capture0, capture1):
                            def invoke(argument2):
                                return unit_897e3c84135f.fn_welcome_backend_operations_t2p_async_734_744ea955ba(state, capture0, capture1, _Cell(argument2))
                            def clone():
                                value_30 = capture0.get()
                                value_31 = _Cell(value_30)
                                value_32 = capture1.get()
                                value_33 = _Cell(value_32)
                                return value_29(value_31, value_33)
                            return _Function(unit_897e3c84135f.fn_welcome_backend_operations_t2p_async_734_744ea955ba, invoke, clone, state._function_code(unit_897e3c84135f.fn_welcome_backend_operations_t2p_async_734_744ea955ba), (state, capture0, capture1,))
                        value_34 = _roots.keep(value_29(value_26, value_28))
                        value_35 = _Cell(value_34)
                        _roots.operands[-1].append(value_35)
                        value_36 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_24, value_35)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_welcome_backend_operations_t2p_async_734_5fa8735102 = False
def fn_welcome_backend_operations_t2p_async_734_5fa8735102(state, local_t2p_l20189_5fdb226cf9_0, local_t2p_l20190_a25b7b39f8_1, local_t2p_l20191_9030bf5e46_2) -> None:
    "Generated function: fn_welcome_backend_operations_t2p_async_734_5fa8735102"
    global _linked_fn_welcome_backend_operations_t2p_async_734_5fa8735102, unit_8bbb157562b1, unit_a28d0c353178, unit_cfbfb135a3f7, unit_d79bc5f7d0bd
    if not _linked_fn_welcome_backend_operations_t2p_async_734_5fa8735102:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.welcome_backend_3be2ed6e33.functions import part_d as unit_cfbfb135a3f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_welcome_backend_operations_t2p_async_734_5fa8735102 = True
    with state._heap.frame(state, (local_t2p_l20189_5fdb226cf9_0, local_t2p_l20190_a25b7b39f8_1, local_t2p_l20191_9030bf5e46_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l20191_9030bf5e46_2.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l20190_a25b7b39f8_1.get()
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
                    try:
                        value_12 = _Vector([], 0)
                        local_t2p_l20192_8d338448d6_12 = _roots.bind(_Cell(value_12))
                    finally:
                        _roots.heap.poll()
                    value_14 = _roots.keep(local_t2p_l20192_8d338448d6_12)
                    value_15 = _roots.keep(value_14)
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell("settingsAndReference")
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(True)
                _roots.operands[-1].append(value_18)
                value_19 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_9, value_11, value_16, value_17, value_18)
                _roots.operands[-1].append(value_19)
                value_20 = _Cell(value_19)
                _roots.operands[-1].append(value_20)
                value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_5, value_20)
            with _roots.heap.statement_context:
                value_22 = local_t2p_l20191_9030bf5e46_2.get()
                _roots.operands[-1].append(value_22)
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                value_24 = local_t2p_l20189_5fdb226cf9_0.get()
                _roots.operands[-1].append(value_24)
                value_25 = _Cell(value_24)
                _roots.operands[-1].append(value_25)
                value_26 = local_t2p_l20190_a25b7b39f8_1.get()
                _roots.operands[-1].append(value_26)
                value_27 = _Cell(value_26)
                _roots.operands[-1].append(value_27)
                def value_28(capture0, capture1):
                    def invoke(argument2):
                        return unit_cfbfb135a3f7.fn_welcome_backend_operations_t2p_async_734_15ab1165a9(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_29 = capture0.get()
                        value_30 = _Cell(value_29)
                        value_31 = capture1.get()
                        value_32 = _Cell(value_31)
                        return value_28(value_30, value_32)
                    return _Function(unit_cfbfb135a3f7.fn_welcome_backend_operations_t2p_async_734_15ab1165a9, invoke, clone, state._function_code(unit_cfbfb135a3f7.fn_welcome_backend_operations_t2p_async_734_15ab1165a9), (state, capture0, capture1,))
                value_33 = _roots.keep(value_28(value_25, value_27))
                value_34 = _Cell(value_33)
                _roots.operands[-1].append(value_34)
                value_35 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_23, value_34)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_welcome_backend_operations_t2p_async_734_c35bde2124 = False
def fn_welcome_backend_operations_t2p_async_734_c35bde2124(state, local_t2p_l20202_7fbfd217c5_0, local_t2p_l20203_9c62dcb4ab_1, local_t2p_l20204_0e0c624cbb_2) -> None:
    "Generated function: fn_welcome_backend_operations_t2p_async_734_c35bde2124"
    global _linked_fn_welcome_backend_operations_t2p_async_734_c35bde2124, unit_0dbb823a3b2b, unit_232313f05355, unit_a28d0c353178, unit_eb829ee37b31
    if not _linked_fn_welcome_backend_operations_t2p_async_734_c35bde2124:
        from harness._translated.units.apps.desktop.src.welcome_backend_3be2ed6e33.functions import part_4 as unit_0dbb823a3b2b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_welcome_backend_operations_t2p_async_734_c35bde2124 = True
    with state._heap.frame(state, (local_t2p_l20202_7fbfd217c5_0, local_t2p_l20203_9c62dcb4ab_1, local_t2p_l20204_0e0c624cbb_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l20204_0e0c624cbb_2.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_5)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_232313f05355.fn_t2p_rt_core_ts_jsToOwnKey_97847____239d1ab8cf(state, value_7)
                _roots.operands[-1].append(value_8)
                local_t2p_l20205_dcaf9e8497_8 = _roots.bind(_Cell(value_8))
            with _roots.heap.statement_context:
                value_10 = local_t2p_l20204_0e0c624cbb_2.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell("@t2:async:7446:7453:excludedKeys")
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l20205_dcaf9e8497_8.get()
                _roots.operands[-1].append(value_13)
                value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncArgument_7329____da8f6ae3ee(state, value_11, value_12, value_15)
            with _roots.heap.statement_context:
                value_17 = local_t2p_l20204_0e0c624cbb_2.get()
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = local_t2p_l20204_0e0c624cbb_2.get()
                _roots.operands[-1].append(value_19)
                value_20 = _Cell(value_19)
                _roots.operands[-1].append(value_20)
                value_21 = _Cell("@t2:async:7446:7453:objectPattern")
                _roots.operands[-1].append(value_21)
                value_22 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_20, value_21)
                _roots.operands[-1].append(value_22)
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                value_24 = local_t2p_l20205_dcaf9e8497_8.get()
                _roots.operands[-1].append(value_24)
                value_25 = _storage._copy_37f69ecb266d05(value_24, False)
                _roots.operands[-1].append(value_25)
                value_26 = _Cell(value_25)
                _roots.operands[-1].append(value_26)
                value_27 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_23, value_26)
                _roots.operands[-1].append(value_27)
                value_28 = _Cell(value_27)
                _roots.operands[-1].append(value_28)
                value_29 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_18, value_28)
            with _roots.heap.statement_context:
                value_30 = local_t2p_l20204_0e0c624cbb_2.get()
                _roots.operands[-1].append(value_30)
                value_31 = _Cell(value_30)
                _roots.operands[-1].append(value_31)
                value_32 = local_t2p_l20202_7fbfd217c5_0.get()
                _roots.operands[-1].append(value_32)
                value_33 = _Cell(value_32)
                _roots.operands[-1].append(value_33)
                value_34 = local_t2p_l20203_9c62dcb4ab_1.get()
                _roots.operands[-1].append(value_34)
                value_35 = _Cell(value_34)
                _roots.operands[-1].append(value_35)
                def value_36(capture0, capture1):
                    def invoke(argument2):
                        return unit_0dbb823a3b2b.fn_welcome_backend_operations_t2p_async_734_ac189c2231(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_37 = capture0.get()
                        value_38 = _Cell(value_37)
                        value_39 = capture1.get()
                        value_40 = _Cell(value_39)
                        return value_36(value_38, value_40)
                    return _Function(unit_0dbb823a3b2b.fn_welcome_backend_operations_t2p_async_734_ac189c2231, invoke, clone, state._function_code(unit_0dbb823a3b2b.fn_welcome_backend_operations_t2p_async_734_ac189c2231), (state, capture0, capture1,))
                value_41 = _roots.keep(value_36(value_33, value_35))
                value_42 = _Cell(value_41)
                _roots.operands[-1].append(value_42)
                value_43 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_31, value_42)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_welcome_backend_operations_t2p_async_324_7e2ad256a6 = False
def fn_welcome_backend_operations_t2p_async_324_7e2ad256a6(state, local_t2p_l20296_e4ef3556b1_0, local_t2p_l20297_13eb8ff64f_1) -> None:
    "Generated function: fn_welcome_backend_operations_t2p_async_324_7e2ad256a6"
    global _linked_fn_welcome_backend_operations_t2p_async_324_7e2ad256a6, unit_0042dd30bf95, unit_0dbb823a3b2b, unit_232313f05355, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_welcome_backend_operations_t2p_async_324_7e2ad256a6:
        from harness._translated.units.apps.desktop.src.welcome_backend_3be2ed6e33.functions import part_c as unit_0042dd30bf95
        from harness._translated.units.apps.desktop.src.welcome_backend_3be2ed6e33.functions import part_4 as unit_0dbb823a3b2b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_welcome_backend_operations_t2p_async_324_7e2ad256a6 = True
    with state._heap.frame(state, (local_t2p_l20296_e4ef3556b1_0, local_t2p_l20297_13eb8ff64f_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l20297_13eb8ff64f_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                with _roots.heap.scope_context:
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
                                    with _roots.heap.statement_context:
                                        value_18 = local_t2p_l20297_13eb8ff64f_1.get()
                                        _roots.operands[-1].append(value_18)
                                        value_19 = _Cell(value_18)
                                        _roots.operands[-1].append(value_19)
                                        value_20 = _Cell("official_3486")
                                        _roots.operands[-1].append(value_20)
                                        value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_19, value_20)
                                        _roots.operands[-1].append(value_21)
                                        value_22 = _Cell(value_21)
                                        _roots.operands[-1].append(value_22)
                                        value_23 = _roots.keep(_Vector([value_22], 1))
                                        local_t2p_l20298_6037ee0be0_23 = _roots.bind(_Cell(value_23))
                                    value_25 = _roots.keep(local_t2p_l20298_6037ee0be0_23)
                                    value_26 = _roots.keep(value_25)
                                value_27 = _Cell(value_26)
                                _roots.operands[-1].append(value_27)
                                value_28 = _Cell("record")
                                _roots.operands[-1].append(value_28)
                                value_29 = _Cell(True)
                                _roots.operands[-1].append(value_29)
                                value_30 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_15, value_17, value_27, value_28, value_29)
                                _roots.operands[-1].append(value_30)
                                value_31 = _Cell(value_30)
                                _roots.operands[-1].append(value_31)
                                value_32 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_31)
                                value_33 = _roots.keep(not (value_32))
                                value_34 = value_33
                                value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_34,))
                                _roots.operands[-1].append(value_35)
                                local_t2p_l20299_92d11e5451_35 = _roots.bind(_Cell(value_35))
                            value_37 = local_t2p_l20299_92d11e5451_35.get()
                            _roots.operands[-1].append(value_37)
                            value_38 = _storage._copy_37f69ecb266d05(value_37, False)
                            _roots.operands[-1].append(value_38)
                            value_39 = _Cell(value_38)
                            _roots.operands[-1].append(value_39)
                            value_40 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_39)
                            if value_40:
                                value_42 = local_t2p_l20299_92d11e5451_35.get()
                                _roots.operands[-1].append(value_42)
                                value_43 = _storage._copy_37f69ecb266d05(value_42, False)
                                _roots.operands[-1].append(value_43)
                                value_41 = value_43
                            else:
                                value_44 = _Cell("t2p_main_apps_desktop_src_welcome_backend_ts:1394")
                                _roots.operands[-1].append(value_44)
                                value_45 = _Cell("record")
                                _roots.operands[-1].append(value_45)
                                value_46 = _Cell(1.0)
                                _roots.operands[-1].append(value_46)
                                value_47 = _Cell("")
                                _roots.operands[-1].append(value_47)
                                value_48 = _Cell(True)
                                _roots.operands[-1].append(value_48)
                                value_49 = _Cell(True)
                                _roots.operands[-1].append(value_49)
                                def value_50():
                                    def invoke(argument0, argument1, argument2, argument3):
                                        return unit_0042dd30bf95.fn_welcome_backend_operations_t2p_call_t2p__12c55d08ee(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                    def clone():
                                        return value_50()
                                    return _Function(unit_0042dd30bf95.fn_welcome_backend_operations_t2p_call_t2p__12c55d08ee, invoke, clone, state._function_code(unit_0042dd30bf95.fn_welcome_backend_operations_t2p_call_t2p__12c55d08ee), (state, ))
                                value_51 = _roots.keep(value_50())
                                value_52 = _Cell(value_51)
                                _roots.operands[-1].append(value_52)
                                value_53 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_44, value_45, value_46, value_47, value_48, value_49, value_52)
                                _roots.operands[-1].append(value_53)
                                value_54 = _Cell(value_53)
                                _roots.operands[-1].append(value_54)
                                value_55 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                _roots.operands[-1].append(value_55)
                                value_56 = _Cell(value_55)
                                _roots.operands[-1].append(value_56)
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_57 = local_t2p_l20297_13eb8ff64f_1.get()
                                        _roots.operands[-1].append(value_57)
                                        value_58 = _Cell(value_57)
                                        _roots.operands[-1].append(value_58)
                                        value_59 = _Cell("official_3486")
                                        _roots.operands[-1].append(value_59)
                                        value_60 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_58, value_59)
                                        _roots.operands[-1].append(value_60)
                                        value_61 = _Cell(value_60)
                                        _roots.operands[-1].append(value_61)
                                        value_62 = _Cell("value")
                                        _roots.operands[-1].append(value_62)
                                        value_63 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_61, value_62)
                                        _roots.operands[-1].append(value_63)
                                        value_64 = _Cell(value_63)
                                        _roots.operands[-1].append(value_64)
                                        value_65 = _roots.keep(_Vector([value_64], 1))
                                        local_t2p_l20300_d6104cd266_65 = _roots.bind(_Cell(value_65))
                                    value_67 = _roots.keep(local_t2p_l20300_d6104cd266_65)
                                    value_68 = _roots.keep(value_67)
                                value_69 = _Cell(value_68)
                                _roots.operands[-1].append(value_69)
                                value_70 = _Cell("record")
                                _roots.operands[-1].append(value_70)
                                value_71 = _Cell(True)
                                _roots.operands[-1].append(value_71)
                                value_72 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_54, value_56, value_69, value_70, value_71)
                                _roots.operands[-1].append(value_72)
                                value_73 = _Cell(value_72)
                                _roots.operands[-1].append(value_73)
                                value_74 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_73)
                                value_75 = _roots.keep(not (value_74))
                                value_76 = value_75
                                value_77 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_76,))
                                _roots.operands[-1].append(value_77)
                                value_41 = value_77
                            value_78 = _roots.keep(value_41)
                        local_t2p_l20301_7aa19fdf74_78 = _roots.bind(_Cell(value_78))
                    value_80 = local_t2p_l20301_7aa19fdf74_78.get()
                    _roots.operands[-1].append(value_80)
                    value_81 = _storage._copy_37f69ecb266d05(value_80, False)
                    _roots.operands[-1].append(value_81)
                    value_82 = _Cell(value_81)
                    _roots.operands[-1].append(value_82)
                    value_83 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_82)
                    if value_83:
                        value_85 = local_t2p_l20301_7aa19fdf74_78.get()
                        _roots.operands[-1].append(value_85)
                        value_86 = _storage._copy_37f69ecb266d05(value_85, False)
                        _roots.operands[-1].append(value_86)
                        value_84 = value_86
                    else:
                        value_87 = local_t2p_l20297_13eb8ff64f_1.get()
                        _roots.operands[-1].append(value_87)
                        value_88 = _Cell(value_87)
                        _roots.operands[-1].append(value_88)
                        value_89 = _Cell("official_3486")
                        _roots.operands[-1].append(value_89)
                        value_90 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_88, value_89)
                        _roots.operands[-1].append(value_90)
                        value_91 = _Cell(value_90)
                        _roots.operands[-1].append(value_91)
                        value_92 = _Cell("value")
                        _roots.operands[-1].append(value_92)
                        value_93 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_91, value_92)
                        _roots.operands[-1].append(value_93)
                        value_94 = _Cell(value_93)
                        _roots.operands[-1].append(value_94)
                        value_95 = _Cell("apiKeyEnv")
                        _roots.operands[-1].append(value_95)
                        value_96 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_94, value_95)
                        _roots.operands[-1].append(value_96)
                        value_97 = _Cell(value_96)
                        _roots.operands[-1].append(value_97)
                        value_98 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsTypeof_103290____b4d966f823(state, value_97)
                        value_99 = value_98
                        value_100 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_99,))
                        _roots.operands[-1].append(value_100)
                        value_101 = _Cell(value_100)
                        _roots.operands[-1].append(value_101)
                        value_102 = "string"
                        value_103 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_102,))
                        _roots.operands[-1].append(value_103)
                        value_104 = _Cell(value_103)
                        _roots.operands[-1].append(value_104)
                        value_105 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_101, value_104)
                        value_106 = _roots.keep(not (value_105))
                        value_107 = value_106
                        value_108 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_107,))
                        _roots.operands[-1].append(value_108)
                        value_84 = value_108
                    value_109 = _roots.keep(value_84)
                value_110 = _Cell(value_109)
                _roots.operands[-1].append(value_110)
                value_111 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_4, value_110)
            with _roots.heap.statement_context:
                value_112 = local_t2p_l20297_13eb8ff64f_1.get()
                _roots.operands[-1].append(value_112)
                value_113 = _Cell(value_112)
                _roots.operands[-1].append(value_113)
                value_114 = local_t2p_l20296_e4ef3556b1_0.get()
                _roots.operands[-1].append(value_114)
                value_115 = _Cell(value_114)
                _roots.operands[-1].append(value_115)
                def value_116(capture0):
                    def invoke(argument1):
                        return unit_0dbb823a3b2b.fn_welcome_backend_operations_t2p_async_324_663e856608(state, capture0, _Cell(argument1))
                    def clone():
                        value_117 = capture0.get()
                        value_118 = _Cell(value_117)
                        return value_116(value_118)
                    return _Function(unit_0dbb823a3b2b.fn_welcome_backend_operations_t2p_async_324_663e856608, invoke, clone, state._function_code(unit_0dbb823a3b2b.fn_welcome_backend_operations_t2p_async_324_663e856608), (state, capture0,))
                value_119 = _roots.keep(value_116(value_115))
                value_120 = _Cell(value_119)
                _roots.operands[-1].append(value_120)
                value_121 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_113, value_120)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_welcome_backend_operations_t2p_async_324_097d116e63 = False
def fn_welcome_backend_operations_t2p_async_324_097d116e63(state, local_t2p_l20304_f1f3b0fe09_0, local_t2p_l20305_bf6e0ca3f1_1) -> None:
    "Generated function: fn_welcome_backend_operations_t2p_async_324_097d116e63"
    global _linked_fn_welcome_backend_operations_t2p_async_324_097d116e63, unit_51fda80c043a, unit_8bbb157562b1, unit_a28d0c353178, unit_b4c16337623f, unit_c5fed1039dd5
    if not _linked_fn_welcome_backend_operations_t2p_async_324_097d116e63:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.welcome_backend_3be2ed6e33.functions import part_7 as unit_b4c16337623f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_welcome_backend_operations_t2p_async_324_097d116e63 = True
    with state._heap.frame(state, (local_t2p_l20304_f1f3b0fe09_0, local_t2p_l20305_bf6e0ca3f1_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l20305_bf6e0ca3f1_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_5 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                        _roots.operands[-1].append(value_5)
                        local_t2p_l20306_1085582f6b_5 = _roots.bind(_Cell(value_5))
                    with _roots.heap.statement_context:
                        value_7 = local_t2p_l20306_1085582f6b_5.get()
                        _roots.operands[-1].append(value_7)
                        value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                        _roots.operands[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _roots.operands[-1].append(value_9)
                        value_10 = _Cell("settings")
                        _roots.operands[-1].append(value_10)
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                                _roots.operands[-1].append(value_11)
                                local_t2p_l20307_9c4b16cc5a_11 = _roots.bind(_Cell(value_11))
                            with _roots.heap.statement_context:
                                value_13 = local_t2p_l20307_9c4b16cc5a_11.get()
                                _roots.operands[-1].append(value_13)
                                value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                                _roots.operands[-1].append(value_14)
                                value_15 = _Cell(value_14)
                                _roots.operands[-1].append(value_15)
                                value_16 = _Cell("namespaces")
                                _roots.operands[-1].append(value_16)
                                value_17 = local_t2p_l20305_bf6e0ca3f1_1.get()
                                _roots.operands[-1].append(value_17)
                                value_18 = _Cell(value_17)
                                _roots.operands[-1].append(value_18)
                                value_19 = _Cell("settings_3265")
                                _roots.operands[-1].append(value_19)
                                value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_18, value_19)
                                _roots.operands[-1].append(value_20)
                                value_21 = _Cell(value_20)
                                _roots.operands[-1].append(value_21)
                                value_22 = _Cell("namespaces")
                                _roots.operands[-1].append(value_22)
                                value_23 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_21, value_22)
                                _roots.operands[-1].append(value_23)
                                value_24 = _Cell(value_23)
                                _roots.operands[-1].append(value_24)
                                value_25 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_15, value_16, value_24)
                            value_26 = local_t2p_l20307_9c4b16cc5a_11.get()
                            _roots.operands[-1].append(value_26)
                            value_27 = _storage._copy_37f69ecb266d05(value_26, False)
                            _roots.operands[-1].append(value_27)
                            value_28 = _roots.keep(value_27)
                        value_29 = _Cell(value_28)
                        _roots.operands[-1].append(value_29)
                        value_30 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_9, value_10, value_29)
                    with _roots.heap.statement_context:
                        value_31 = local_t2p_l20306_1085582f6b_5.get()
                        _roots.operands[-1].append(value_31)
                        value_32 = _storage._copy_37f69ecb266d05(value_31, False)
                        _roots.operands[-1].append(value_32)
                        value_33 = _Cell(value_32)
                        _roots.operands[-1].append(value_33)
                        value_34 = _Cell("ref")
                        _roots.operands[-1].append(value_34)
                        value_35 = local_t2p_l20305_bf6e0ca3f1_1.get()
                        _roots.operands[-1].append(value_35)
                        value_36 = _Cell(value_35)
                        _roots.operands[-1].append(value_36)
                        value_37 = _Cell("official_3486")
                        _roots.operands[-1].append(value_37)
                        value_38 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_36, value_37)
                        _roots.operands[-1].append(value_38)
                        value_39 = _Cell(value_38)
                        _roots.operands[-1].append(value_39)
                        value_40 = _Cell("value")
                        _roots.operands[-1].append(value_40)
                        value_41 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_39, value_40)
                        _roots.operands[-1].append(value_41)
                        value_42 = _Cell(value_41)
                        _roots.operands[-1].append(value_42)
                        value_43 = _Cell("apiKeyEnv")
                        _roots.operands[-1].append(value_43)
                        value_44 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_42, value_43)
                        _roots.operands[-1].append(value_44)
                        value_45 = _Cell(value_44)
                        _roots.operands[-1].append(value_45)
                        value_46 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_33, value_34, value_45)
                    value_47 = local_t2p_l20306_1085582f6b_5.get()
                    _roots.operands[-1].append(value_47)
                    value_48 = _storage._copy_37f69ecb266d05(value_47, False)
                    _roots.operands[-1].append(value_48)
                    value_49 = _roots.keep(value_48)
                value_50 = _Cell(value_49)
                _roots.operands[-1].append(value_50)
                value_51 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_4, value_50)
            with _roots.heap.statement_context:
                value_52 = local_t2p_l20305_bf6e0ca3f1_1.get()
                _roots.operands[-1].append(value_52)
                value_53 = _Cell(value_52)
                _roots.operands[-1].append(value_53)
                value_54 = local_t2p_l20304_f1f3b0fe09_0.get()
                _roots.operands[-1].append(value_54)
                value_55 = _Cell(value_54)
                _roots.operands[-1].append(value_55)
                def value_56(capture0):
                    def invoke(argument1):
                        return unit_b4c16337623f.fn_welcome_backend_operations_t2p_async_324_0f05d1d7e6(state, capture0, _Cell(argument1))
                    def clone():
                        value_57 = capture0.get()
                        value_58 = _Cell(value_57)
                        return value_56(value_58)
                    return _Function(unit_b4c16337623f.fn_welcome_backend_operations_t2p_async_324_0f05d1d7e6, invoke, clone, state._function_code(unit_b4c16337623f.fn_welcome_backend_operations_t2p_async_324_0f05d1d7e6), (state, capture0,))
                value_59 = _roots.keep(value_56(value_55))
                value_60 = _Cell(value_59)
                _roots.operands[-1].append(value_60)
                value_61 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_53, value_60)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_welcome_backend_operations_t2p_async_arr_fc344b3d21 = False
def fn_welcome_backend_operations_t2p_async_arr_fc344b3d21(state, local_t2p_l20355_0ed3ea0e73_0, local_t2p_l20356_cadb94fd7e_1, local_t2p_l20357_c02a19ba4d_2, local_t2p_l20358_621a190d1a_3, local_t2p_l20359_abc9729e53_4):
    "Generated function: fn_welcome_backend_operations_t2p_async_arr_fc344b3d21"
    global _linked_fn_welcome_backend_operations_t2p_async_arr_fc344b3d21, unit_7a27ea5a360e, unit_978244ecfe9e, unit_a28d0c353178
    if not _linked_fn_welcome_backend_operations_t2p_async_arr_fc344b3d21:
        from harness._translated.units.apps.desktop.src.welcome_backend_3be2ed6e33.functions import part_6 as unit_7a27ea5a360e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_welcome_backend_operations_t2p_async_arr_fc344b3d21 = True
    with state._heap.frame(state, (local_t2p_l20355_0ed3ea0e73_0, local_t2p_l20356_cadb94fd7e_1, local_t2p_l20357_c02a19ba4d_2, local_t2p_l20358_621a190d1a_3, local_t2p_l20359_abc9729e53_4,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_6 = local_t2p_l20358_621a190d1a_3.get()
                _roots.operands[-1].append(value_6)
                value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = local_t2p_l20359_abc9729e53_4.get()
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCreateCall_3067___a93cfee9ba(state, value_8, value_10)
                _roots.operands[-1].append(value_11)
                local_t2p_l20360_9b80e29e66_11 = _roots.bind(_Cell(value_11))
            with _roots.heap.statement_context:
                value_13 = _roots.keep(None)
                try:
                    try:
                        with _roots.heap.statement_context:
                            value_15 = local_t2p_l20360_9b80e29e66_11.get()
                            _roots.operands[-1].append(value_15)
                            value_16 = _Cell(value_15)
                            _roots.operands[-1].append(value_16)
                            value_17 = _Cell("@t2:async:2199:2276:parameterInput")
                            _roots.operands[-1].append(value_17)
                            value_18 = local_t2p_l20359_abc9729e53_4.get()
                            _roots.operands[-1].append(value_18)
                            value_19 = _Cell(value_18)
                            _roots.operands[-1].append(value_19)
                            value_20 = _Cell(0.0)
                            _roots.operands[-1].append(value_20)
                            value_21 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_19, value_20)
                            _roots.operands[-1].append(value_21)
                            value_22 = _Cell(value_21)
                            _roots.operands[-1].append(value_22)
                            value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_6577____e193f51a31(state, value_16, value_17, value_22)
                        with _roots.heap.statement_context:
                            value_24 = local_t2p_l20360_9b80e29e66_11.get()
                            _roots.operands[-1].append(value_24)
                            value_25 = _Cell(value_24)
                            _roots.operands[-1].append(value_25)
                            value_26 = _Cell("@t2:async:2282:2302:parameterInput")
                            _roots.operands[-1].append(value_26)
                            value_27 = local_t2p_l20359_abc9729e53_4.get()
                            _roots.operands[-1].append(value_27)
                            value_28 = _Cell(value_27)
                            _roots.operands[-1].append(value_28)
                            value_29 = _Cell(1.0)
                            _roots.operands[-1].append(value_29)
                            value_30 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_28, value_29)
                            _roots.operands[-1].append(value_30)
                            value_31 = _Cell(value_30)
                            _roots.operands[-1].append(value_31)
                            value_32 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_6577____e193f51a31(state, value_25, value_26, value_31)
                        with _roots.heap.statement_context:
                            value_33 = local_t2p_l20360_9b80e29e66_11.get()
                            _roots.operands[-1].append(value_33)
                            value_34 = _Cell(value_33)
                            _roots.operands[-1].append(value_34)
                            value_35 = _Cell("request_2199")
                            _roots.operands[-1].append(value_35)
                            value_36 = _Cell("request")
                            _roots.operands[-1].append(value_36)
                            value_37 = _Cell(True)
                            _roots.operands[-1].append(value_37)
                            value_38 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_4329____2c31de7960(state, value_34, value_35, value_36, value_37)
                        with _roots.heap.statement_context:
                            value_39 = local_t2p_l20360_9b80e29e66_11.get()
                            _roots.operands[-1].append(value_39)
                            value_40 = _Cell(value_39)
                            _roots.operands[-1].append(value_40)
                            value_41 = _Cell("signal_2282")
                            _roots.operands[-1].append(value_41)
                            value_42 = _Cell("signal")
                            _roots.operands[-1].append(value_42)
                            value_43 = _Cell(True)
                            _roots.operands[-1].append(value_43)
                            value_44 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_4329____2c31de7960(state, value_40, value_41, value_42, value_43)
                        with _roots.heap.statement_context:
                            value_45 = local_t2p_l20360_9b80e29e66_11.get()
                            _roots.operands[-1].append(value_45)
                            value_46 = _Cell(value_45)
                            _roots.operands[-1].append(value_46)
                            value_47 = local_t2p_l20355_0ed3ea0e73_0.get()
                            _roots.operands[-1].append(value_47)
                            value_48 = _storage._copy_37f69ecb266d05(value_47, False)
                            _roots.operands[-1].append(value_48)
                            value_49 = _Cell(value_48)
                            _roots.operands[-1].append(value_49)
                            value_50 = local_t2p_l20356_cadb94fd7e_1.get()
                            _roots.operands[-1].append(value_50)
                            value_51 = _storage._copy_37f69ecb266d05(value_50, False)
                            _roots.operands[-1].append(value_51)
                            value_52 = _Cell(value_51)
                            _roots.operands[-1].append(value_52)
                            value_53 = local_t2p_l20357_c02a19ba4d_2.get()
                            _roots.operands[-1].append(value_53)
                            value_54 = _Cell(value_53)
                            _roots.operands[-1].append(value_54)
                            def value_55(capture0, capture1, capture2):
                                def invoke(argument3):
                                    return unit_7a27ea5a360e.fn_welcome_backend_operations_t2p_async_218_59d0714a2b(state, capture0, capture1, capture2, _Cell(argument3))
                                def clone():
                                    value_56 = capture0.get()
                                    value_57 = _storage._copy_37f69ecb266d05(value_56, True)
                                    value_58 = _Cell(value_57)
                                    value_59 = capture1.get()
                                    value_60 = _storage._copy_37f69ecb266d05(value_59, True)
                                    value_61 = _Cell(value_60)
                                    value_62 = capture2.get()
                                    value_63 = _Cell(value_62)
                                    return value_55(value_58, value_61, value_63)
                                return _Function(unit_7a27ea5a360e.fn_welcome_backend_operations_t2p_async_218_59d0714a2b, invoke, clone, state._function_code(unit_7a27ea5a360e.fn_welcome_backend_operations_t2p_async_218_59d0714a2b), (state, capture0, capture1, capture2,))
                            value_64 = _roots.keep(value_55(value_49, value_52, value_54))
                            value_65 = _Cell(value_64)
                            _roots.operands[-1].append(value_65)
                            value_66 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncStart_13793____9b9ea7ff9f(state, value_46, value_65)
                            _roots.operands[-1].append(value_66)
                            raise _Return(value_66)
                    except _Thrown as value_14:
                        if value_14.type_key == "_exception_37f69ecb266d05":
                            with _roots.heap.scope_context:
                                local_t2p_l20361_f7dff6ea5c_66 = _roots.bind(_Cell(value_14.value))
                                with _roots.heap.statement_context:
                                    value_68 = local_t2p_l20360_9b80e29e66_11.get()
                                    _roots.operands[-1].append(value_68)
                                    value_69 = _Cell(value_68)
                                    _roots.operands[-1].append(value_69)
                                    value_70 = local_t2p_l20361_f7dff6ea5c_66.get()
                                    _roots.operands[-1].append(value_70)
                                    value_71 = _storage._copy_37f69ecb266d05(value_70, False)
                                    _roots.operands[-1].append(value_71)
                                    value_72 = _Cell(value_71)
                                    _roots.operands[-1].append(value_72)
                                    value_73 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_10108____a5607595b2(state, value_69, value_72)
                                with _roots.heap.statement_context:
                                    value_74 = local_t2p_l20360_9b80e29e66_11.get()
                                    _roots.operands[-1].append(value_74)
                                    value_75 = _Cell(value_74)
                                    _roots.operands[-1].append(value_75)
                                    value_76 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncResult_7839____f38b064867(state, value_75)
                                    _roots.operands[-1].append(value_76)
                                    raise _Return(value_76)
                        else:
                            raise
                except BaseException as value_14:
                    value_13 = value_14
                if not isinstance(value_13, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_13):
                            pass
                    except BaseException as value_14:
                        value_13 = value_14
                if value_13 is not None:
                    raise value_13
            return None
        except _Return as returned:
            return returned.value

_linked_fn_welcome_backend_operations_t2p_async_218_e5fabce36a = False
def fn_welcome_backend_operations_t2p_async_218_e5fabce36a(state, local_t2p_l20399_4b6381f3d2_0, local_t2p_l20400_7bd9caa856_1, local_t2p_l20401_a32a9eb060_2, local_t2p_l20402_bfecf4bfc4_3) -> None:
    "Generated function: fn_welcome_backend_operations_t2p_async_218_e5fabce36a"
    global _linked_fn_welcome_backend_operations_t2p_async_218_e5fabce36a, unit_232313f05355, unit_3ac9ef8ae8c9, unit_51fda80c043a, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_ac2a4879f67a, unit_be1e21d1ef0d, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_welcome_backend_operations_t2p_async_218_e5fabce36a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.apps.desktop.src.welcome_backend_3be2ed6e33.functions import part_1 as unit_3ac9ef8ae8c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_be1e21d1ef0d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_welcome_backend_operations_t2p_async_218_e5fabce36a = True
    with state._heap.frame(state, (local_t2p_l20399_4b6381f3d2_0, local_t2p_l20400_7bd9caa856_1, local_t2p_l20401_a32a9eb060_2, local_t2p_l20402_bfecf4bfc4_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l20402_bfecf4bfc4_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l20400_7bd9caa856_1.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_12 = _Cell("URL")
                        _roots.operands[-1].append(value_12)
                        value_13 = _Cell(True)
                        _roots.operands[-1].append(value_13)
                        value_14 = unit_be1e21d1ef0d.fn_t2p_rt_globals_ts_jsGlobalRead_9648____15dcfbb72f(state, value_12, value_13)
                        _roots.operands[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _roots.operands[-1].append(value_15)
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                value_16 = local_t2p_l20402_bfecf4bfc4_3.get()
                                _roots.operands[-1].append(value_16)
                                value_17 = _Cell(value_16)
                                _roots.operands[-1].append(value_17)
                                value_18 = _Cell("method_2372")
                                _roots.operands[-1].append(value_18)
                                value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_17, value_18)
                                _roots.operands[-1].append(value_19)
                                value_20 = _Cell(value_19)
                                _roots.operands[-1].append(value_20)
                                value_21 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsToStringChecked_104032__d070afdfdf(state, value_20)
                                value_22 = "/api/" + value_21
                                value_23 = value_22 + ""
                                value_24 = value_23
                                value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_24,))
                                _roots.operands[-1].append(value_25)
                                value_26 = _Cell(value_25)
                                _roots.operands[-1].append(value_26)
                                value_27 = local_t2p_l20401_a32a9eb060_2.get()
                                _roots.operands[-1].append(value_27)
                                value_28 = _Cell(value_27)
                                _roots.operands[-1].append(value_28)
                                value_29 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_28)
                                _roots.operands[-1].append(value_29)
                                value_30 = _Cell(value_29)
                                _roots.operands[-1].append(value_30)
                                value_31 = _roots.keep(_Vector([value_26, value_30], 2))
                                local_t2p_l20403_9b45cc3718_31 = _roots.bind(_Cell(value_31))
                            value_33 = _roots.keep(local_t2p_l20403_9b45cc3718_31)
                            value_34 = _roots.keep(value_33)
                        value_35 = _Cell(value_34)
                        _roots.operands[-1].append(value_35)
                        value_36 = unit_de618a50001c.fn_t2p_rt_core_ts_jsConstruct_74847____499d9d6628(state, value_15, value_35)
                        _roots.operands[-1].append(value_36)
                        value_37 = _Cell(value_36)
                        _roots.operands[-1].append(value_37)
                        value_38 = _Cell("href")
                        _roots.operands[-1].append(value_38)
                        value_39 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_37, value_38)
                        _roots.operands[-1].append(value_39)
                        value_40 = _Cell(value_39)
                        _roots.operands[-1].append(value_40)
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                value_41 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                                _roots.operands[-1].append(value_41)
                                local_t2p_l20404_03400ba6a0_41 = _roots.bind(_Cell(value_41))
                            with _roots.heap.statement_context:
                                value_43 = local_t2p_l20404_03400ba6a0_41.get()
                                _roots.operands[-1].append(value_43)
                                value_44 = _storage._copy_37f69ecb266d05(value_43, False)
                                _roots.operands[-1].append(value_44)
                                value_45 = _Cell(value_44)
                                _roots.operands[-1].append(value_45)
                                value_46 = _Cell("method")
                                _roots.operands[-1].append(value_46)
                                value_47 = "POST"
                                value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_47,))
                                _roots.operands[-1].append(value_48)
                                value_49 = _Cell(value_48)
                                _roots.operands[-1].append(value_49)
                                value_50 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_45, value_46, value_49)
                            with _roots.heap.statement_context:
                                value_51 = local_t2p_l20404_03400ba6a0_41.get()
                                _roots.operands[-1].append(value_51)
                                value_52 = _storage._copy_37f69ecb266d05(value_51, False)
                                _roots.operands[-1].append(value_52)
                                value_53 = _Cell(value_52)
                                _roots.operands[-1].append(value_53)
                                value_54 = _Cell("redirect")
                                _roots.operands[-1].append(value_54)
                                value_55 = "error"
                                value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_55,))
                                _roots.operands[-1].append(value_56)
                                value_57 = _Cell(value_56)
                                _roots.operands[-1].append(value_57)
                                value_58 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_53, value_54, value_57)
                            with _roots.heap.statement_context:
                                value_59 = local_t2p_l20404_03400ba6a0_41.get()
                                _roots.operands[-1].append(value_59)
                                value_60 = _storage._copy_37f69ecb266d05(value_59, False)
                                _roots.operands[-1].append(value_60)
                                value_61 = _Cell(value_60)
                                _roots.operands[-1].append(value_61)
                                value_62 = local_t2p_l20402_bfecf4bfc4_3.get()
                                _roots.operands[-1].append(value_62)
                                value_63 = _Cell(value_62)
                                _roots.operands[-1].append(value_63)
                                value_64 = _Cell("signal_2282")
                                _roots.operands[-1].append(value_64)
                                value_65 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_63, value_64)
                                _roots.operands[-1].append(value_65)
                                value_66 = _Cell(value_65)
                                _roots.operands[-1].append(value_66)
                                value_67 = _Cell("undefined")
                                _roots.operands[-1].append(value_67)
                                value_68 = _Cell(True)
                                _roots.operands[-1].append(value_68)
                                value_69 = unit_be1e21d1ef0d.fn_t2p_rt_globals_ts_jsGlobalRead_9648____15dcfbb72f(state, value_67, value_68)
                                _roots.operands[-1].append(value_69)
                                value_70 = _Cell(value_69)
                                _roots.operands[-1].append(value_70)
                                value_71 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_66, value_70)
                                value_72 = value_71
                                value_73 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_72,))
                                _roots.operands[-1].append(value_73)
                                value_74 = _Cell(value_73)
                                _roots.operands[-1].append(value_74)
                                value_75 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_74)
                                if value_75:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_77 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                                            _roots.operands[-1].append(value_77)
                                            local_t2p_l20405_c818339f41_77 = _roots.bind(_Cell(value_77))
                                        value_79 = local_t2p_l20405_c818339f41_77.get()
                                        _roots.operands[-1].append(value_79)
                                        value_80 = _storage._copy_37f69ecb266d05(value_79, False)
                                        _roots.operands[-1].append(value_80)
                                        value_81 = _roots.keep(value_80)
                                    value_76 = value_81
                                else:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_82 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                                            _roots.operands[-1].append(value_82)
                                            local_t2p_l20406_ee4e96e742_82 = _roots.bind(_Cell(value_82))
                                        with _roots.heap.statement_context:
                                            value_84 = local_t2p_l20406_ee4e96e742_82.get()
                                            _roots.operands[-1].append(value_84)
                                            value_85 = _storage._copy_37f69ecb266d05(value_84, False)
                                            _roots.operands[-1].append(value_85)
                                            value_86 = _Cell(value_85)
                                            _roots.operands[-1].append(value_86)
                                            value_87 = _Cell("signal")
                                            _roots.operands[-1].append(value_87)
                                            value_88 = local_t2p_l20402_bfecf4bfc4_3.get()
                                            _roots.operands[-1].append(value_88)
                                            value_89 = _Cell(value_88)
                                            _roots.operands[-1].append(value_89)
                                            value_90 = _Cell("signal_2282")
                                            _roots.operands[-1].append(value_90)
                                            value_91 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_89, value_90)
                                            _roots.operands[-1].append(value_91)
                                            value_92 = _Cell(value_91)
                                            _roots.operands[-1].append(value_92)
                                            value_93 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_86, value_87, value_92)
                                        value_94 = local_t2p_l20406_ee4e96e742_82.get()
                                        _roots.operands[-1].append(value_94)
                                        value_95 = _storage._copy_37f69ecb266d05(value_94, False)
                                        _roots.operands[-1].append(value_95)
                                        value_96 = _roots.keep(value_95)
                                    value_76 = value_96
                                value_97 = _Cell(value_76)
                                _roots.operands[-1].append(value_97)
                                value_98 = unit_232313f05355.fn_t2p_rt_core_ts_jsCopyDataProperties_2813_f9cc4195ea(state, value_61, value_97)
                            with _roots.heap.statement_context:
                                value_99 = local_t2p_l20404_03400ba6a0_41.get()
                                _roots.operands[-1].append(value_99)
                                value_100 = _storage._copy_37f69ecb266d05(value_99, False)
                                _roots.operands[-1].append(value_100)
                                value_101 = _Cell(value_100)
                                _roots.operands[-1].append(value_101)
                                value_102 = _Cell("headers")
                                _roots.operands[-1].append(value_102)
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_103 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                                        _roots.operands[-1].append(value_103)
                                        local_t2p_l20407_ffcbb1d6a5_103 = _roots.bind(_Cell(value_103))
                                    with _roots.heap.statement_context:
                                        value_105 = local_t2p_l20407_ffcbb1d6a5_103.get()
                                        _roots.operands[-1].append(value_105)
                                        value_106 = _storage._copy_37f69ecb266d05(value_105, False)
                                        _roots.operands[-1].append(value_106)
                                        value_107 = _Cell(value_106)
                                        _roots.operands[-1].append(value_107)
                                        value_108 = _Cell("content-type")
                                        _roots.operands[-1].append(value_108)
                                        value_109 = "application/json"
                                        value_110 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_109,))
                                        _roots.operands[-1].append(value_110)
                                        value_111 = _Cell(value_110)
                                        _roots.operands[-1].append(value_111)
                                        value_112 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_107, value_108, value_111)
                                    with _roots.heap.statement_context:
                                        value_113 = local_t2p_l20407_ffcbb1d6a5_103.get()
                                        _roots.operands[-1].append(value_113)
                                        value_114 = _storage._copy_37f69ecb266d05(value_113, False)
                                        _roots.operands[-1].append(value_114)
                                        value_115 = _Cell(value_114)
                                        _roots.operands[-1].append(value_115)
                                        value_116 = _Cell("cookie")
                                        _roots.operands[-1].append(value_116)
                                        value_117 = local_t2p_l20399_4b6381f3d2_0.get()
                                        _roots.operands[-1].append(value_117)
                                        value_118 = _storage._copy_37f69ecb266d05(value_117, False)
                                        _roots.operands[-1].append(value_118)
                                        value_119 = _Cell(value_118)
                                        _roots.operands[-1].append(value_119)
                                        value_120 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_115, value_116, value_119)
                                    value_121 = local_t2p_l20407_ffcbb1d6a5_103.get()
                                    _roots.operands[-1].append(value_121)
                                    value_122 = _storage._copy_37f69ecb266d05(value_121, False)
                                    _roots.operands[-1].append(value_122)
                                    value_123 = _roots.keep(value_122)
                                value_124 = _Cell(value_123)
                                _roots.operands[-1].append(value_124)
                                value_125 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_101, value_102, value_124)
                            with _roots.heap.statement_context:
                                value_126 = local_t2p_l20404_03400ba6a0_41.get()
                                _roots.operands[-1].append(value_126)
                                value_127 = _storage._copy_37f69ecb266d05(value_126, False)
                                _roots.operands[-1].append(value_127)
                                value_128 = _Cell(value_127)
                                _roots.operands[-1].append(value_128)
                                value_129 = _Cell("body")
                                _roots.operands[-1].append(value_129)
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_130 = _Cell("JSON")
                                        _roots.operands[-1].append(value_130)
                                        value_131 = _Cell(True)
                                        _roots.operands[-1].append(value_131)
                                        value_132 = unit_be1e21d1ef0d.fn_t2p_rt_globals_ts_jsGlobalRead_9648____15dcfbb72f(state, value_130, value_131)
                                        _roots.operands[-1].append(value_132)
                                        local_t2p_l20408_0d9a304c01_132 = _roots.bind(_Cell(value_132))
                                    with _roots.heap.statement_context:
                                        value_134 = local_t2p_l20408_0d9a304c01_132.get()
                                        _roots.operands[-1].append(value_134)
                                        value_135 = _storage._copy_37f69ecb266d05(value_134, False)
                                        _roots.operands[-1].append(value_135)
                                        value_136 = _Cell(value_135)
                                        _roots.operands[-1].append(value_136)
                                        value_137 = "stringify"
                                        value_138 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_137,))
                                        _roots.operands[-1].append(value_138)
                                        value_139 = _Cell(value_138)
                                        _roots.operands[-1].append(value_139)
                                        value_140 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_136, value_139)
                                        _roots.operands[-1].append(value_140)
                                        local_t2p_l20409_7a628406bf_140 = _roots.bind(_Cell(value_140))
                                    with _roots.heap.statement_context:
                                        value_142 = local_t2p_l20408_0d9a304c01_132.get()
                                        _roots.operands[-1].append(value_142)
                                        value_143 = _storage._copy_37f69ecb266d05(value_142, False)
                                        _roots.operands[-1].append(value_143)
                                        value_144 = _Cell(value_143)
                                        _roots.operands[-1].append(value_144)
                                        value_145 = local_t2p_l20409_7a628406bf_140.get()
                                        _roots.operands[-1].append(value_145)
                                        value_146 = _storage._copy_37f69ecb266d05(value_145, False)
                                        _roots.operands[-1].append(value_146)
                                        value_147 = _Cell(value_146)
                                        _roots.operands[-1].append(value_147)
                                        value_148 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_144, value_147)
                                        _roots.operands[-1].append(value_148)
                                        local_t2p_l20410_87cbe18e33_148 = _roots.bind(_Cell(value_148))
                                    value_150 = local_t2p_l20410_87cbe18e33_148.get()
                                    _roots.operands[-1].append(value_150)
                                    value_151 = _storage._copy_37f69ecb266d05(value_150, False)
                                    _roots.operands[-1].append(value_151)
                                    value_152 = _Cell(value_151)
                                    _roots.operands[-1].append(value_152)
                                    value_153 = local_t2p_l20408_0d9a304c01_132.get()
                                    _roots.operands[-1].append(value_153)
                                    value_154 = _storage._copy_37f69ecb266d05(value_153, False)
                                    _roots.operands[-1].append(value_154)
                                    value_155 = _Cell(value_154)
                                    _roots.operands[-1].append(value_155)
                                    value_156 = local_t2p_l20409_7a628406bf_140.get()
                                    _roots.operands[-1].append(value_156)
                                    value_157 = _storage._copy_37f69ecb266d05(value_156, False)
                                    _roots.operands[-1].append(value_157)
                                    value_158 = _Cell(value_157)
                                    _roots.operands[-1].append(value_158)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            def value_159():
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_160 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                                                        _roots.operands[-1].append(value_160)
                                                        local_t2p_l20411_323095e278_160 = _roots.bind(_Cell(value_160))
                                                    with _roots.heap.statement_context:
                                                        value_162 = local_t2p_l20411_323095e278_160.get()
                                                        _roots.operands[-1].append(value_162)
                                                        value_163 = _storage._copy_37f69ecb266d05(value_162, False)
                                                        _roots.operands[-1].append(value_163)
                                                        value_164 = _Cell(value_163)
                                                        _roots.operands[-1].append(value_164)
                                                        value_165 = _Cell("type")
                                                        _roots.operands[-1].append(value_165)
                                                        value_166 = "client-request"
                                                        value_167 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_166,))
                                                        _roots.operands[-1].append(value_167)
                                                        value_168 = _Cell(value_167)
                                                        _roots.operands[-1].append(value_168)
                                                        value_169 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_164, value_165, value_168)
                                                    with _roots.heap.statement_context:
                                                        value_170 = local_t2p_l20411_323095e278_160.get()
                                                        _roots.operands[-1].append(value_170)
                                                        value_171 = _storage._copy_37f69ecb266d05(value_170, False)
                                                        _roots.operands[-1].append(value_171)
                                                        value_172 = _Cell(value_171)
                                                        _roots.operands[-1].append(value_172)
                                                        value_173 = _Cell("rpcId")
                                                        _roots.operands[-1].append(value_173)
                                                        value_174 = local_t2p_l20402_bfecf4bfc4_3.get()
                                                        _roots.operands[-1].append(value_174)
                                                        value_175 = _Cell(value_174)
                                                        _roots.operands[-1].append(value_175)
                                                        value_176 = _Cell("rpcId_2341")
                                                        _roots.operands[-1].append(value_176)
                                                        value_177 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_175, value_176)
                                                        _roots.operands[-1].append(value_177)
                                                        value_178 = _Cell(value_177)
                                                        _roots.operands[-1].append(value_178)
                                                        value_179 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_172, value_173, value_178)
                                                    with _roots.heap.statement_context:
                                                        value_180 = local_t2p_l20411_323095e278_160.get()
                                                        _roots.operands[-1].append(value_180)
                                                        value_181 = _storage._copy_37f69ecb266d05(value_180, False)
                                                        _roots.operands[-1].append(value_181)
                                                        value_182 = _Cell(value_181)
                                                        _roots.operands[-1].append(value_182)
                                                        value_183 = _Cell("method")
                                                        _roots.operands[-1].append(value_183)
                                                        value_184 = local_t2p_l20402_bfecf4bfc4_3.get()
                                                        _roots.operands[-1].append(value_184)
                                                        value_185 = _Cell(value_184)
                                                        _roots.operands[-1].append(value_185)
                                                        value_186 = _Cell("method_2372")
                                                        _roots.operands[-1].append(value_186)
                                                        value_187 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_185, value_186)
                                                        _roots.operands[-1].append(value_187)
                                                        value_188 = _Cell(value_187)
                                                        _roots.operands[-1].append(value_188)
                                                        value_189 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_182, value_183, value_188)
                                                    with _roots.heap.statement_context:
                                                        value_190 = local_t2p_l20411_323095e278_160.get()
                                                        _roots.operands[-1].append(value_190)
                                                        value_191 = _storage._copy_37f69ecb266d05(value_190, False)
                                                        _roots.operands[-1].append(value_191)
                                                        value_192 = _Cell(value_191)
                                                        _roots.operands[-1].append(value_192)
                                                        value_193 = _Cell("payload")
                                                        _roots.operands[-1].append(value_193)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_194 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                                                                _roots.operands[-1].append(value_194)
                                                                local_t2p_l20412_1f8fd263d1_194 = _roots.bind(_Cell(value_194))
                                                            with _roots.heap.statement_context:
                                                                value_196 = local_t2p_l20412_1f8fd263d1_194.get()
                                                                _roots.operands[-1].append(value_196)
                                                                value_197 = _storage._copy_37f69ecb266d05(value_196, False)
                                                                _roots.operands[-1].append(value_197)
                                                                value_198 = _Cell(value_197)
                                                                _roots.operands[-1].append(value_198)
                                                                value_199 = _Cell("args")
                                                                _roots.operands[-1].append(value_199)
                                                                value_200 = local_t2p_l20402_bfecf4bfc4_3.get()
                                                                _roots.operands[-1].append(value_200)
                                                                value_201 = _Cell(value_200)
                                                                _roots.operands[-1].append(value_201)
                                                                value_202 = _Cell("request_2199")
                                                                _roots.operands[-1].append(value_202)
                                                                value_203 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_201, value_202)
                                                                _roots.operands[-1].append(value_203)
                                                                value_204 = _Cell(value_203)
                                                                _roots.operands[-1].append(value_204)
                                                                value_205 = _Cell("args")
                                                                _roots.operands[-1].append(value_205)
                                                                value_206 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_204, value_205)
                                                                _roots.operands[-1].append(value_206)
                                                                value_207 = _Cell(value_206)
                                                                _roots.operands[-1].append(value_207)
                                                                value_208 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_198, value_199, value_207)
                                                            value_209 = local_t2p_l20412_1f8fd263d1_194.get()
                                                            _roots.operands[-1].append(value_209)
                                                            value_210 = _storage._copy_37f69ecb266d05(value_209, False)
                                                            _roots.operands[-1].append(value_210)
                                                            value_211 = _roots.keep(value_210)
                                                        value_212 = _Cell(value_211)
                                                        _roots.operands[-1].append(value_212)
                                                        value_213 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_192, value_193, value_212)
                                                    value_214 = local_t2p_l20411_323095e278_160.get()
                                                    _roots.operands[-1].append(value_214)
                                                    value_215 = _storage._copy_37f69ecb266d05(value_214, False)
                                                    _roots.operands[-1].append(value_215)
                                                    value_216 = _roots.keep(value_215)
                                                return value_216
                                            value_217 = _roots.keep(value_159())
                                            value_218 = _Cell(value_217)
                                            _roots.operands[-1].append(value_218)
                                            value_219 = _roots.keep(_Vector([value_218], 1))
                                            local_t2p_l20413_7895461d8c_219 = _roots.bind(_Cell(value_219))
                                        value_221 = _roots.keep(local_t2p_l20413_7895461d8c_219)
                                        value_222 = _roots.keep(value_221)
                                    value_223 = _Cell(value_222)
                                    _roots.operands[-1].append(value_223)
                                    value_224 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_152, value_155, value_158, value_223)
                                    _roots.operands[-1].append(value_224)
                                    value_225 = _roots.keep(value_224)
                                value_226 = _Cell(value_225)
                                _roots.operands[-1].append(value_226)
                                value_227 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_128, value_129, value_226)
                            value_228 = local_t2p_l20404_03400ba6a0_41.get()
                            _roots.operands[-1].append(value_228)
                            value_229 = _storage._copy_37f69ecb266d05(value_228, False)
                            _roots.operands[-1].append(value_229)
                            value_230 = _roots.keep(value_229)
                        value_231 = _Cell(value_230)
                        _roots.operands[-1].append(value_231)
                        value_232 = _roots.keep(_Vector([value_40, value_231], 2))
                        local_t2p_l20414_a1e8b214f3_232 = _roots.bind(_Cell(value_232))
                    value_234 = _roots.keep(local_t2p_l20414_a1e8b214f3_232)
                    value_235 = _roots.keep(value_234)
                value_236 = _Cell(value_235)
                _roots.operands[-1].append(value_236)
                value_237 = _Cell("send")
                _roots.operands[-1].append(value_237)
                value_238 = _Cell(True)
                _roots.operands[-1].append(value_238)
                value_239 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_9, value_11, value_236, value_237, value_238)
                _roots.operands[-1].append(value_239)
                value_240 = _Cell(value_239)
                _roots.operands[-1].append(value_240)
                value_241 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_6, value_240)
            with _roots.heap.statement_context:
                value_242 = local_t2p_l20402_bfecf4bfc4_3.get()
                _roots.operands[-1].append(value_242)
                value_243 = _Cell(value_242)
                _roots.operands[-1].append(value_243)
                value_244 = local_t2p_l20399_4b6381f3d2_0.get()
                _roots.operands[-1].append(value_244)
                value_245 = _storage._copy_37f69ecb266d05(value_244, False)
                _roots.operands[-1].append(value_245)
                value_246 = _Cell(value_245)
                _roots.operands[-1].append(value_246)
                value_247 = local_t2p_l20400_7bd9caa856_1.get()
                _roots.operands[-1].append(value_247)
                value_248 = _storage._copy_37f69ecb266d05(value_247, False)
                _roots.operands[-1].append(value_248)
                value_249 = _Cell(value_248)
                _roots.operands[-1].append(value_249)
                value_250 = local_t2p_l20401_a32a9eb060_2.get()
                _roots.operands[-1].append(value_250)
                value_251 = _Cell(value_250)
                _roots.operands[-1].append(value_251)
                def value_252(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_3ac9ef8ae8c9.fn_welcome_backend_operations_t2p_async_218_e94041e7fc(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_253 = capture0.get()
                        value_254 = _storage._copy_37f69ecb266d05(value_253, True)
                        value_255 = _Cell(value_254)
                        value_256 = capture1.get()
                        value_257 = _storage._copy_37f69ecb266d05(value_256, True)
                        value_258 = _Cell(value_257)
                        value_259 = capture2.get()
                        value_260 = _Cell(value_259)
                        return value_252(value_255, value_258, value_260)
                    return _Function(unit_3ac9ef8ae8c9.fn_welcome_backend_operations_t2p_async_218_e94041e7fc, invoke, clone, state._function_code(unit_3ac9ef8ae8c9.fn_welcome_backend_operations_t2p_async_218_e94041e7fc), (state, capture0, capture1, capture2,))
                value_261 = _roots.keep(value_252(value_246, value_249, value_251))
                value_262 = _Cell(value_261)
                _roots.operands[-1].append(value_262)
                value_263 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_243, value_262)
            return None
        except _Return as returned:
            return returned.value
