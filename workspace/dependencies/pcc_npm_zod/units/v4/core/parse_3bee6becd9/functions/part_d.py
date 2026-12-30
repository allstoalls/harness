# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_fbd246a630 = False
def fn____npm_cache_packages_e149b34141797f1bdf_fbd246a630(state, local_t2p_l211_804722c2e7_0, local_t2p_l212_c44a312e45_1, local_t2p_l213_82c75efeee_2, _by_value=False) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_fbd246a630"
    if not _by_value:
        local_t2p_l211_804722c2e7_0 = local_t2p_l211_804722c2e7_0._value if not local_t2p_l211_804722c2e7_0._state else local_t2p_l211_804722c2e7_0.get()
        local_t2p_l212_c44a312e45_1 = local_t2p_l212_c44a312e45_1._value if not local_t2p_l212_c44a312e45_1._state else local_t2p_l212_c44a312e45_1.get()
        local_t2p_l213_82c75efeee_2 = local_t2p_l213_82c75efeee_2._value if not local_t2p_l213_82c75efeee_2._state else local_t2p_l213_82c75efeee_2.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_fbd246a630, unit_16dadfa55a66, unit_9cf40e83cb9a, unit_a28d0c353178, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_fbd246a630:
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_f as unit_16dadfa55a66
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_fbd246a630 = True
    try:
        value_4 = local_t2p_l213_82c75efeee_2
        value_5 = local_t2p_l213_82c75efeee_2
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_5, "result_1191", True)
        value_7 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Promise", True, True)
        value_8 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsInstanceOf_100757____430576beaf(state, value_6, value_7, True)
        value_9 = value_8
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_9,))
        value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_4, value_10, True)
        value_12 = local_t2p_l213_82c75efeee_2
        value_13 = local_t2p_l211_804722c2e7_0
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l212_c44a312e45_1
        value_16 = _Cell(value_15)
        def value_17(capture0, capture1):
            def invoke(argument2):
                return unit_16dadfa55a66.fn____npm_cache_packages_e149b34141797f1bdf_96dd99a88c(state, capture0, capture1, _Cell(argument2))
            def clone():
                value_18 = capture0._value if not capture0._state else capture0.get()
                value_19 = _storage._copy_e18b50ad06c684(value_18, True)
                value_20 = _Cell(value_19)
                value_21 = capture1._value if not capture1._state else capture1.get()
                value_22 = _Cell(value_21)
                return value_17(value_20, value_22)
            return _Function(unit_16dadfa55a66.fn____npm_cache_packages_e149b34141797f1bdf_96dd99a88c, invoke, clone, state._function_code(unit_16dadfa55a66.fn____npm_cache_packages_e149b34141797f1bdf_96dd99a88c), (state, capture0, capture1,))
        value_23 = value_17(value_14, value_16)
        value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_12, value_23, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_4243a05718 = False
