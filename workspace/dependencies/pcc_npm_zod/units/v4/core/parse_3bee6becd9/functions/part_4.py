# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_24f7909a7b = False
def fn____npm_cache_packages_e149b34141797f1bdf_24f7909a7b(state, local_t2p_l192_b4c235048b_0, local_t2p_l193_447a231ebb_1, local_t2p_l194_cfeac37c04_2, _by_value=False) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_24f7909a7b"
    if not _by_value:
        local_t2p_l192_b4c235048b_0 = local_t2p_l192_b4c235048b_0._value if not local_t2p_l192_b4c235048b_0._state else local_t2p_l192_b4c235048b_0.get()
        local_t2p_l193_447a231ebb_1 = local_t2p_l193_447a231ebb_1._value if not local_t2p_l193_447a231ebb_1._state else local_t2p_l193_447a231ebb_1.get()
        local_t2p_l194_cfeac37c04_2 = local_t2p_l194_cfeac37c04_2._value if not local_t2p_l194_cfeac37c04_2._state else local_t2p_l194_cfeac37c04_2.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_24f7909a7b, unit_02428befb117, unit_36bc92ef753e, unit_a28d0c353178, unit_a3f5c78ce292
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_24f7909a7b:
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_a as unit_02428befb117
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_0 as unit_36bc92ef753e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_24f7909a7b = True
    try:
        value_4 = local_t2p_l194_cfeac37c04_2
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_5, True)
        if value_6:
            value_7 = local_t2p_l194_cfeac37c04_2
            value_8 = local_t2p_l192_b4c235048b_0
            value_9 = _Cell(value_8)
            value_10 = local_t2p_l193_447a231ebb_1
            value_11 = _Cell(value_10)
            def value_12(capture0, capture1):
                def invoke(argument2):
                    return unit_02428befb117.fn____npm_cache_packages_e149b34141797f1bdf_f1611c447f(state, capture0, capture1, _Cell(argument2))
                def clone():
                    value_13 = capture0._value if not capture0._state else capture0.get()
                    value_14 = _storage._copy_e18b50ad06c684(value_13, True)
                    value_15 = _Cell(value_14)
                    value_16 = capture1._value if not capture1._state else capture1.get()
                    value_17 = _Cell(value_16)
                    return value_12(value_15, value_17)
                return _Function(unit_02428befb117.fn____npm_cache_packages_e149b34141797f1bdf_f1611c447f, invoke, clone, state._function_code(unit_02428befb117.fn____npm_cache_packages_e149b34141797f1bdf_f1611c447f), (state, capture0, capture1,))
            value_18 = value_12(value_9, value_11)
            value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_18, True)
        else:
            value_20 = local_t2p_l194_cfeac37c04_2
            value_21 = local_t2p_l192_b4c235048b_0
            value_22 = _Cell(value_21)
            value_23 = local_t2p_l193_447a231ebb_1
            value_24 = _Cell(value_23)
            def value_25(capture0, capture1):
                def invoke(argument2):
                    return unit_36bc92ef753e.fn____npm_cache_packages_e149b34141797f1bdf_01cdc5b622(state, capture0, capture1, _Cell(argument2))
                def clone():
                    value_26 = capture0._value if not capture0._state else capture0.get()
                    value_27 = _storage._copy_e18b50ad06c684(value_26, True)
                    value_28 = _Cell(value_27)
                    value_29 = capture1._value if not capture1._state else capture1.get()
                    value_30 = _Cell(value_29)
                    return value_25(value_28, value_30)
                return _Function(unit_36bc92ef753e.fn____npm_cache_packages_e149b34141797f1bdf_01cdc5b622, invoke, clone, state._function_code(unit_36bc92ef753e.fn____npm_cache_packages_e149b34141797f1bdf_01cdc5b622), (state, capture0, capture1,))
            value_31 = value_25(value_22, value_24)
            value_32 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_20, value_31, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_4d537d458c = False
