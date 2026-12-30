# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cordis_src_events_ts_t2p_async_94_240a3779bb = False
def fn_vendor_cordis_src_events_ts_t2p_async_94_240a3779bb(state, local_t2p_l237_c486ecb3d7_0, local_t2p_l238_82cc8a8f4f_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_async_94_240a3779bb"
    if not _by_value:
        local_t2p_l237_c486ecb3d7_0 = local_t2p_l237_c486ecb3d7_0._value if not local_t2p_l237_c486ecb3d7_0._state else local_t2p_l237_c486ecb3d7_0.get()
        local_t2p_l238_82cc8a8f4f_1 = local_t2p_l238_82cc8a8f4f_1._value if not local_t2p_l238_82cc8a8f4f_1._state else local_t2p_l238_82cc8a8f4f_1.get()
    global _linked_fn_vendor_cordis_src_events_ts_t2p_async_94_240a3779bb, unit_930ccb153bdb, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_async_94_240a3779bb:
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_2 as unit_930ccb153bdb
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_events_ts_t2p_async_94_240a3779bb = True
    try:
        value_3 = local_t2p_l238_82cc8a8f4f_1
        value_4 = local_t2p_l238_82cc8a8f4f_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_3, "name_9530", value_5, True)
        value_7 = local_t2p_l238_82cc8a8f4f_1
        value_8 = local_t2p_l237_c486ecb3d7_0
        value_9 = _Cell(value_8)
        def value_10(capture0):
            def invoke(argument1):
                return unit_930ccb153bdb.fn_vendor_cordis_src_events_ts_t2p_async_94_2255c66ffe(state, capture0, _Cell(argument1))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _Cell(value_11)
                return value_10(value_12)
            return _Function(unit_930ccb153bdb.fn_vendor_cordis_src_events_ts_t2p_async_94_2255c66ffe, invoke, clone, state._function_code(unit_930ccb153bdb.fn_vendor_cordis_src_events_ts_t2p_async_94_2255c66ffe), (state, capture0,))
        value_13 = value_10(value_9)
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_13, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_events_ts_t2p_async_11_22294057eb = False
def fn_vendor_cordis_src_events_ts_t2p_async_11_22294057eb(state, local_t2p_l366_a68c10f84e_0, local_t2p_l367_14d9630820_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_async_11_22294057eb"
    if not _by_value:
        local_t2p_l366_a68c10f84e_0 = local_t2p_l366_a68c10f84e_0._value if not local_t2p_l366_a68c10f84e_0._state else local_t2p_l366_a68c10f84e_0.get()
        local_t2p_l367_14d9630820_1 = local_t2p_l367_14d9630820_1._value if not local_t2p_l367_14d9630820_1._state else local_t2p_l367_14d9630820_1.get()
    global _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_22294057eb, unit_a28d0c353178, unit_a3f5c78ce292, unit_d52fb743b474
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_22294057eb:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_7 as unit_d52fb743b474
        _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_22294057eb = True
    try:
        value_3 = local_t2p_l367_14d9630820_1
        value_4 = local_t2p_l367_14d9630820_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_4, "hook_11121", True)
        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_5, "removed", True)
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_6, True)
        value_8 = local_t2p_l367_14d9630820_1
        value_9 = local_t2p_l366_a68c10f84e_0
        value_10 = _Cell(value_9)
        def value_11(capture0):
            def invoke(argument1):
                return unit_d52fb743b474.fn_vendor_cordis_src_events_ts_t2p_async_11_1888fbeb1c(state, capture0, _Cell(argument1))
            def clone():
                value_12 = capture0._value if not capture0._state else capture0.get()
                value_13 = _Cell(value_12)
                return value_11(value_13)
            return _Function(unit_d52fb743b474.fn_vendor_cordis_src_events_ts_t2p_async_11_1888fbeb1c, invoke, clone, state._function_code(unit_d52fb743b474.fn_vendor_cordis_src_events_ts_t2p_async_11_1888fbeb1c), (state, capture0,))
        value_14 = value_11(value_10)
        value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_8, value_14, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_events_ts_t2p_async_11_bef3aa6197 = False