def fn____npm_cache_packages_e149b34141797f1bdf_4243a05718(state, local_t2p_l261_2cf8e99793_0, local_t2p_l262_1a84a42345_1, local_t2p_l263_8a9df07565_2, local_t2p_l264_f5e4a8caf5_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_4243a05718"
    if not _by_value:
        local_t2p_l261_2cf8e99793_0 = local_t2p_l261_2cf8e99793_0._value if not local_t2p_l261_2cf8e99793_0._state else local_t2p_l261_2cf8e99793_0.get()
        local_t2p_l262_1a84a42345_1 = local_t2p_l262_1a84a42345_1._value if not local_t2p_l262_1a84a42345_1._state else local_t2p_l262_1a84a42345_1.get()
        local_t2p_l263_8a9df07565_2 = local_t2p_l263_8a9df07565_2._value if not local_t2p_l263_8a9df07565_2._state else local_t2p_l263_8a9df07565_2.get()
        local_t2p_l264_f5e4a8caf5_3 = local_t2p_l264_f5e4a8caf5_3._value if not local_t2p_l264_f5e4a8caf5_3._state else local_t2p_l264_f5e4a8caf5_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_4243a05718, unit_51fda80c043a, unit_a28d0c353178, unit_dbbe94e869d8
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_4243a05718:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_6 as unit_dbbe94e869d8
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_4243a05718 = True
    try:
        value_5 = local_t2p_l263_8a9df07565_2
        value_6 = local_t2p_l264_f5e4a8caf5_3
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCreateCall_4046___db38678a25(state, value_5, value_6, True)
        local_t2p_l265_b22032509d_7 = value_7
        value_9 = None
        try:
            try:
                value_11 = local_t2p_l265_b22032509d_7
                value_12 = local_t2p_l264_f5e4a8caf5_3
                value_13 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_12, 0.0, True)
                value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, value_11, "@t2:async:1074:1080:parameterInput", value_13, True)
                value_15 = local_t2p_l265_b22032509d_7
                value_16 = local_t2p_l264_f5e4a8caf5_3
                value_17 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_16, 1.0, True)
                value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, value_15, "@t2:async:1082:1087:parameterInput", value_17, True)
                value_19 = local_t2p_l265_b22032509d_7
                value_20 = local_t2p_l264_f5e4a8caf5_3
                value_21 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_20, 2.0, True)
                value_22 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, value_19, "@t2:async:1089:1093:parameterInput", value_21, True)
                value_23 = local_t2p_l265_b22032509d_7
                value_24 = local_t2p_l264_f5e4a8caf5_3
                value_25 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_24, 3.0, True)
                value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, value_23, "@t2:async:1095:1101:parameterInput", value_25, True)
                value_27 = local_t2p_l265_b22032509d_7
                value_28 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_27, "schema_1074", "schema", True, True)
                value_29 = local_t2p_l265_b22032509d_7
                value_30 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_29, "value_1082", "value", True, True)
                value_31 = local_t2p_l265_b22032509d_7
                value_32 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_31, "_ctx_1089", "_ctx", True, True)
                value_33 = local_t2p_l265_b22032509d_7
                value_34 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_33, "params_1095", "params", True, True)
                value_35 = local_t2p_l265_b22032509d_7
                value_36 = local_t2p_l261_2cf8e99793_0
                value_37 = _Cell(value_36)
                value_38 = local_t2p_l262_1a84a42345_1
                value_39 = _Cell(value_38)
                def value_40(capture0, capture1):
                    def invoke(argument2):
                        return unit_dbbe94e869d8.fn____npm_cache_packages_e149b34141797f1bdf_5424d2e1f6(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_41 = capture0._value if not capture0._state else capture0.get()
                        value_42 = _storage._copy_e18b50ad06c684(value_41, True)
                        value_43 = _Cell(value_42)
                        value_44 = capture1._value if not capture1._state else capture1.get()
                        value_45 = _Cell(value_44)
                        return value_40(value_43, value_45)
                    return _Function(unit_dbbe94e869d8.fn____npm_cache_packages_e149b34141797f1bdf_5424d2e1f6, invoke, clone, state._function_code(unit_dbbe94e869d8.fn____npm_cache_packages_e149b34141797f1bdf_5424d2e1f6), (state, capture0, capture1,))
                value_46 = value_40(value_37, value_39)
                value_47 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncStart_22679____71b9adcd91(state, value_35, value_46, True)
                raise _Return(value_47)
            except _Thrown as value_10:
                if value_10.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l266_fee92970db_47 = _Cell(value_10.value)
                    value_49 = local_t2p_l265_b22032509d_7
                    value_50 = local_t2p_l266_fee92970db_47._value if not local_t2p_l266_fee92970db_47._state else local_t2p_l266_fee92970db_47.get()
                    value_51 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67(state, value_49, value_50, True)
                    value_52 = local_t2p_l265_b22032509d_7
                    value_53 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncResult_8779____c593356314(state, value_52, True)
                    raise _Return(value_53)
                else:
                    raise
        except BaseException as value_10:
            value_9 = value_10
        if not isinstance(value_9, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_9):
                    pass
            except BaseException as value_10:
                value_9 = value_10
        if value_9 is not None:
            raise value_9
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_a238a83ae5 = False
def fn____npm_cache_packages_e149b34141797f1bdf_a238a83ae5(state, local_t2p_l267_652bd99482_0, local_t2p_l268_7121389634_1, local_t2p_l269_2fffba3d24_2, local_t2p_l270_e75ef8568a_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_a238a83ae5"
    if not _by_value:
        local_t2p_l270_e75ef8568a_3 = local_t2p_l270_e75ef8568a_3._value if not local_t2p_l270_e75ef8568a_3._state else local_t2p_l270_e75ef8568a_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_a238a83ae5, unit_a28d0c353178, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_a238a83ae5:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_a238a83ae5 = True
    try:
        value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "fn", False, True)
        local_t2p_l271_bf8de92c10_5 = value_5
        value_7 = local_t2p_l271_bf8de92c10_5
        value_8 = local_t2p_l270_e75ef8568a_3
        value_9 = _Cell(value_8)
        value_10 = local_t2p_l271_bf8de92c10_5
        value_11 = _Cell(value_10)
        def value_12(capture0, capture1):
            def invoke(argument2, argument3):
                return fn____npm_cache_packages_e149b34141797f1bdf_4243a05718(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
            def clone():
                value_13 = capture0._value if not capture0._state else capture0.get()
                value_14 = _storage._copy_e18b50ad06c684(value_13, True)
                value_15 = _Cell(value_14)
                value_16 = capture1._value if not capture1._state else capture1.get()
                value_17 = _Cell(value_16)
                return value_12(value_15, value_17)
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_4243a05718, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_4243a05718), (state, capture0, capture1,))
        value_18 = value_12(value_9, value_11)
        value_19 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsAsyncFunction_72852____aaff5219f2(state, "fn", 4.0, value_18, True)
        value_20 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_7, value_19, True)
        value_21 = local_t2p_l271_bf8de92c10_5
        value_22 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_21, True)
        return value_22
        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_23
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_83749890e3 = False
def fn____npm_cache_packages_e149b34141797f1bdf_83749890e3(state, local_t2p_l402_f15f260e94_0, local_t2p_l403_6b35d8057f_1, _by_value=False) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_83749890e3"
    if not _by_value:
        local_t2p_l402_f15f260e94_0 = local_t2p_l402_f15f260e94_0._value if not local_t2p_l402_f15f260e94_0._state else local_t2p_l402_f15f260e94_0.get()
        local_t2p_l403_6b35d8057f_1 = local_t2p_l403_6b35d8057f_1._value if not local_t2p_l403_6b35d8057f_1._state else local_t2p_l403_6b35d8057f_1.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_83749890e3, unit_0260a531f05d, unit_a28d0c353178
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_83749890e3:
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_9 as unit_0260a531f05d
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_83749890e3 = True
    try:
        value_3 = local_t2p_l403_6b35d8057f_1
        value_4 = local_t2p_l403_6b35d8057f_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_3, "ctx_3372", value_5, True)
        value_7 = local_t2p_l403_6b35d8057f_1
        value_8 = local_t2p_l402_f15f260e94_0
        value_9 = _Cell(value_8)
        def value_10(capture0):
            def invoke(argument1):
                return unit_0260a531f05d.fn____npm_cache_packages_e149b34141797f1bdf_761f169fd7(state, capture0, _Cell(argument1))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _storage._copy_e18b50ad06c684(value_11, True)
                value_13 = _Cell(value_12)
                return value_10(value_13)
            return _Function(unit_0260a531f05d.fn____npm_cache_packages_e149b34141797f1bdf_761f169fd7, invoke, clone, state._function_code(unit_0260a531f05d.fn____npm_cache_packages_e149b34141797f1bdf_761f169fd7), (state, capture0,))
        value_14 = value_10(value_9)
        value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_14, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_251dea5493 = False