def fn____npm_cache_packages_e149b34141797f1bdf_4d537d458c(state, local_t2p_l255_f3b5395029_0, local_t2p_l256_f6bd75e590_1, local_t2p_l257_5f50f1db47_2, _by_value=False) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_4d537d458c"
    if not _by_value:
        local_t2p_l255_f3b5395029_0 = local_t2p_l255_f3b5395029_0._value if not local_t2p_l255_f3b5395029_0._state else local_t2p_l255_f3b5395029_0.get()
        local_t2p_l256_f6bd75e590_1 = local_t2p_l256_f6bd75e590_1._value if not local_t2p_l256_f6bd75e590_1._state else local_t2p_l256_f6bd75e590_1.get()
        local_t2p_l257_5f50f1db47_2 = local_t2p_l257_5f50f1db47_2._value if not local_t2p_l257_5f50f1db47_2._state else local_t2p_l257_5f50f1db47_2.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_4d537d458c, unit_36bc92ef753e, unit_a28d0c353178
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_4d537d458c:
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_0 as unit_36bc92ef753e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_4d537d458c = True
    try:
        value_4 = local_t2p_l257_5f50f1db47_2
        value_5 = local_t2p_l257_5f50f1db47_2
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_5, True)
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_4, "schema_1074", value_6, True)
        value_8 = local_t2p_l257_5f50f1db47_2
        value_9 = local_t2p_l255_f3b5395029_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l256_f6bd75e590_1
        value_12 = _Cell(value_11)
        def value_13(capture0, capture1):
            def invoke(argument2):
                return unit_36bc92ef753e.fn____npm_cache_packages_e149b34141797f1bdf_18e025a355(state, capture0, capture1, _Cell(argument2))
            def clone():
                value_14 = capture0._value if not capture0._state else capture0.get()
                value_15 = _storage._copy_e18b50ad06c684(value_14, True)
                value_16 = _Cell(value_15)
                value_17 = capture1._value if not capture1._state else capture1.get()
                value_18 = _Cell(value_17)
                return value_13(value_16, value_18)
            return _Function(unit_36bc92ef753e.fn____npm_cache_packages_e149b34141797f1bdf_18e025a355, invoke, clone, state._function_code(unit_36bc92ef753e.fn____npm_cache_packages_e149b34141797f1bdf_18e025a355), (state, capture0, capture1,))
        value_19 = value_13(value_10, value_12)
        value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_8, value_19, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_be34798ab8 = False
def fn____npm_cache_packages_e149b34141797f1bdf_be34798ab8(state, local_t2p_l381_1f63369ed3_0, local_t2p_l382_eec980ca0d_1, _by_value=False) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_be34798ab8"
    if not _by_value:
        local_t2p_l381_1f63369ed3_0 = local_t2p_l381_1f63369ed3_0._value if not local_t2p_l381_1f63369ed3_0._state else local_t2p_l381_1f63369ed3_0.get()
        local_t2p_l382_eec980ca0d_1 = local_t2p_l382_eec980ca0d_1._value if not local_t2p_l382_eec980ca0d_1._state else local_t2p_l382_eec980ca0d_1.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_be34798ab8, unit_a28d0c353178, unit_dbbe94e869d8
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_be34798ab8:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_6 as unit_dbbe94e869d8
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_be34798ab8 = True
    try:
        value_3 = local_t2p_l382_eec980ca0d_1
        value_4 = local_t2p_l382_eec980ca0d_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        local_t2p_l383_c3ad26a57c_5 = value_5
        value_7 = local_t2p_l382_eec980ca0d_1
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCell_4869____fdabf40607(state, value_7, "result_3437", True)
        value_9 = local_t2p_l383_c3ad26a57c_5
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_8, value_9, True)
        value_11 = local_t2p_l383_c3ad26a57c_5
        value_12 = value_11
        value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_12, True)
        value_14 = local_t2p_l382_eec980ca0d_1
        value_15 = local_t2p_l381_1f63369ed3_0
        value_16 = _Cell(value_15)
        def value_17(capture0):
            def invoke(argument1):
                return unit_dbbe94e869d8.fn____npm_cache_packages_e149b34141797f1bdf_78a30666ef(state, capture0, _Cell(argument1))
            def clone():
                value_18 = capture0._value if not capture0._state else capture0.get()
                value_19 = _storage._copy_e18b50ad06c684(value_18, True)
                value_20 = _Cell(value_19)
                return value_17(value_20)
            return _Function(unit_dbbe94e869d8.fn____npm_cache_packages_e149b34141797f1bdf_78a30666ef, invoke, clone, state._function_code(unit_dbbe94e869d8.fn____npm_cache_packages_e149b34141797f1bdf_78a30666ef), (state, capture0,))
        value_21 = value_17(value_16)
        value_22 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_14, value_21, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_b7db0521a1 = False