def fn_vendor_cordis_src_events_ts_t2p_async_11_bef3aa6197(state, local_t2p_l392_0156687b58_0, local_t2p_l393_684f42a4bb_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_async_11_bef3aa6197"
    if not _by_value:
        local_t2p_l393_684f42a4bb_1 = local_t2p_l393_684f42a4bb_1._value if not local_t2p_l393_684f42a4bb_1._state else local_t2p_l393_684f42a4bb_1.get()
    global _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_bef3aa6197, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_bef3aa6197:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_bef3aa6197 = True
    try:
        value_3 = local_t2p_l393_684f42a4bb_1
        value_4 = local_t2p_l393_684f42a4bb_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_4, "@t2:async:11057:11073:arrayPattern", True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCloseDestructure__5535d0dcfd(state, value_3, value_5, True)
        value_7 = local_t2p_l393_684f42a4bb_1
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncEndFinally_20493__6d443c59dc(state, value_7, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_events_ts_t2p_async_me_b890764b98 = False
def fn_vendor_cordis_src_events_ts_t2p_async_me_b890764b98(state, local_t2p_l408_0278637f05_0, local_t2p_l409_9f61996219_1, local_t2p_l410_988862de5b_2, _by_value=False):
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_async_me_b890764b98"
    if not _by_value:
        local_t2p_l408_0278637f05_0 = local_t2p_l408_0278637f05_0._value if not local_t2p_l408_0278637f05_0._state else local_t2p_l408_0278637f05_0.get()
        local_t2p_l409_9f61996219_1 = local_t2p_l409_9f61996219_1._value if not local_t2p_l409_9f61996219_1._state else local_t2p_l409_9f61996219_1.get()
        local_t2p_l410_988862de5b_2 = local_t2p_l410_988862de5b_2._value if not local_t2p_l410_988862de5b_2._state else local_t2p_l410_988862de5b_2.get()
    global _linked_fn_vendor_cordis_src_events_ts_t2p_async_me_b890764b98, unit_1b02ac5f846c, unit_51fda80c043a, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_async_me_b890764b98:
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_d as unit_1b02ac5f846c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_events_ts_t2p_async_me_b890764b98 = True
    try:
        value_4 = local_t2p_l409_9f61996219_1
        value_5 = local_t2p_l410_988862de5b_2
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCreateCall_4046___db38678a25(state, value_4, value_5, True)
        local_t2p_l411_d1da75cbbd_6 = value_6
        value_8 = None
        try:
            try:
                value_10 = local_t2p_l411_d1da75cbbd_6
                value_11 = local_t2p_l410_988862de5b_2
                value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArgsFrom_102281____0784c8bac6(state, value_11, 0.0, True)
                value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, value_10, "@t2:async:11029:11043:parameterInput", value_12, True)
                value_14 = local_t2p_l411_d1da75cbbd_6
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_14, "args_11032", "args", True, True)
                value_16 = local_t2p_l411_d1da75cbbd_6
                value_17 = local_t2p_l408_0278637f05_0
                value_18 = _Cell(value_17)
                def value_19(capture0):
                    def invoke(argument1):
                        return unit_1b02ac5f846c.fn_vendor_cordis_src_events_ts_t2p_async_11_debf06bf7e(state, capture0, _Cell(argument1))
                    def clone():
                        value_20 = capture0._value if not capture0._state else capture0.get()
                        value_21 = _Cell(value_20)
                        return value_19(value_21)
                    return _Function(unit_1b02ac5f846c.fn_vendor_cordis_src_events_ts_t2p_async_11_debf06bf7e, invoke, clone, state._function_code(unit_1b02ac5f846c.fn_vendor_cordis_src_events_ts_t2p_async_11_debf06bf7e), (state, capture0,))
                value_22 = value_19(value_18)
                value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncStart_22679____71b9adcd91(state, value_16, value_22, True)
                raise _Return(value_23)
            except _Thrown as value_9:
                if value_9.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l412_d6f2a82f83_23 = _Cell(value_9.value)
                    value_25 = local_t2p_l411_d1da75cbbd_6
                    value_26 = local_t2p_l412_d6f2a82f83_23._value if not local_t2p_l412_d6f2a82f83_23._state else local_t2p_l412_d6f2a82f83_23.get()
                    value_27 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67(state, value_25, value_26, True)
                    value_28 = local_t2p_l411_d1da75cbbd_6
                    value_29 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncResult_8779____c593356314(state, value_28, True)
                    raise _Return(value_29)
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