def fn____npm_cache_packages_e149b34141797f1bdf_251dea5493(state, local_t2p_l416_80449e707c_0, local_t2p_l417_d86c330bbb_1, _by_value=False) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_251dea5493"
    if not _by_value:
        local_t2p_l416_80449e707c_0 = local_t2p_l416_80449e707c_0._value if not local_t2p_l416_80449e707c_0._state else local_t2p_l416_80449e707c_0.get()
        local_t2p_l417_d86c330bbb_1 = local_t2p_l417_d86c330bbb_1._value if not local_t2p_l417_d86c330bbb_1._state else local_t2p_l417_d86c330bbb_1.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_251dea5493, unit_9d4e3b4a2f2b, unit_a28d0c353178
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_251dea5493:
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_8 as unit_9d4e3b4a2f2b
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_251dea5493 = True
    try:
        value_3 = local_t2p_l417_d86c330bbb_1
        value_4 = local_t2p_l417_d86c330bbb_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_4, "@t2:async:3344:3349:parameterInput", True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_5, True)
        value_7 = local_t2p_l417_d86c330bbb_1
        value_8 = local_t2p_l416_80449e707c_0
        value_9 = _Cell(value_8)
        def value_10(capture0):
            def invoke(argument1):
                return unit_9d4e3b4a2f2b.fn____npm_cache_packages_e149b34141797f1bdf_74781b5bf1(state, capture0, _Cell(argument1))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _storage._copy_e18b50ad06c684(value_11, True)
                value_13 = _Cell(value_12)
                return value_10(value_13)
            return _Function(unit_9d4e3b4a2f2b.fn____npm_cache_packages_e149b34141797f1bdf_74781b5bf1, invoke, clone, state._function_code(unit_9d4e3b4a2f2b.fn____npm_cache_packages_e149b34141797f1bdf_74781b5bf1), (state, capture0,))
        value_14 = value_10(value_9)
        value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_14, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d2ba36f295 = False