def fn____npm_cache_packages_e149b34141797f1bdf_b7db0521a1(state, local_t2p_l388_6f31287587_0, local_t2p_l389_3da7494dc8_1, _by_value=False) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b7db0521a1"
    if not _by_value:
        local_t2p_l388_6f31287587_0 = local_t2p_l388_6f31287587_0._value if not local_t2p_l388_6f31287587_0._state else local_t2p_l388_6f31287587_0.get()
        local_t2p_l389_3da7494dc8_1 = local_t2p_l389_3da7494dc8_1._value if not local_t2p_l389_3da7494dc8_1._state else local_t2p_l389_3da7494dc8_1.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_b7db0521a1, unit_a28d0c353178, unit_a3f5c78ce292, unit_dbbe94e869d8
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_b7db0521a1:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_6 as unit_dbbe94e869d8
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_b7db0521a1 = True
    try:
        value_3 = local_t2p_l389_3da7494dc8_1
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_3, True)
        value_5 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_4, True)
        if value_5:
            value_6 = local_t2p_l389_3da7494dc8_1
            value_7 = local_t2p_l388_6f31287587_0
            value_8 = _Cell(value_7)
            def value_9(capture0):
                def invoke(argument1):
                    return unit_dbbe94e869d8.fn____npm_cache_packages_e149b34141797f1bdf_2ad3e3554d(state, capture0, _Cell(argument1))
                def clone():
                    value_10 = capture0._value if not capture0._state else capture0.get()
                    value_11 = _storage._copy_e18b50ad06c684(value_10, True)
                    value_12 = _Cell(value_11)
                    return value_9(value_12)
                return _Function(unit_dbbe94e869d8.fn____npm_cache_packages_e149b34141797f1bdf_2ad3e3554d, invoke, clone, state._function_code(unit_dbbe94e869d8.fn____npm_cache_packages_e149b34141797f1bdf_2ad3e3554d), (state, capture0,))
            value_13 = value_9(value_8)
            value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_13, True)
        else:
            value_15 = local_t2p_l389_3da7494dc8_1
            value_16 = local_t2p_l388_6f31287587_0
            value_17 = _Cell(value_16)
            def value_18(capture0):
                def invoke(argument1):
                    return unit_dbbe94e869d8.fn____npm_cache_packages_e149b34141797f1bdf_78a30666ef(state, capture0, _Cell(argument1))
                def clone():
                    value_19 = capture0._value if not capture0._state else capture0.get()
                    value_20 = _storage._copy_e18b50ad06c684(value_19, True)
                    value_21 = _Cell(value_20)
                    return value_18(value_21)
                return _Function(unit_dbbe94e869d8.fn____npm_cache_packages_e149b34141797f1bdf_78a30666ef, invoke, clone, state._function_code(unit_dbbe94e869d8.fn____npm_cache_packages_e149b34141797f1bdf_78a30666ef), (state, capture0,))
            value_22 = value_18(value_17)
            value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_15, value_22, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_27211083bf = False