_linked_fn_vendor_cordis_src_events_ts_t2p_fn_12968_bd6a6faeaf = False
def fn_vendor_cordis_src_events_ts_t2p_fn_12968_bd6a6faeaf(state, local_t2p_l544_4bfd037262_0, local_t2p_l545_923cc8f8e1_1, local_t2p_l546_a6850d7b55_2, local_t2p_l547_9596fa1b52_3, local_t2p_l548_ea772ff224_4, local_t2p_l549_ee579b0f4e_5, local_t2p_l550_f2642d36b1_6, local_t2p_l551_4aa9d21e64_7, local_t2p_l552_26016538c9_8, _by_value=False):
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_fn_12968_bd6a6faeaf"
    if not _by_value:
        local_t2p_l544_4bfd037262_0 = local_t2p_l544_4bfd037262_0._value if not local_t2p_l544_4bfd037262_0._state else local_t2p_l544_4bfd037262_0.get()
        local_t2p_l545_923cc8f8e1_1 = local_t2p_l545_923cc8f8e1_1._value if not local_t2p_l545_923cc8f8e1_1._state else local_t2p_l545_923cc8f8e1_1.get()
        local_t2p_l546_a6850d7b55_2 = local_t2p_l546_a6850d7b55_2._value if not local_t2p_l546_a6850d7b55_2._state else local_t2p_l546_a6850d7b55_2.get()
        local_t2p_l547_9596fa1b52_3 = local_t2p_l547_9596fa1b52_3._value if not local_t2p_l547_9596fa1b52_3._state else local_t2p_l547_9596fa1b52_3.get()
        local_t2p_l548_ea772ff224_4 = local_t2p_l548_ea772ff224_4._value if not local_t2p_l548_ea772ff224_4._state else local_t2p_l548_ea772ff224_4.get()
        local_t2p_l549_ee579b0f4e_5 = local_t2p_l549_ee579b0f4e_5._value if not local_t2p_l549_ee579b0f4e_5._state else local_t2p_l549_ee579b0f4e_5.get()
    global _linked_fn_vendor_cordis_src_events_ts_t2p_fn_12968_bd6a6faeaf, unit_232313f05355, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f04bce8feb40, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_fn_12968_bd6a6faeaf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_f as unit_f04bce8feb40
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_events_ts_t2p_fn_12968_bd6a6faeaf = True
    try:
        value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "hooks", False, True)
        local_t2p_l553_2a47907632_10 = value_10
        value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "hook", False, True)
        local_t2p_l554_0f472eb6b2_12 = value_12
        value_14 = local_t2p_l553_2a47907632_10
        value_15 = local_t2p_l545_923cc8f8e1_1
        value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_15, "_hooks", True)
        local_t2p_l555_dfdcbc3755_16 = value_16
        value_18 = local_t2p_l546_a6850d7b55_2
        local_t2p_l556_15b400df29_18 = value_18
        value_20 = local_t2p_l555_dfdcbc3755_16
        value_21 = local_t2p_l556_15b400df29_18
        value_22 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_20, value_21, True)
        local_t2p_l557_e2803761bd_22 = value_22
        value_24 = local_t2p_l557_e2803761bd_22
        value_25 = value_24.tag
        value_26 = value_25 == 0
        value_27 = value_26
        if not value_26:
            value_28 = local_t2p_l557_e2803761bd_22
            value_29 = value_28.tag
            value_30 = value_29 == 1
            value_27 = value_30
        if value_27:
            value_32 = _Vector([], 0)
            local_t2p_l558_a50ee4c0e6_32 = _Cell(value_32)
            value_34 = local_t2p_l558_a50ee4c0e6_32
            value_35 = value_34
            value_36 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_35, True)
            local_t2p_l559_2c535902bc_36 = value_36
            value_38 = local_t2p_l555_dfdcbc3755_16
            value_39 = local_t2p_l556_15b400df29_18
            value_40 = local_t2p_l559_2c535902bc_36
            value_41 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_38, value_39, value_40, True, True)
            value_42 = local_t2p_l559_2c535902bc_36
            value_43 = value_42
            value_31 = value_43
        else:
            value_44 = local_t2p_l557_e2803761bd_22
            value_31 = value_44
        value_45 = value_31
        value_46 = value_45
        value_47 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_14, value_46, True)
        value_48 = local_t2p_l554_0f472eb6b2_12
        value_49 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l560_5d6fc149fa_49 = value_49
        value_51 = local_t2p_l560_5d6fc149fa_49
        value_52 = local_t2p_l545_923cc8f8e1_1
        value_53 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_52, "ctx", True)
        value_54 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_51, "ctx", value_53, True)
        value_55 = local_t2p_l560_5d6fc149fa_49
        value_56 = local_t2p_l547_9596fa1b52_3
        value_57 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_55, "callback", value_56, True)
        value_58 = local_t2p_l560_5d6fc149fa_49
        value_59 = local_t2p_l548_ea772ff224_4
        value_60 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367(state, value_58, value_59, True)
        value_61 = local_t2p_l560_5d6fc149fa_49
        value_62 = value_61
        value_63 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_48, value_62, True)
        value_64 = local_t2p_l553_2a47907632_10
        value_65 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_64, True)
        local_t2p_l561_b018810c9d_65 = value_65
        value_67 = local_t2p_l561_b018810c9d_65
        value_68 = local_t2p_l549_ee579b0f4e_5
        value_69 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_68, True)
        value_70 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_67, value_69, True)
        local_t2p_l562_5ff29ab6b7_70 = value_70
        value_72 = local_t2p_l561_b018810c9d_65
        value_73 = local_t2p_l562_5ff29ab6b7_70
        value_74 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_72, value_73, True)
        local_t2p_l563_4270d02cdb_74 = value_74
        value_76 = local_t2p_l563_4270d02cdb_74
        value_77 = local_t2p_l561_b018810c9d_65
        value_78 = local_t2p_l562_5ff29ab6b7_70
        value_79 = local_t2p_l554_0f472eb6b2_12
        value_80 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_79, True)
        value_81 = _Cell(value_80)
        value_82 = _Vector([value_81], 1)
        local_t2p_l564_efa1141083_82 = _Cell(value_82)
        value_84 = local_t2p_l564_efa1141083_82
        value_85 = value_84
        value_86 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_76, value_77, value_78, value_85, True)
        value_87 = value_86
        value_88 = local_t2p_l544_4bfd037262_0
        value_89 = _Cell(value_88)
        value_90 = local_t2p_l545_923cc8f8e1_1
        value_91 = _Cell(value_90)
        value_92 = local_t2p_l546_a6850d7b55_2
        value_93 = _Cell(value_92)
        value_94 = local_t2p_l554_0f472eb6b2_12
        value_95 = _Cell(value_94)
        def value_96(capture0, capture1, capture2, capture3):
            def invoke(argument4, argument5, argument6, argument7):
                return unit_f04bce8feb40.fn_vendor_cordis_src_events_ts_t2p_call_131_3640b1c123(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5), _Cell(argument6), _Cell(argument7))
            def clone():
                value_97 = capture0._value if not capture0._state else capture0.get()
                value_98 = _Cell(value_97)
                value_99 = capture1._value if not capture1._state else capture1.get()
                value_100 = _storage._copy_e18b50ad06c684(value_99, True)
                value_101 = _Cell(value_100)
                value_102 = capture2._value if not capture2._state else capture2.get()
                value_103 = _storage._copy_e18b50ad06c684(value_102, True)
                value_104 = _Cell(value_103)
                value_105 = capture3._value if not capture3._state else capture3.get()
                value_106 = _Cell(value_105)
                return value_96(value_98, value_101, value_104, value_106)
            return _Function(unit_f04bce8feb40.fn_vendor_cordis_src_events_ts_t2p_call_131_3640b1c123, invoke, clone, state._function_code(unit_f04bce8feb40.fn_vendor_cordis_src_events_ts_t2p_call_131_3640b1c123), (state, capture0, capture1, capture2, capture3,))
        value_107 = value_96(value_89, value_91, value_93, value_95)
        value_108 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 0.0, "", False, True, value_107, True)
        return value_108
        value_109 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_109
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_events_ts_t2p_method_1_d4be180f98 = False
def fn_vendor_cordis_src_events_ts_t2p_method_1_d4be180f98(state, local_t2p_l589_4a5b73129b_0, local_t2p_l590_c8a82b8591_1, local_t2p_l591_f4ccb114d8_2, local_t2p_l592_8741627745_3, _by_value=False):
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_method_1_d4be180f98"
    if not _by_value:
        local_t2p_l590_c8a82b8591_1 = local_t2p_l590_c8a82b8591_1._value if not local_t2p_l590_c8a82b8591_1._state else local_t2p_l590_c8a82b8591_1.get()
        local_t2p_l591_f4ccb114d8_2 = local_t2p_l591_f4ccb114d8_2._value if not local_t2p_l591_f4ccb114d8_2._state else local_t2p_l591_f4ccb114d8_2.get()
        local_t2p_l592_8741627745_3 = local_t2p_l592_8741627745_3._value if not local_t2p_l592_8741627745_3._state else local_t2p_l592_8741627745_3.get()
    global _linked_fn_vendor_cordis_src_events_ts_t2p_method_1_d4be180f98, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_method_1_d4be180f98:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_events_ts_t2p_method_1_d4be180f98 = True
    try:
        value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "hooks", False, True)
        local_t2p_l593_49880a0aff_5 = value_5
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "index", False, True)
        local_t2p_l594_2eb9e74e20_7 = value_7
        value_9 = local_t2p_l592_8741627745_3
        local_t2p_l595_702cd2a90c_9 = value_9
        value_11 = "removed"
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
        local_t2p_l596_a29b823e1a_12 = value_12
        value_14 = True
        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_14,))
        local_t2p_l597_1c17ea01e4_15 = value_15
        value_17 = local_t2p_l595_702cd2a90c_9
        value_18 = local_t2p_l596_a29b823e1a_12
        value_19 = local_t2p_l597_1c17ea01e4_15
        value_20 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_17, value_18, value_19, True, True)
        value_21 = local_t2p_l597_1c17ea01e4_15
        value_22 = value_21
        value_23 = value_22
        value_24 = local_t2p_l593_49880a0aff_5
        value_25 = local_t2p_l590_c8a82b8591_1
        value_26 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_25, "_hooks", True)
        value_27 = local_t2p_l591_f4ccb114d8_2
        value_28 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_26, value_27, True)
        value_29 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_24, value_28, True)
        value_30 = local_t2p_l593_49880a0aff_5
        value_31 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_30, True)
        value_32 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_31, True)
        value_33 = not (value_32)
        value_34 = value_33
        value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_34,))
        value_36 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_35, True)
        if value_36:
            value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            return value_37
        else:
            pass
        value_38 = local_t2p_l594_2eb9e74e20_7
        value_39 = local_t2p_l593_49880a0aff_5
        value_40 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_39, True)
        local_t2p_l598_9c43c683aa_40 = value_40
        value_42 = local_t2p_l598_9c43c683aa_40
        value_43 = "indexOf"
        value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_43,))
        value_45 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_42, value_44, True)
        local_t2p_l599_5709d435a3_45 = value_45
        value_47 = local_t2p_l598_9c43c683aa_40
        value_48 = local_t2p_l599_5709d435a3_45
        value_49 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_47, value_48, True)
        local_t2p_l600_fe6a3b0fe8_49 = value_49
        value_51 = local_t2p_l600_fe6a3b0fe8_49
        value_52 = local_t2p_l598_9c43c683aa_40
        value_53 = local_t2p_l599_5709d435a3_45
        value_54 = local_t2p_l592_8741627745_3
        value_55 = _Cell(value_54)
        value_56 = _Vector([value_55], 1)
        local_t2p_l601_17bd24895f_56 = _Cell(value_56)
        value_58 = local_t2p_l601_17bd24895f_56
        value_59 = value_58
        value_60 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_51, value_52, value_53, value_59, True)
        value_61 = value_60
        value_62 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_38, value_61, True)
        value_63 = local_t2p_l594_2eb9e74e20_7
        value_64 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_63, True)
        value_65 = 0.0
        value_66 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_65,))
        value_67 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_64, value_66, "Ge", True)
        value_68 = value_67
        value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_68,))
        value_70 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_69, True)
        if value_70:
            value_71 = local_t2p_l593_49880a0aff_5
            value_72 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_71, True)
            local_t2p_l602_35ad8f350d_72 = value_72
            value_74 = local_t2p_l602_35ad8f350d_72
            value_75 = "splice"
            value_76 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_75,))
            value_77 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_74, value_76, True)
            local_t2p_l603_659002e41b_77 = value_77
            value_79 = local_t2p_l602_35ad8f350d_72
            value_80 = local_t2p_l603_659002e41b_77
            value_81 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_79, value_80, True)
            local_t2p_l604_5c73495b6a_81 = value_81
            value_83 = local_t2p_l604_5c73495b6a_81
            value_84 = local_t2p_l602_35ad8f350d_72
            value_85 = local_t2p_l603_659002e41b_77
            value_86 = local_t2p_l594_2eb9e74e20_7
            value_87 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_86, True)
            value_88 = _Cell(value_87)
            value_89 = 1.0
            value_90 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_89,))
            value_91 = _Cell(value_90)
            value_92 = _Vector([value_88, value_91], 2)
            local_t2p_l605_f3210bc4db_92 = _Cell(value_92)
            value_94 = local_t2p_l605_f3210bc4db_92
            value_95 = value_94
            value_96 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_83, value_84, value_85, value_95, True)
            value_97 = value_96
            value_98 = local_t2p_l593_49880a0aff_5
            value_99 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_98, True)
            value_100 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_99, "length", True)
            value_101 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_100, True)
            value_102 = not (value_101)
            value_103 = value_102
            value_104 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_103,))
            value_105 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_104, True)
            if value_105:
                value_106 = local_t2p_l590_c8a82b8591_1
                value_107 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_106, "_hooks", True)
                value_108 = local_t2p_l591_f4ccb114d8_2
                value_109 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsDeleteKeyMode_354965____481a7d089b(state, value_107, value_108, True, True)
                value_110 = value_109
                value_111 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_110,))
            else:
                pass
            value_112 = True
            value_113 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_112,))
            return value_113
        else:
            pass
        value_114 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_114
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_events_ts_t2p_fn_14869_8442befc83 = False
def fn_vendor_cordis_src_events_ts_t2p_fn_14869_8442befc83(state, local_t2p_l647_f7fab69391_0, local_t2p_l648_ad779565a6_1, local_t2p_l649_05842a0753_2, local_t2p_l650_18d74559bc_3, local_t2p_l651_34cfb1359f_4, local_t2p_l652_5894f26a25_5, local_t2p_l653_07b27e793e_6, local_t2p_l654_678a640f03_7, _by_value=False):
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_fn_14869_8442befc83"
    if not _by_value:
        local_t2p_l648_ad779565a6_1 = local_t2p_l648_ad779565a6_1._value if not local_t2p_l648_ad779565a6_1._state else local_t2p_l648_ad779565a6_1.get()
        local_t2p_l649_05842a0753_2 = local_t2p_l649_05842a0753_2._value if not local_t2p_l649_05842a0753_2._state else local_t2p_l649_05842a0753_2.get()
        local_t2p_l653_07b27e793e_6 = local_t2p_l653_07b27e793e_6._value if not local_t2p_l653_07b27e793e_6._state else local_t2p_l653_07b27e793e_6.get()
        local_t2p_l654_678a640f03_7 = local_t2p_l654_678a640f03_7._value if not local_t2p_l654_678a640f03_7._state else local_t2p_l654_678a640f03_7.get()
    global _linked_fn_vendor_cordis_src_events_ts_t2p_fn_14869_8442befc83, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_fn_14869_8442befc83:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_events_ts_t2p_fn_14869_8442befc83 = True
    try:
        value_9 = local_t2p_l649_05842a0753_2
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_9, True)
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_12 = _Vector([], 0)
        local_t2p_l655_353af15445_12 = _Cell(value_12)
        value_14 = local_t2p_l655_353af15445_12
        value_15 = value_14
        value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_10, value_11, value_15, "dispose", True, True)
        value_17 = local_t2p_l648_ad779565a6_1
        local_t2p_l656_cd98ff9fb5_17 = value_17
        value_19 = local_t2p_l656_cd98ff9fb5_17
        value_20 = "apply"
        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_20,))
        value_22 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_19, value_21, True)
        local_t2p_l657_7d4f4a1a81_22 = value_22
        value_24 = local_t2p_l656_cd98ff9fb5_17
        value_25 = local_t2p_l657_7d4f4a1a81_22
        value_26 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_24, value_25, True)
        local_t2p_l658_63d3135f75_26 = value_26
        value_28 = local_t2p_l658_63d3135f75_26
        value_29 = local_t2p_l656_cd98ff9fb5_17
        value_30 = local_t2p_l657_7d4f4a1a81_22
        value_31 = local_t2p_l653_07b27e793e_6
        value_32 = _Cell(value_31)
        value_33 = local_t2p_l654_678a640f03_7
        value_34 = _Cell(value_33)
        value_35 = _Vector([value_32, value_34], 2)
        local_t2p_l659_baca5b472a_35 = _Cell(value_35)
        value_37 = local_t2p_l659_baca5b472a_35
        value_38 = value_37
        value_39 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_28, value_29, value_30, value_38, True)
        value_40 = value_39
        return value_40
        value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_41
        return None
    except _Return as returned:
        return returned.value