def fn____npm_cache_packages_e149b34141797f1bdf_d2ba36f295(state, local_t2p_l418_86f5d81ddc_0, local_t2p_l419_2e543eb58d_1, _by_value=False) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d2ba36f295"
    if not _by_value:
        local_t2p_l418_86f5d81ddc_0 = local_t2p_l418_86f5d81ddc_0._value if not local_t2p_l418_86f5d81ddc_0._state else local_t2p_l418_86f5d81ddc_0.get()
        local_t2p_l419_2e543eb58d_1 = local_t2p_l419_2e543eb58d_1._value if not local_t2p_l419_2e543eb58d_1._state else local_t2p_l419_2e543eb58d_1.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d2ba36f295, unit_a28d0c353178
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d2ba36f295:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d2ba36f295 = True
    try:
        value_3 = local_t2p_l419_2e543eb58d_1
        value_4 = local_t2p_l419_2e543eb58d_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_3, "schema_3336", value_5, True)
        value_7 = local_t2p_l419_2e543eb58d_1
        value_8 = local_t2p_l418_86f5d81ddc_0
        value_9 = _Cell(value_8)
        def value_10(capture0):
            def invoke(argument1):
                return fn____npm_cache_packages_e149b34141797f1bdf_251dea5493(state, capture0, _Cell(argument1))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _storage._copy_e18b50ad06c684(value_11, True)
                value_13 = _Cell(value_12)
                return value_10(value_13)
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_251dea5493, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_251dea5493), (state, capture0,))
        value_14 = value_10(value_9)
        value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_14, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_02b9eb6d50 = False
def fn____npm_cache_packages_e149b34141797f1bdf_02b9eb6d50(state, local_t2p_l453_89415d9cf4_0, _by_value=False) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_02b9eb6d50"
    if not _by_value:
        local_t2p_l453_89415d9cf4_0 = local_t2p_l453_89415d9cf4_0._value if not local_t2p_l453_89415d9cf4_0._state else local_t2p_l453_89415d9cf4_0.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_02b9eb6d50, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_02b9eb6d50:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_02b9eb6d50 = True
    try:
        value_2 = local_t2p_l453_89415d9cf4_0
        value_3 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_2, value_3, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_e34b39db85 = False