def fn____npm_cache_packages_e149b34141797f1bdf_27211083bf(state, local_t2p_l422_e0d8907585_0, local_t2p_l423_fc274b76e1_1, local_t2p_l424_7b20a309d4_2, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_27211083bf"
    if not _by_value:
        local_t2p_l422_e0d8907585_0 = local_t2p_l422_e0d8907585_0._value if not local_t2p_l422_e0d8907585_0._state else local_t2p_l422_e0d8907585_0.get()
        local_t2p_l423_fc274b76e1_1 = local_t2p_l423_fc274b76e1_1._value if not local_t2p_l423_fc274b76e1_1._state else local_t2p_l423_fc274b76e1_1.get()
        local_t2p_l424_7b20a309d4_2 = local_t2p_l424_7b20a309d4_2._value if not local_t2p_l424_7b20a309d4_2._state else local_t2p_l424_7b20a309d4_2.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_27211083bf, unit_51fda80c043a, unit_a1cb8cd74ab7, unit_a28d0c353178
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_27211083bf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_b as unit_a1cb8cd74ab7
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_27211083bf = True
    try:
        value_4 = local_t2p_l423_fc274b76e1_1
        value_5 = local_t2p_l424_7b20a309d4_2
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCreateCall_4046___db38678a25(state, value_4, value_5, True)
        local_t2p_l425_ecf64a3b95_6 = value_6
        value_8 = None
        try:
            try:
                value_10 = local_t2p_l425_ecf64a3b95_6
                value_11 = local_t2p_l424_7b20a309d4_2
                value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
                value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, value_10, "@t2:async:3336:3342:parameterInput", value_12, True)
                value_14 = local_t2p_l425_ecf64a3b95_6
                value_15 = local_t2p_l424_7b20a309d4_2
                value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 1.0, True)
                value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, value_14, "@t2:async:3344:3349:parameterInput", value_16, True)
                value_18 = local_t2p_l425_ecf64a3b95_6
                value_19 = local_t2p_l424_7b20a309d4_2
                value_20 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_19, 2.0, True)
                value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, value_18, "@t2:async:3351:3355:parameterInput", value_20, True)
                value_22 = local_t2p_l425_ecf64a3b95_6
                value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_22, "schema_3336", "schema", True, True)
                value_24 = local_t2p_l425_ecf64a3b95_6
                value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_24, "value_3344", "value", True, True)
                value_26 = local_t2p_l425_ecf64a3b95_6
                value_27 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_26, "_ctx_3351", "_ctx", True, True)
                value_28 = local_t2p_l425_ecf64a3b95_6
                value_29 = local_t2p_l422_e0d8907585_0
                value_30 = _Cell(value_29)
                def value_31(capture0):
                    def invoke(argument1):
                        return unit_a1cb8cd74ab7.fn____npm_cache_packages_e149b34141797f1bdf_d024ce325d(state, capture0, _Cell(argument1))
                    def clone():
                        value_32 = capture0._value if not capture0._state else capture0.get()
                        value_33 = _storage._copy_e18b50ad06c684(value_32, True)
                        value_34 = _Cell(value_33)
                        return value_31(value_34)
                    return _Function(unit_a1cb8cd74ab7.fn____npm_cache_packages_e149b34141797f1bdf_d024ce325d, invoke, clone, state._function_code(unit_a1cb8cd74ab7.fn____npm_cache_packages_e149b34141797f1bdf_d024ce325d), (state, capture0,))
                value_35 = value_31(value_30)
                value_36 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncStart_22679____71b9adcd91(state, value_28, value_35, True)
                raise _Return(value_36)
            except _Thrown as value_9:
                if value_9.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l426_7af04a8f4d_36 = _Cell(value_9.value)
                    value_38 = local_t2p_l425_ecf64a3b95_6
                    value_39 = local_t2p_l426_7af04a8f4d_36._value if not local_t2p_l426_7af04a8f4d_36._state else local_t2p_l426_7af04a8f4d_36.get()
                    value_40 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67(state, value_38, value_39, True)
                    value_41 = local_t2p_l425_ecf64a3b95_6
                    value_42 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncResult_8779____c593356314(state, value_41, True)
                    raise _Return(value_42)
                else:
                    raise
        except BaseException as value_9:
            value_8 = value_9
        if not isinstance(value_8, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_8):
                    pass
            except BaseException as value_9:
                value_8 = value_9
        if value_8 is not None:
            raise value_8
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_9347e30262 = False
def fn____npm_cache_packages_e149b34141797f1bdf_9347e30262(state, local_t2p_l503_ed16e6bea3_0, local_t2p_l504_6040cb87d3_1, local_t2p_l505_c54c4e8bce_2, local_t2p_l506_edb8dfdf9f_3, local_t2p_l507_974132fc1e_4, local_t2p_l508_c00033ee7a_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_9347e30262"
    if not _by_value:
        local_t2p_l503_ed16e6bea3_0 = local_t2p_l503_ed16e6bea3_0._value if not local_t2p_l503_ed16e6bea3_0._state else local_t2p_l503_ed16e6bea3_0.get()
        local_t2p_l504_6040cb87d3_1 = local_t2p_l504_6040cb87d3_1._value if not local_t2p_l504_6040cb87d3_1._state else local_t2p_l504_6040cb87d3_1.get()
        local_t2p_l505_c54c4e8bce_2 = local_t2p_l505_c54c4e8bce_2._value if not local_t2p_l505_c54c4e8bce_2._state else local_t2p_l505_c54c4e8bce_2.get()
        local_t2p_l506_edb8dfdf9f_3 = local_t2p_l506_edb8dfdf9f_3._value if not local_t2p_l506_edb8dfdf9f_3._state else local_t2p_l506_edb8dfdf9f_3.get()
        local_t2p_l508_c00033ee7a_5 = local_t2p_l508_c00033ee7a_5._value if not local_t2p_l508_c00033ee7a_5._state else local_t2p_l508_c00033ee7a_5.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_9347e30262, unit_51fda80c043a, unit_ca6ee9c8fcbb
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_9347e30262:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_c as unit_ca6ee9c8fcbb
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_9347e30262 = True
    try:
        value_7 = local_t2p_l503_ed16e6bea3_0
        value_8 = local_t2p_l504_6040cb87d3_1
        value_9 = local_t2p_l508_c00033ee7a_5
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l505_c54c4e8bce_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l506_edb8dfdf9f_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l508_c00033ee7a_5
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 0.0, True)
        value_17 = local_t2p_l508_c00033ee7a_5
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 1.0, True)
        value_19 = local_t2p_l508_c00033ee7a_5
        value_20 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_19, 2.0, True)
        value_21 = local_t2p_l508_c00033ee7a_5
        value_22 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_21, 3.0, True)
        value_23 = unit_ca6ee9c8fcbb.fn____npm_cache_packages_e149b34141797f1bdf_44a2b9b441(state, value_7, value_8, value_10, value_12, value_14, value_16, value_18, value_20, value_22, True)
        return value_23
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_9eada91eab = False
def fn____npm_cache_packages_e149b34141797f1bdf_9eada91eab(state, local_t2p_l588_bc059e6636_0, local_t2p_l589_4a5b73129b_1, local_t2p_l590_c8a82b8591_2, _by_value=False) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_9eada91eab"
    if not _by_value:
        local_t2p_l588_bc059e6636_0 = local_t2p_l588_bc059e6636_0._value if not local_t2p_l588_bc059e6636_0._state else local_t2p_l588_bc059e6636_0.get()
        local_t2p_l589_4a5b73129b_1 = local_t2p_l589_4a5b73129b_1._value if not local_t2p_l589_4a5b73129b_1._state else local_t2p_l589_4a5b73129b_1.get()
        local_t2p_l590_c8a82b8591_2 = local_t2p_l590_c8a82b8591_2._value if not local_t2p_l590_c8a82b8591_2._state else local_t2p_l590_c8a82b8591_2.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_9eada91eab, unit_2bd129bcdd53, unit_a28d0c353178
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_9eada91eab:
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_e as unit_2bd129bcdd53
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_9eada91eab = True
    try:
        value_4 = local_t2p_l590_c8a82b8591_2
        value_5 = local_t2p_l590_c8a82b8591_2
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_5, "@t2:async:6641:6646:parameterInput", True)
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_4, value_6, True)
        value_8 = local_t2p_l590_c8a82b8591_2
        value_9 = local_t2p_l588_bc059e6636_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l589_4a5b73129b_1
        value_12 = _Cell(value_11)
        def value_13(capture0, capture1):
            def invoke(argument2):
                return unit_2bd129bcdd53.fn____npm_cache_packages_e149b34141797f1bdf_caa7881fc0(state, capture0, capture1, _Cell(argument2))
            def clone():
                value_14 = capture0._value if not capture0._state else capture0.get()
                value_15 = _Cell(value_14)
                value_16 = capture1._value if not capture1._state else capture1.get()
                value_17 = _Cell(value_16)
                return value_13(value_15, value_17)
            return _Function(unit_2bd129bcdd53.fn____npm_cache_packages_e149b34141797f1bdf_caa7881fc0, invoke, clone, state._function_code(unit_2bd129bcdd53.fn____npm_cache_packages_e149b34141797f1bdf_caa7881fc0), (state, capture0, capture1,))
        value_18 = value_13(value_10, value_12)
        value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_8, value_18, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_8e2565e66c = False
