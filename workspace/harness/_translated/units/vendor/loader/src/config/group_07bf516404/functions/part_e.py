# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_loader_src_config_group_ts_t2p_mo_496e4221ae = False
def fn_vendor_loader_src_config_group_ts_t2p_mo_496e4221ae(state):
    "Generated function: fn_vendor_loader_src_config_group_ts_t2p_mo_496e4221ae"
    global _linked_fn_vendor_loader_src_config_group_ts_t2p_mo_496e4221ae, unit_201ee838ff6f, unit_4851991deb95, unit_5f1acd6a945c, unit_a08a743a62ea
    if not _linked_fn_vendor_loader_src_config_group_ts_t2p_mo_496e4221ae:
        from harness._translated.units.vendor.loader.src.config.group_07bf516404.functions import part_a as unit_201ee838ff6f
        from harness._translated.units.vendor.loader.src.config import group_07bf516404 as unit_4851991deb95
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.vendor.loader.src.config.group_07bf516404.functions import part_7 as unit_a08a743a62ea
        _linked_fn_vendor_loader_src_config_group_ts_t2p_mo_496e4221ae = True
    try:
        value_1 = state.global_vendor_loader_src_config_group_ts_t2p_mo_0841963b7c
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke():
                return unit_a08a743a62ea.fn_vendor_loader_src_config_group_ts_t2p_ex_11c0588c0c(state)
            def clone():
                return value_2()
            return _Function(unit_a08a743a62ea.fn_vendor_loader_src_config_group_ts_t2p_ex_11c0588c0c, invoke, clone, state._function_code(unit_a08a743a62ea.fn_vendor_loader_src_config_group_ts_t2p_ex_11c0588c0c), (state, ))
        value_3 = value_2()
        value_4 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, "EntryGroup", value_1, "EntryGroup_388", value_3, True)
        value_5 = _Cell(value_4)
        value_6 = state.global_vendor_loader_src_config_group_ts_t2p_mo_0841963b7c
        value_6 = value_6._value if not value_6._state else value_6.get()
        def value_7():
            def invoke():
                return unit_201ee838ff6f.fn_vendor_loader_src_config_group_ts_t2p_ex_f3ebc982ef(state)
            def clone():
                return value_7()
            return _Function(unit_201ee838ff6f.fn_vendor_loader_src_config_group_ts_t2p_ex_f3ebc982ef, invoke, clone, state._function_code(unit_201ee838ff6f.fn_vendor_loader_src_config_group_ts_t2p_ex_f3ebc982ef), (state, ))
        value_8 = value_7()
        value_9 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, "Group", value_6, "Group_4026", value_8, True)
        value_10 = _Cell(value_9)
        value_11 = _Vector([value_5, value_10], 2)
        local_t2p_l19_4c1a73dcb3_11 = _Cell(value_11)
        value_13 = local_t2p_l19_4c1a73dcb3_11
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_group_ts_t2p_as_a2fc7ac8bf = False
def fn_vendor_loader_src_config_group_ts_t2p_as_a2fc7ac8bf(state, local_t2p_l45_43479e4ff3_0, local_t2p_l46_1d7e83e9bb_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_group_ts_t2p_as_a2fc7ac8bf"
    if not _by_value:
        local_t2p_l45_43479e4ff3_0 = local_t2p_l45_43479e4ff3_0._value if not local_t2p_l45_43479e4ff3_0._state else local_t2p_l45_43479e4ff3_0.get()
        local_t2p_l46_1d7e83e9bb_1 = local_t2p_l46_1d7e83e9bb_1._value if not local_t2p_l46_1d7e83e9bb_1._state else local_t2p_l46_1d7e83e9bb_1.get()
    global _linked_fn_vendor_loader_src_config_group_ts_t2p_as_a2fc7ac8bf, unit_a28d0c353178, unit_eb8db7198736
    if not _linked_fn_vendor_loader_src_config_group_ts_t2p_as_a2fc7ac8bf:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.config.group_07bf516404.functions import part_d as unit_eb8db7198736
        _linked_fn_vendor_loader_src_config_group_ts_t2p_as_a2fc7ac8bf = True
    try:
        value_3 = local_t2p_l46_1d7e83e9bb_1
        value_4 = local_t2p_l46_1d7e83e9bb_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_3, "entry_1118", value_5, True)
        value_7 = local_t2p_l46_1d7e83e9bb_1
        value_8 = local_t2p_l45_43479e4ff3_0
        value_9 = _Cell(value_8)
        def value_10(capture0):
            def invoke(argument1):
                return unit_eb8db7198736.fn_vendor_loader_src_config_group_ts_t2p_as_fa26b3192e(state, capture0, _Cell(argument1))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _Cell(value_11)
                return value_10(value_12)
            return _Function(unit_eb8db7198736.fn_vendor_loader_src_config_group_ts_t2p_as_fa26b3192e, invoke, clone, state._function_code(unit_eb8db7198736.fn_vendor_loader_src_config_group_ts_t2p_as_fa26b3192e), (state, capture0,))
        value_13 = value_10(value_9)
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_13, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_group_ts_t2p_as_602a2d7b38 = False
def fn_vendor_loader_src_config_group_ts_t2p_as_602a2d7b38(state, local_t2p_l278_ed361bf816_0, local_t2p_l279_6d31a1df08_1, local_t2p_l280_ccb2842d97_2, local_t2p_l281_864fd093f5_3, local_t2p_l282_eccd916f33_4, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_group_ts_t2p_as_602a2d7b38"
    if not _by_value:
        local_t2p_l278_ed361bf816_0 = local_t2p_l278_ed361bf816_0._value if not local_t2p_l278_ed361bf816_0._state else local_t2p_l278_ed361bf816_0.get()
        local_t2p_l279_6d31a1df08_1 = local_t2p_l279_6d31a1df08_1._value if not local_t2p_l279_6d31a1df08_1._state else local_t2p_l279_6d31a1df08_1.get()
        local_t2p_l280_ccb2842d97_2 = local_t2p_l280_ccb2842d97_2._value if not local_t2p_l280_ccb2842d97_2._state else local_t2p_l280_ccb2842d97_2.get()
        local_t2p_l282_eccd916f33_4 = local_t2p_l282_eccd916f33_4._value if not local_t2p_l282_eccd916f33_4._state else local_t2p_l282_eccd916f33_4.get()
    global _linked_fn_vendor_loader_src_config_group_ts_t2p_as_602a2d7b38, unit_51fda80c043a, unit_8667e5abd78d, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_group_ts_t2p_as_602a2d7b38:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.loader.src.config.group_07bf516404.functions import part_4 as unit_8667e5abd78d
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_group_ts_t2p_as_602a2d7b38 = True
    try:
        value_6 = local_t2p_l278_ed361bf816_0
        value_7 = local_t2p_l282_eccd916f33_4
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCreateCall_4046___db38678a25(state, value_6, value_7, True)
        local_t2p_l283_a60f7df81f_8 = value_8
        value_10 = None
        try:
            try:
                value_12 = local_t2p_l283_a60f7df81f_8
                value_13 = local_t2p_l282_eccd916f33_4
                value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, value_12, "@t2:async:3659:3661:parameterInput", value_14, True)
                value_16 = local_t2p_l283_a60f7df81f_8
                value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_16, "id_3659", "id", True, True)
                value_18 = local_t2p_l283_a60f7df81f_8
                value_19 = local_t2p_l278_ed361bf816_0
                value_20 = _Cell(value_19)
                value_21 = local_t2p_l279_6d31a1df08_1
                value_22 = _Cell(value_21)
                value_23 = local_t2p_l280_ccb2842d97_2
                value_24 = _Cell(value_23)
                def value_25(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_8667e5abd78d.fn_vendor_loader_src_config_group_ts_t2p_as_a28f9254e8(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_26 = capture0._value if not capture0._state else capture0.get()
                        value_27 = _storage._copy_e18b50ad06c684(value_26, True)
                        value_28 = _Cell(value_27)
                        value_29 = capture1._value if not capture1._state else capture1.get()
                        value_30 = _Cell(value_29)
                        value_31 = capture2._value if not capture2._state else capture2.get()
                        value_32 = _Cell(value_31)
                        return value_25(value_28, value_30, value_32)
                    return _Function(unit_8667e5abd78d.fn_vendor_loader_src_config_group_ts_t2p_as_a28f9254e8, invoke, clone, state._function_code(unit_8667e5abd78d.fn_vendor_loader_src_config_group_ts_t2p_as_a28f9254e8), (state, capture0, capture1, capture2,))
                value_33 = value_25(value_20, value_22, value_24)
                value_34 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncStart_22679____71b9adcd91(state, value_18, value_33, True)
                raise _Return(value_34)
            except _Thrown as value_11:
                if value_11.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l284_dfa7d30a39_34 = _Cell(value_11.value)
                    value_36 = local_t2p_l283_a60f7df81f_8
                    value_37 = local_t2p_l284_dfa7d30a39_34._value if not local_t2p_l284_dfa7d30a39_34._state else local_t2p_l284_dfa7d30a39_34.get()
                    value_38 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67(state, value_36, value_37, True)
                    value_39 = local_t2p_l283_a60f7df81f_8
                    value_40 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncResult_8779____c593356314(state, value_39, True)
                    raise _Return(value_40)
                else:
                    raise
        except BaseException as value_11:
            value_10 = value_11
        if not isinstance(value_10, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_10):
                    pass
            except BaseException as value_11:
                value_10 = value_11
        if value_10 is not None:
            raise value_10
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_group_ts_t2p_ge_52cf948a44 = False
def fn_vendor_loader_src_config_group_ts_t2p_ge_52cf948a44(state, local_t2p_l404_5f22ac6c13_0, local_t2p_l405_1e5446f27f_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_group_ts_t2p_ge_52cf948a44"
    if not _by_value:
        local_t2p_l404_5f22ac6c13_0 = local_t2p_l404_5f22ac6c13_0._value if not local_t2p_l404_5f22ac6c13_0._state else local_t2p_l404_5f22ac6c13_0.get()
        local_t2p_l405_1e5446f27f_1 = local_t2p_l405_1e5446f27f_1._value if not local_t2p_l405_1e5446f27f_1._state else local_t2p_l405_1e5446f27f_1.get()
    global _linked_fn_vendor_loader_src_config_group_ts_t2p_ge_52cf948a44, unit_a28d0c353178, unit_db75954e930e
    if not _linked_fn_vendor_loader_src_config_group_ts_t2p_ge_52cf948a44:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.config.group_07bf516404.functions import part_5 as unit_db75954e930e
        _linked_fn_vendor_loader_src_config_group_ts_t2p_ge_52cf948a44 = True
    try:
        value_3 = local_t2p_l405_1e5446f27f_1
        value_4 = local_t2p_l405_1e5446f27f_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = local_t2p_l404_5f22ac6c13_0
        value_7 = _Cell(value_6)
        def value_8(capture0):
            def invoke(argument1):
                return unit_db75954e930e.fn_vendor_loader_src_config_group_ts_t2p_ge_63d36c5a4e(state, capture0, _Cell(argument1))
            def clone():
                value_9 = capture0._value if not capture0._state else capture0.get()
                value_10 = _Cell(value_9)
                return value_8(value_10)
            return _Function(unit_db75954e930e.fn_vendor_loader_src_config_group_ts_t2p_ge_63d36c5a4e, invoke, clone, state._function_code(unit_db75954e930e.fn_vendor_loader_src_config_group_ts_t2p_ge_63d36c5a4e), (state, capture0,))
        value_11 = value_8(value_7)
        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_3, value_5, value_11, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_group_ts_t2p_ca_2c5f8e2b86 = False
def fn_vendor_loader_src_config_group_ts_t2p_ca_2c5f8e2b86(state, local_t2p_l425_ecf64a3b95_0, local_t2p_l426_7af04a8f4d_1, local_t2p_l427_7597dba74e_2, local_t2p_l428_bb839307d8_3, local_t2p_l429_566fb868c4_4, local_t2p_l430_688a88d892_5, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_group_ts_t2p_ca_2c5f8e2b86"
    if not _by_value:
        local_t2p_l425_ecf64a3b95_0 = local_t2p_l425_ecf64a3b95_0._value if not local_t2p_l425_ecf64a3b95_0._state else local_t2p_l425_ecf64a3b95_0.get()
        local_t2p_l426_7af04a8f4d_1 = local_t2p_l426_7af04a8f4d_1._value if not local_t2p_l426_7af04a8f4d_1._state else local_t2p_l426_7af04a8f4d_1.get()
        local_t2p_l427_7597dba74e_2 = local_t2p_l427_7597dba74e_2._value if not local_t2p_l427_7597dba74e_2._state else local_t2p_l427_7597dba74e_2.get()
        local_t2p_l428_bb839307d8_3 = local_t2p_l428_bb839307d8_3._value if not local_t2p_l428_bb839307d8_3._state else local_t2p_l428_bb839307d8_3.get()
        local_t2p_l430_688a88d892_5 = local_t2p_l430_688a88d892_5._value if not local_t2p_l430_688a88d892_5._state else local_t2p_l430_688a88d892_5.get()
    global _linked_fn_vendor_loader_src_config_group_ts_t2p_ca_2c5f8e2b86, unit_201ee838ff6f
    if not _linked_fn_vendor_loader_src_config_group_ts_t2p_ca_2c5f8e2b86:
        from harness._translated.units.vendor.loader.src.config.group_07bf516404.functions import part_a as unit_201ee838ff6f
        _linked_fn_vendor_loader_src_config_group_ts_t2p_ca_2c5f8e2b86 = True
    try:
        value_7 = local_t2p_l425_ecf64a3b95_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l426_7af04a8f4d_1
        value_10 = local_t2p_l430_688a88d892_5
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l427_7597dba74e_2
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l428_bb839307d8_3
        value_15 = _Cell(value_14)
        value_16 = unit_201ee838ff6f.fn_vendor_loader_src_config_group_ts_t2p_fn_4d982ca864(state, value_8, value_9, value_11, value_13, value_15, True)
        return value_16
        return None
    except _Return as returned:
        return returned.value