def fn____npm_cache_packages_e149b34141797f1bdf_e34b39db85(state, local_t2p_l544_4bfd037262_0, local_t2p_l545_923cc8f8e1_1, local_t2p_l546_a6850d7b55_2, local_t2p_l547_9596fa1b52_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e34b39db85"
    if not _by_value:
        local_t2p_l544_4bfd037262_0 = local_t2p_l544_4bfd037262_0._value if not local_t2p_l544_4bfd037262_0._state else local_t2p_l544_4bfd037262_0.get()
        local_t2p_l545_923cc8f8e1_1 = local_t2p_l545_923cc8f8e1_1._value if not local_t2p_l545_923cc8f8e1_1._state else local_t2p_l545_923cc8f8e1_1.get()
        local_t2p_l547_9596fa1b52_3 = local_t2p_l547_9596fa1b52_3._value if not local_t2p_l547_9596fa1b52_3._state else local_t2p_l547_9596fa1b52_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e34b39db85, unit_51fda80c043a, unit_5c9e608c7107
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e34b39db85:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_5 as unit_5c9e608c7107
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e34b39db85 = True
    try:
        value_5 = local_t2p_l547_9596fa1b52_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l544_4bfd037262_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l545_923cc8f8e1_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l547_9596fa1b52_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_5c9e608c7107.fn____npm_cache_packages_e149b34141797f1bdf_45081ebca1(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_00cb27949a = False
def fn____npm_cache_packages_e149b34141797f1bdf_00cb27949a(state, local_t2p_l597_1c17ea01e4_0, local_t2p_l598_9c43c683aa_1, local_t2p_l599_5709d435a3_2, local_t2p_l600_fe6a3b0fe8_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_00cb27949a"
    if not _by_value:
        local_t2p_l597_1c17ea01e4_0 = local_t2p_l597_1c17ea01e4_0._value if not local_t2p_l597_1c17ea01e4_0._state else local_t2p_l597_1c17ea01e4_0.get()
        local_t2p_l598_9c43c683aa_1 = local_t2p_l598_9c43c683aa_1._value if not local_t2p_l598_9c43c683aa_1._state else local_t2p_l598_9c43c683aa_1.get()
        local_t2p_l599_5709d435a3_2 = local_t2p_l599_5709d435a3_2._value if not local_t2p_l599_5709d435a3_2._state else local_t2p_l599_5709d435a3_2.get()
        local_t2p_l600_fe6a3b0fe8_3 = local_t2p_l600_fe6a3b0fe8_3._value if not local_t2p_l600_fe6a3b0fe8_3._state else local_t2p_l600_fe6a3b0fe8_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_00cb27949a, unit_51fda80c043a, unit_89ba89eaf5d5, unit_a28d0c353178
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_00cb27949a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_7 as unit_89ba89eaf5d5
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_00cb27949a = True
    try:
        value_5 = local_t2p_l599_5709d435a3_2
        value_6 = local_t2p_l600_fe6a3b0fe8_3
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCreateCall_4046___db38678a25(state, value_5, value_6, True)
        local_t2p_l601_17bd24895f_7 = value_7
        value_9 = None
        try:
            try:
                value_11 = local_t2p_l601_17bd24895f_7
                value_12 = local_t2p_l600_fe6a3b0fe8_3
                value_13 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_12, 0.0, True)
                value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, value_11, "@t2:async:6633:6639:parameterInput", value_13, True)
                value_15 = local_t2p_l601_17bd24895f_7
                value_16 = local_t2p_l600_fe6a3b0fe8_3
                value_17 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_16, 1.0, True)
                value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, value_15, "@t2:async:6641:6646:parameterInput", value_17, True)
                value_19 = local_t2p_l601_17bd24895f_7
                value_20 = local_t2p_l600_fe6a3b0fe8_3
                value_21 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_20, 2.0, True)
                value_22 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, value_19, "@t2:async:6648:6652:parameterInput", value_21, True)
                value_23 = local_t2p_l601_17bd24895f_7
                value_24 = local_t2p_l600_fe6a3b0fe8_3
                value_25 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_24, 3.0, True)
                value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, value_23, "@t2:async:6654:6661:parameterInput", value_25, True)
                value_27 = local_t2p_l601_17bd24895f_7
                value_28 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_27, "schema_6633", "schema", True, True)
                value_29 = local_t2p_l601_17bd24895f_7
                value_30 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_29, "value_6641", "value", True, True)
                value_31 = local_t2p_l601_17bd24895f_7
                value_32 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_31, "_ctx_6648", "_ctx", True, True)
                value_33 = local_t2p_l601_17bd24895f_7
                value_34 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_33, "_params_6654", "_params", True, True)
                value_35 = local_t2p_l601_17bd24895f_7
                value_36 = local_t2p_l597_1c17ea01e4_0
                value_37 = _Cell(value_36)
                value_38 = local_t2p_l598_9c43c683aa_1
                value_39 = _Cell(value_38)
                def value_40(capture0, capture1):
                    def invoke(argument2):
                        return unit_89ba89eaf5d5.fn____npm_cache_packages_e149b34141797f1bdf_9d8b2edbdd(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_41 = capture0._value if not capture0._state else capture0.get()
                        value_42 = _Cell(value_41)
                        value_43 = capture1._value if not capture1._state else capture1.get()
                        value_44 = _Cell(value_43)
                        return value_40(value_42, value_44)
                    return _Function(unit_89ba89eaf5d5.fn____npm_cache_packages_e149b34141797f1bdf_9d8b2edbdd, invoke, clone, state._function_code(unit_89ba89eaf5d5.fn____npm_cache_packages_e149b34141797f1bdf_9d8b2edbdd), (state, capture0, capture1,))
                value_45 = value_40(value_37, value_39)
                value_46 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncStart_22679____71b9adcd91(state, value_35, value_45, True)
                raise _Return(value_46)
            except _Thrown as value_10:
                if value_10.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l602_35ad8f350d_46 = _Cell(value_10.value)
                    value_48 = local_t2p_l601_17bd24895f_7
                    value_49 = local_t2p_l602_35ad8f350d_46._value if not local_t2p_l602_35ad8f350d_46._state else local_t2p_l602_35ad8f350d_46.get()
                    value_50 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67(state, value_48, value_49, True)
                    value_51 = local_t2p_l601_17bd24895f_7
                    value_52 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncResult_8779____c593356314(state, value_51, True)
                    raise _Return(value_52)
                else:
                    raise
        except BaseException as value_10:
            value_9 = value_10
        if not isinstance(value_9, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_9):
                    pass
            except BaseException as value_10:
                value_9 = value_10
        if value_9 is not None:
            raise value_9
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_efd5eaed83 = False
def fn____npm_cache_packages_e149b34141797f1bdf_efd5eaed83(state, local_t2p_l649_05842a0753_0, local_t2p_l650_18d74559bc_1, local_t2p_l651_34cfb1359f_2, _by_value=False) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_efd5eaed83"
    if not _by_value:
        local_t2p_l649_05842a0753_0 = local_t2p_l649_05842a0753_0._value if not local_t2p_l649_05842a0753_0._state else local_t2p_l649_05842a0753_0.get()
        local_t2p_l650_18d74559bc_1 = local_t2p_l650_18d74559bc_1._value if not local_t2p_l650_18d74559bc_1._state else local_t2p_l650_18d74559bc_1.get()
        local_t2p_l651_34cfb1359f_2 = local_t2p_l651_34cfb1359f_2._value if not local_t2p_l651_34cfb1359f_2._state else local_t2p_l651_34cfb1359f_2.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_efd5eaed83, unit_0260a531f05d, unit_a28d0c353178
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_efd5eaed83:
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_9 as unit_0260a531f05d
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_efd5eaed83 = True
    try:
        value_4 = local_t2p_l651_34cfb1359f_2
        value_5 = local_t2p_l651_34cfb1359f_2
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_5, True)
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_4, "schema_7050", value_6, True)
        value_8 = local_t2p_l651_34cfb1359f_2
        value_9 = local_t2p_l649_05842a0753_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l650_18d74559bc_1
        value_12 = _Cell(value_11)
        def value_13(capture0, capture1):
            def invoke(argument2):
                return unit_0260a531f05d.fn____npm_cache_packages_e149b34141797f1bdf_b55c809051(state, capture0, capture1, _Cell(argument2))
            def clone():
                value_14 = capture0._value if not capture0._state else capture0.get()
                value_15 = _Cell(value_14)
                value_16 = capture1._value if not capture1._state else capture1.get()
                value_17 = _Cell(value_16)
                return value_13(value_15, value_17)
            return _Function(unit_0260a531f05d.fn____npm_cache_packages_e149b34141797f1bdf_b55c809051, invoke, clone, state._function_code(unit_0260a531f05d.fn____npm_cache_packages_e149b34141797f1bdf_b55c809051), (state, capture0, capture1,))
        value_18 = value_13(value_10, value_12)
        value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_8, value_18, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_02155275df = False