def fn____npm_cache_packages_e149b34141797f1bdf_8e2565e66c(state, local_t2p_l603_659002e41b_0, local_t2p_l604_5c73495b6a_1, local_t2p_l605_f3210bc4db_2, local_t2p_l606_548bfca67e_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_8e2565e66c"
    if not _by_value:
        local_t2p_l606_548bfca67e_3 = local_t2p_l606_548bfca67e_3._value if not local_t2p_l606_548bfca67e_3._state else local_t2p_l606_548bfca67e_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_8e2565e66c, unit_64e3f6c26f55, unit_978244ecfe9e, unit_a28d0c353178, unit_ac73ed8aef22, unit_b46ff0af19d6, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_8e2565e66c:
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_d as unit_64e3f6c26f55
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_npm_zod.units.v4.core import parse_3bee6becd9 as unit_b46ff0af19d6
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_8e2565e66c = True
    try:
        value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "parseAsync", False, True)
        local_t2p_l607_d1388aeabe_5 = value_5
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "fn", False, True)
        local_t2p_l608_0813a5c274_7 = value_7
        value_9 = local_t2p_l607_d1388aeabe_5
        value_10 = state.global____npm_cache_packages_e149b34141797f1bdf_9d485db76c
        value_10 = value_10._value if not value_10._state else value_10.get()
        value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_10, "_parseAsync", True)
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_13 = local_t2p_l606_548bfca67e_3
        value_14 = _Cell(value_13)
        value_15 = _Vector([value_14], 1)
        local_t2p_l609_8eb6f84026_15 = _Cell(value_15)
        value_17 = local_t2p_l609_8eb6f84026_15
        value_18 = value_17
        value_19 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_11, value_12, value_18, "_parseAsync", True, True)
        value_20 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_9, value_19, True)
        value_21 = local_t2p_l608_0813a5c274_7
        value_22 = local_t2p_l607_d1388aeabe_5
        value_23 = _Cell(value_22)
        value_24 = local_t2p_l608_0813a5c274_7
        value_25 = _Cell(value_24)
        def value_26(capture0, capture1):
            def invoke(argument2, argument3):
                return unit_64e3f6c26f55.fn____npm_cache_packages_e149b34141797f1bdf_00cb27949a(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
            def clone():
                value_27 = capture0._value if not capture0._state else capture0.get()
                value_28 = _Cell(value_27)
                value_29 = capture1._value if not capture1._state else capture1.get()
                value_30 = _Cell(value_29)
                return value_26(value_28, value_30)
            return _Function(unit_64e3f6c26f55.fn____npm_cache_packages_e149b34141797f1bdf_00cb27949a, invoke, clone, state._function_code(unit_64e3f6c26f55.fn____npm_cache_packages_e149b34141797f1bdf_00cb27949a), (state, capture0, capture1,))
        value_31 = value_26(value_23, value_25)
        value_32 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsAsyncFunction_72852____aaff5219f2(state, "fn", 4.0, value_31, True)
        value_33 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_21, value_32, True)
        value_34 = local_t2p_l608_0813a5c274_7
        value_35 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_34, True)
        return value_35
        value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_36
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_cc28053f0e = False
def fn____npm_cache_packages_e149b34141797f1bdf_cc28053f0e(state, local_t2p_l721_7cc20d5e03_0, local_t2p_l722_eadf510c11_1, _by_value=False) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_cc28053f0e"
    if not _by_value:
        local_t2p_l722_eadf510c11_1 = local_t2p_l722_eadf510c11_1._value if not local_t2p_l722_eadf510c11_1._state else local_t2p_l722_eadf510c11_1.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_cc28053f0e, unit_a28d0c353178
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_cc28053f0e:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_cc28053f0e = True
    try:
        value_3 = local_t2p_l722_eadf510c11_1
        value_4 = local_t2p_l722_eadf510c11_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_3, value_5, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_641576b4bb = False