def fn____npm_cache_packages_e149b34141797f1bdf_02155275df(state, local_t2p_l689_b1b645e8d3_0, local_t2p_l690_e5fb00f723_1, local_t2p_l691_23161ab220_2, local_t2p_l692_134db50d7d_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_02155275df"
    if not _by_value:
        local_t2p_l692_134db50d7d_3 = local_t2p_l692_134db50d7d_3._value if not local_t2p_l692_134db50d7d_3._state else local_t2p_l692_134db50d7d_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_02155275df, unit_ac2a4879f67a, unit_ca6ee9c8fcbb
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_02155275df:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_c as unit_ca6ee9c8fcbb
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_02155275df = True
    try:
        value_5 = local_t2p_l692_134db50d7d_3
        value_6 = _Cell(value_5)
        def value_7(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return unit_ca6ee9c8fcbb.fn____npm_cache_packages_e149b34141797f1bdf_c8004dcb73(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_8 = capture0._value if not capture0._state else capture0.get()
                value_9 = _storage._copy_e18b50ad06c684(value_8, True)
                value_10 = _Cell(value_9)
                return value_7(value_10)
            return _Function(unit_ca6ee9c8fcbb.fn____npm_cache_packages_e149b34141797f1bdf_c8004dcb73, invoke, clone, state._function_code(unit_ca6ee9c8fcbb.fn____npm_cache_packages_e149b34141797f1bdf_c8004dcb73), (state, capture0,))
        value_11 = value_7(value_6)
        value_12 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 3.0, "(schema, value, _ctx) => {\n    const ctx = _ctx ? { ..._ctx, direction: \"backward\" } : { direction: \"backward\" };\n    return _safeParse(_Err)(schema, value, ctx);\n}", False, True, value_11, True)
        return value_12
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_428bee25b0 = False
def fn____npm_cache_packages_e149b34141797f1bdf_428bee25b0(state, local_t2p_l719_923b901014_0, local_t2p_l720_5eb1284116_1, _by_value=False) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_428bee25b0"
    if not _by_value:
        local_t2p_l720_5eb1284116_1 = local_t2p_l720_5eb1284116_1._value if not local_t2p_l720_5eb1284116_1._state else local_t2p_l720_5eb1284116_1.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_428bee25b0, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_428bee25b0:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_428bee25b0 = True
    try:
        value_3 = local_t2p_l720_5eb1284116_1
        value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_3, value_4, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_5faed9f062 = False
def fn____npm_cache_packages_e149b34141797f1bdf_5faed9f062(state, local_t2p_l764_cc48d4c60a_0, local_t2p_l765_375e29e749_1, _by_value=False) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_5faed9f062"
    if not _by_value:
        local_t2p_l764_cc48d4c60a_0 = local_t2p_l764_cc48d4c60a_0._value if not local_t2p_l764_cc48d4c60a_0._state else local_t2p_l764_cc48d4c60a_0.get()
        local_t2p_l765_375e29e749_1 = local_t2p_l765_375e29e749_1._value if not local_t2p_l765_375e29e749_1._state else local_t2p_l765_375e29e749_1.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_5faed9f062, unit_89ba89eaf5d5, unit_978244ecfe9e, unit_a28d0c353178, unit_b46ff0af19d6, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_5faed9f062:
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_7 as unit_89ba89eaf5d5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_npm_zod.units.v4.core import parse_3bee6becd9 as unit_b46ff0af19d6
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_5faed9f062 = True
    try:
        value_3 = local_t2p_l765_375e29e749_1
        value_4 = state.global____npm_cache_packages_e149b34141797f1bdf_8afb393646
        value_4 = value_4._value if not value_4._state else value_4.get()
        value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_4, "_safeParseAsync", True)
        value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_7 = local_t2p_l764_cc48d4c60a_0
        value_8 = _Cell(value_7)
        value_9 = _Vector([value_8], 1)
        local_t2p_l766_b9767ceb6a_9 = _Cell(value_9)
        value_11 = local_t2p_l766_b9767ceb6a_9
        value_12 = value_11
        value_13 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_5, value_6, value_12, "_safeParseAsync", True, True)
        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_15 = local_t2p_l765_375e29e749_1
        value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_15, "schema_8097", True)
        value_17 = _Cell(value_16)
        value_18 = local_t2p_l765_375e29e749_1
        value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_18, "value_8105", True)
        value_20 = _Cell(value_19)
        value_21 = local_t2p_l765_375e29e749_1
        value_22 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_21, "_ctx_8112", True)
        value_23 = _Cell(value_22)
        value_24 = _Vector([value_17, value_20, value_23], 3)
        local_t2p_l767_4e0b331f2b_24 = _Cell(value_24)
        value_26 = local_t2p_l767_4e0b331f2b_24
        value_27 = value_26
        value_28 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_13, value_14, value_27, "_safeParseAsync(...)", True, True)
        value_29 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_28, True)
        value_30 = local_t2p_l765_375e29e749_1
        value_31 = local_t2p_l764_cc48d4c60a_0
        value_32 = _Cell(value_31)
        def value_33(capture0):
            def invoke(argument1):
                return unit_89ba89eaf5d5.fn____npm_cache_packages_e149b34141797f1bdf_ea705dfd0a(state, capture0, _Cell(argument1))
            def clone():
                value_34 = capture0._value if not capture0._state else capture0.get()
                value_35 = _storage._copy_e18b50ad06c684(value_34, True)
                value_36 = _Cell(value_35)
                return value_33(value_36)
            return _Function(unit_89ba89eaf5d5.fn____npm_cache_packages_e149b34141797f1bdf_ea705dfd0a, invoke, clone, state._function_code(unit_89ba89eaf5d5.fn____npm_cache_packages_e149b34141797f1bdf_ea705dfd0a), (state, capture0,))
        value_37 = value_33(value_32)
        value_38 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_30, value_37, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_97f472297e = False
def fn____npm_cache_packages_e149b34141797f1bdf_97f472297e(state, local_t2p_l780_fbfd6948bc_0, local_t2p_l781_c47e86511d_1, _by_value=False) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_97f472297e"
    if not _by_value:
        local_t2p_l780_fbfd6948bc_0 = local_t2p_l780_fbfd6948bc_0._value if not local_t2p_l780_fbfd6948bc_0._state else local_t2p_l780_fbfd6948bc_0.get()
        local_t2p_l781_c47e86511d_1 = local_t2p_l781_c47e86511d_1._value if not local_t2p_l781_c47e86511d_1._state else local_t2p_l781_c47e86511d_1.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_97f472297e, unit_9d4e3b4a2f2b, unit_a28d0c353178
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_97f472297e:
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_8 as unit_9d4e3b4a2f2b
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_97f472297e = True
    try:
        value_3 = local_t2p_l781_c47e86511d_1
        value_4 = local_t2p_l781_c47e86511d_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_4, "@t2:async:8097:8103:parameterInput", True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_5, True)
        value_7 = local_t2p_l781_c47e86511d_1
        value_8 = local_t2p_l780_fbfd6948bc_0
        value_9 = _Cell(value_8)
        def value_10(capture0):
            def invoke(argument1):
                return unit_9d4e3b4a2f2b.fn____npm_cache_packages_e149b34141797f1bdf_900b36f2fe(state, capture0, _Cell(argument1))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _storage._copy_e18b50ad06c684(value_11, True)
                value_13 = _Cell(value_12)
                return value_10(value_13)
            return _Function(unit_9d4e3b4a2f2b.fn____npm_cache_packages_e149b34141797f1bdf_900b36f2fe, invoke, clone, state._function_code(unit_9d4e3b4a2f2b.fn____npm_cache_packages_e149b34141797f1bdf_900b36f2fe), (state, capture0,))
        value_14 = value_10(value_9)
        value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_14, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_0c87f4d2c5 = False