def fn____npm_cache_packages_e149b34141797f1bdf_641576b4bb(state, local_t2p_l723_b1605f31d7_0, local_t2p_l724_f6c3da6884_1, _by_value=False) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_641576b4bb"
    if not _by_value:
        local_t2p_l723_b1605f31d7_0 = local_t2p_l723_b1605f31d7_0._value if not local_t2p_l723_b1605f31d7_0._state else local_t2p_l723_b1605f31d7_0.get()
        local_t2p_l724_f6c3da6884_1 = local_t2p_l724_f6c3da6884_1._value if not local_t2p_l724_f6c3da6884_1._state else local_t2p_l724_f6c3da6884_1.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_641576b4bb, unit_978244ecfe9e, unit_a28d0c353178, unit_b46ff0af19d6, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_641576b4bb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_npm_zod.units.v4.core import parse_3bee6becd9 as unit_b46ff0af19d6
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_641576b4bb = True
    try:
        value_3 = local_t2p_l724_f6c3da6884_1
        value_4 = state.global____npm_cache_packages_e149b34141797f1bdf_8afb393646
        value_4 = value_4._value if not value_4._state else value_4.get()
        value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_4, "_safeParseAsync", True)
        value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_7 = local_t2p_l723_b1605f31d7_0
        value_8 = _Cell(value_7)
        value_9 = _Vector([value_8], 1)
        local_t2p_l725_4c74794d5e_9 = _Cell(value_9)
        value_11 = local_t2p_l725_4c74794d5e_9
        value_12 = value_11
        value_13 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_5, value_6, value_12, "_safeParseAsync", True, True)
        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_15 = local_t2p_l724_f6c3da6884_1
        value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_15, "schema_7792", True)
        value_17 = _Cell(value_16)
        value_18 = local_t2p_l724_f6c3da6884_1
        value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_18, "value_7800", True)
        value_20 = _Cell(value_19)
        value_21 = local_t2p_l724_f6c3da6884_1
        value_22 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_21, "ctx_7828", True)
        value_23 = _Cell(value_22)
        value_24 = _Vector([value_17, value_20, value_23], 3)
        local_t2p_l726_e7c44aaf9c_24 = _Cell(value_24)
        value_26 = local_t2p_l726_e7c44aaf9c_24
        value_27 = value_26
        value_28 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_13, value_14, value_27, "_safeParseAsync(...)", True, True)
        value_29 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_28, True)
        value_30 = local_t2p_l724_f6c3da6884_1
        value_31 = local_t2p_l723_b1605f31d7_0
        value_32 = _Cell(value_31)
        def value_33(capture0):
            def invoke(argument1):
                return fn____npm_cache_packages_e149b34141797f1bdf_cc28053f0e(state, capture0, _Cell(argument1))
            def clone():
                value_34 = capture0._value if not capture0._state else capture0.get()
                value_35 = _storage._copy_e18b50ad06c684(value_34, True)
                value_36 = _Cell(value_35)
                return value_33(value_36)
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_cc28053f0e, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_cc28053f0e), (state, capture0,))
        value_37 = value_33(value_32)
        value_38 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_30, value_37, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_cf33001984 = False