def fn____npm_cache_packages_e149b34141797f1bdf_0c87f4d2c5(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_0c87f4d2c5"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_0c87f4d2c5, unit_b46ff0af19d6
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_0c87f4d2c5:
        from pcc_npm_zod.units.v4.core import parse_3bee6becd9 as unit_b46ff0af19d6
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_0c87f4d2c5 = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_a1fa2bbd0f
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_310251a2a5 = False
def fn____npm_cache_packages_e149b34141797f1bdf_310251a2a5(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_310251a2a5"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_310251a2a5, unit_b46ff0af19d6
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_310251a2a5:
        from pcc_npm_zod.units.v4.core import parse_3bee6becd9 as unit_b46ff0af19d6
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_310251a2a5 = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_4bcad29c9f
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_a781036453 = False
def fn____npm_cache_packages_e149b34141797f1bdf_a781036453(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_a781036453"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_a781036453, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_a781036453:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_a781036453 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "safeParseAsync", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_7fce1488d7 = False
def fn____npm_cache_packages_e149b34141797f1bdf_7fce1488d7(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_7fce1488d7"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_7fce1488d7, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_7fce1488d7:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_7fce1488d7 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "_decode", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_a16b72efb1 = False
def fn____npm_cache_packages_e149b34141797f1bdf_a16b72efb1(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_a16b72efb1"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_a16b72efb1, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_a16b72efb1:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_a16b72efb1 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "_decodeAsync", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_3827b041f7 = False
def fn____npm_cache_packages_e149b34141797f1bdf_3827b041f7(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_3827b041f7"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_3827b041f7, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_3827b041f7:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_3827b041f7 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "safeEncodeAsync", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value