def fn____npm_cache_packages_e149b34141797f1bdf_cf33001984(state, local_t2p_l768_78a200b398_0, local_t2p_l769_9461ad846f_1, _by_value=False) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_cf33001984"
    if not _by_value:
        local_t2p_l768_78a200b398_0 = local_t2p_l768_78a200b398_0._value if not local_t2p_l768_78a200b398_0._state else local_t2p_l768_78a200b398_0.get()
        local_t2p_l769_9461ad846f_1 = local_t2p_l769_9461ad846f_1._value if not local_t2p_l769_9461ad846f_1._state else local_t2p_l769_9461ad846f_1.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_cf33001984, unit_64e3f6c26f55, unit_a28d0c353178
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_cf33001984:
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_d as unit_64e3f6c26f55
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_cf33001984 = True
    try:
        value_3 = local_t2p_l769_9461ad846f_1
        value_4 = local_t2p_l768_78a200b398_0
        value_5 = _Cell(value_4)
        def value_6(capture0):
            def invoke(argument1):
                return unit_64e3f6c26f55.fn____npm_cache_packages_e149b34141797f1bdf_5faed9f062(state, capture0, _Cell(argument1))
            def clone():
                value_7 = capture0._value if not capture0._state else capture0.get()
                value_8 = _storage._copy_e18b50ad06c684(value_7, True)
                value_9 = _Cell(value_8)
                return value_6(value_9)
            return _Function(unit_64e3f6c26f55.fn____npm_cache_packages_e149b34141797f1bdf_5faed9f062, invoke, clone, state._function_code(unit_64e3f6c26f55.fn____npm_cache_packages_e149b34141797f1bdf_5faed9f062), (state, capture0,))
        value_10 = value_6(value_5)
        value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_3, value_10, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_ebd2dd07c2 = False
def fn____npm_cache_packages_e149b34141797f1bdf_ebd2dd07c2(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ebd2dd07c2"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ebd2dd07c2, unit_b46ff0af19d6
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ebd2dd07c2:
        from pcc_npm_zod.units.v4.core import parse_3bee6becd9 as unit_b46ff0af19d6
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ebd2dd07c2 = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_22301cfe34
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_156db78e7f = False
def fn____npm_cache_packages_e149b34141797f1bdf_156db78e7f(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_156db78e7f"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_156db78e7f, unit_b46ff0af19d6
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_156db78e7f:
        from pcc_npm_zod.units.v4.core import parse_3bee6becd9 as unit_b46ff0af19d6
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_156db78e7f = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_0c9600ad86
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_2a4bcbfed7 = False
def fn____npm_cache_packages_e149b34141797f1bdf_2a4bcbfed7(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_2a4bcbfed7"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_2a4bcbfed7, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_2a4bcbfed7:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_2a4bcbfed7 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "_encode", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_73979697f7 = False
def fn____npm_cache_packages_e149b34141797f1bdf_73979697f7(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_73979697f7"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_73979697f7, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_73979697f7:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_73979697f7 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "safeDecodeAsync", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value
