# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_packages_client_web_src_boot_client_ts_a_d734f4853a = False
def fn_packages_client_web_src_boot_client_ts_a_d734f4853a(state, local_t2p_l5_b0cb50bf84_0, local_t2p_l6_67104717c4_1, _by_value=False):
    "Generated function: fn_packages_client_web_src_boot_client_ts_a_d734f4853a"
    if not _by_value:
        local_t2p_l5_b0cb50bf84_0 = local_t2p_l5_b0cb50bf84_0._value if not local_t2p_l5_b0cb50bf84_0._state else local_t2p_l5_b0cb50bf84_0.get()
        local_t2p_l6_67104717c4_1 = local_t2p_l6_67104717c4_1._value if not local_t2p_l6_67104717c4_1._state else local_t2p_l6_67104717c4_1.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_a_d734f4853a, unit_51fda80c043a, unit_a28d0c353178, unit_f31d911e58cc
    if not _linked_fn_packages_client_web_src_boot_client_ts_a_d734f4853a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_d as unit_f31d911e58cc
        _linked_fn_packages_client_web_src_boot_client_ts_a_d734f4853a = True
    try:
        value_3 = local_t2p_l5_b0cb50bf84_0
        value_4 = local_t2p_l6_67104717c4_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCreateCall_4046___db38678a25(state, value_3, value_4, True)
        local_t2p_l7_cf2c831fd4_5 = value_5
        value_7 = None
        try:
            try:
                value_9 = local_t2p_l7_cf2c831fd4_5
                value_10 = local_t2p_l6_67104717c4_1
                value_11 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_10, 0.0, True)
                value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, value_9, "@t2:async:4314:4326:parameterInput", value_11, True)
                value_13 = local_t2p_l7_cf2c831fd4_5
                value_14 = local_t2p_l6_67104717c4_1
                value_15 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_14, 1.0, True)
                value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, value_13, "@t2:async:4330:4378:parameterInput", value_15, True)
                value_17 = local_t2p_l7_cf2c831fd4_5
                value_18 = local_t2p_l6_67104717c4_1
                value_19 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_18, 2.0, True)
                value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, value_17, "@t2:async:4382:4454:parameterInput", value_19, True)
                value_21 = local_t2p_l7_cf2c831fd4_5
                value_22 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_21, "ctx_4314", "ctx", True, True)
                value_23 = local_t2p_l7_cf2c831fd4_5
                value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_23, "modules_4330", "modules", True, True)
                value_25 = local_t2p_l7_cf2c831fd4_5
                value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_25, "warn_4382", "warn", True, True)
                value_27 = local_t2p_l7_cf2c831fd4_5
                def value_28():
                    def invoke(argument0):
                        return unit_f31d911e58cc.fn_packages_client_web_src_boot_client_ts_t_a271a4d553(state, _Cell(argument0))
                    def clone():
                        return value_28()
                    return _Function(unit_f31d911e58cc.fn_packages_client_web_src_boot_client_ts_t_a271a4d553, invoke, clone, state._function_code(unit_f31d911e58cc.fn_packages_client_web_src_boot_client_ts_t_a271a4d553), (state, ))
                value_29 = value_28()
                value_30 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncStart_22679____71b9adcd91(state, value_27, value_29, True)
                raise _Return(value_30)
            except _Thrown as value_8:
                if value_8.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l8_73d7c64049_30 = _Cell(value_8.value)
                    value_32 = local_t2p_l7_cf2c831fd4_5
                    value_33 = local_t2p_l8_73d7c64049_30._value if not local_t2p_l8_73d7c64049_30._state else local_t2p_l8_73d7c64049_30.get()
                    value_34 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67(state, value_32, value_33, True)
                    value_35 = local_t2p_l7_cf2c831fd4_5
                    value_36 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncResult_8779____c593356314(state, value_35, True)
                    raise _Return(value_36)
                else:
                    raise
        except BaseException as value_8:
            value_7 = value_8
        if not isinstance(value_7, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_7):
                    pass
            except BaseException as value_8:
                value_7 = value_8
        if value_7 is not None:
            raise value_7
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_45b1a10d05 = False
def fn_packages_client_web_src_boot_client_ts_t_45b1a10d05(state):
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_45b1a10d05"
    global _linked_fn_packages_client_web_src_boot_client_ts_t_45b1a10d05, unit_67d294ad5d03
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_45b1a10d05:
        from harness._translated.units.vendor.loader.src import index_b5ef427193 as unit_67d294ad5d03
        _linked_fn_packages_client_web_src_boot_client_ts_t_45b1a10d05 = True
    _leaf_result = None
    value_1 = state.global_vendor_loader_src_index_ts_t2p_module_re_416afaca93
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn_packages_client_web_src_boot_client_ts_t_fcc48fd13d = False
def fn_packages_client_web_src_boot_client_ts_t_fcc48fd13d(state, local_t2p_l68_7c1e8a52bd_0, local_t2p_l69_b7c6e616fa_1, local_t2p_l70_df915044d4_2, local_t2p_l71_410ee583b3_3, _by_value=False):
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_fcc48fd13d"
    if not _by_value:
        local_t2p_l68_7c1e8a52bd_0 = local_t2p_l68_7c1e8a52bd_0._value if not local_t2p_l68_7c1e8a52bd_0._state else local_t2p_l68_7c1e8a52bd_0.get()
        local_t2p_l69_b7c6e616fa_1 = local_t2p_l69_b7c6e616fa_1._value if not local_t2p_l69_b7c6e616fa_1._state else local_t2p_l69_b7c6e616fa_1.get()
        local_t2p_l71_410ee583b3_3 = local_t2p_l71_410ee583b3_3._value if not local_t2p_l71_410ee583b3_3._state else local_t2p_l71_410ee583b3_3.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_fcc48fd13d, unit_51fda80c043a, unit_6c5cccf173a0
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_fcc48fd13d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_2 as unit_6c5cccf173a0
        _linked_fn_packages_client_web_src_boot_client_ts_t_fcc48fd13d = True
    try:
        value_5 = local_t2p_l71_410ee583b3_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l68_7c1e8a52bd_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l69_b7c6e616fa_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l71_410ee583b3_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_6c5cccf173a0.fn_packages_client_web_src_boot_client_ts_t_abd6624a43(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_0936b9789d = False
def fn_packages_client_web_src_boot_client_ts_t_0936b9789d(state, local_t2p_l101_11840e347f_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_0936b9789d"
    if not _by_value:
        local_t2p_l101_11840e347f_0 = local_t2p_l101_11840e347f_0._value if not local_t2p_l101_11840e347f_0._state else local_t2p_l101_11840e347f_0.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_0936b9789d, unit_5235196eaa86, unit_a28d0c353178, unit_a3f5c78ce292
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_0936b9789d:
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_e as unit_5235196eaa86
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_packages_client_web_src_boot_client_ts_t_0936b9789d = True
    try:
        value_2 = local_t2p_l101_11840e347f_0
        value_3 = local_t2p_l101_11840e347f_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_3, "ctx_2488", True)
        value_5 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_4, "loader", True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_2, value_5, True)
        value_7 = local_t2p_l101_11840e347f_0
        def value_8():
            def invoke(argument0):
                return unit_5235196eaa86.fn_packages_client_web_src_boot_client_ts_t_c9e44d4225(state, _Cell(argument0))
            def clone():
                return value_8()
            return _Function(unit_5235196eaa86.fn_packages_client_web_src_boot_client_ts_t_c9e44d4225, invoke, clone, state._function_code(unit_5235196eaa86.fn_packages_client_web_src_boot_client_ts_t_c9e44d4225), (state, ))
        value_9 = value_8()
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_9, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_54be9d0839 = False
def fn_packages_client_web_src_boot_client_ts_t_54be9d0839(state, local_t2p_l109_9cb708f1bd_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_54be9d0839"
    if not _by_value:
        local_t2p_l109_9cb708f1bd_0 = local_t2p_l109_9cb708f1bd_0._value if not local_t2p_l109_9cb708f1bd_0._state else local_t2p_l109_9cb708f1bd_0.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_54be9d0839, unit_7b3fe7ddb961, unit_a28d0c353178, unit_ac2a4879f67a, unit_ea5f73aae547
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_54be9d0839:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_3 as unit_ea5f73aae547
        _linked_fn_packages_client_web_src_boot_client_ts_t_54be9d0839 = True
    try:
        value_2 = local_t2p_l109_9cb708f1bd_0
        value_3 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_2, True)
        value_4 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsToOwnKey_126605____a31bdbe7e5(state, value_3, True)
        local_t2p_l110_ea352cdc7a_4 = value_4
        value_6 = local_t2p_l109_9cb708f1bd_0
        value_7 = local_t2p_l110_ea352cdc7a_4
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncArgument_8269____5a30abf791(state, value_6, "@t2:async:2486:2517:excludedKeys", value_7, True)
        value_9 = local_t2p_l109_9cb708f1bd_0
        value_10 = local_t2p_l109_9cb708f1bd_0
        value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_10, "@t2:async:2486:2517:objectPattern", True)
        value_12 = local_t2p_l110_ea352cdc7a_4
        value_13 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_11, value_12, True)
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_9, value_13, True)
        value_15 = local_t2p_l109_9cb708f1bd_0
        def value_16():
            def invoke(argument0):
                return unit_ea5f73aae547.fn_packages_client_web_src_boot_client_ts_t_215cc86900(state, _Cell(argument0))
            def clone():
                return value_16()
            return _Function(unit_ea5f73aae547.fn_packages_client_web_src_boot_client_ts_t_215cc86900, invoke, clone, state._function_code(unit_ea5f73aae547.fn_packages_client_web_src_boot_client_ts_t_215cc86900), (state, ))
        value_17 = value_16()
        value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_15, value_17, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_748f8e9a14 = False
def fn_packages_client_web_src_boot_client_ts_t_748f8e9a14(state, local_t2p_l124_90f030d837_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_748f8e9a14"
    if not _by_value:
        local_t2p_l124_90f030d837_0 = local_t2p_l124_90f030d837_0._value if not local_t2p_l124_90f030d837_0._state else local_t2p_l124_90f030d837_0.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_748f8e9a14, unit_a28d0c353178, unit_e1a6172a35cc
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_748f8e9a14:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_7 as unit_e1a6172a35cc
        _linked_fn_packages_client_web_src_boot_client_ts_t_748f8e9a14 = True
    try:
        value_2 = local_t2p_l124_90f030d837_0
        value_3 = local_t2p_l124_90f030d837_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_3, "@t2:async:2433:2459:parameterInput", True)
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_2, value_4, True)
        value_6 = local_t2p_l124_90f030d837_0
        def value_7():
            def invoke(argument0):
                return unit_e1a6172a35cc.fn_packages_client_web_src_boot_client_ts_t_e2c57b259b(state, _Cell(argument0))
            def clone():
                return value_7()
            return _Function(unit_e1a6172a35cc.fn_packages_client_web_src_boot_client_ts_t_e2c57b259b, invoke, clone, state._function_code(unit_e1a6172a35cc.fn_packages_client_web_src_boot_client_ts_t_e2c57b259b), (state, ))
        value_8 = value_7()
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_8, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_8b25d505ad = False
def fn_packages_client_web_src_boot_client_ts_t_8b25d505ad(state, local_t2p_l138_ca7e7b6362_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_8b25d505ad"
    if not _by_value:
        local_t2p_l138_ca7e7b6362_0 = local_t2p_l138_ca7e7b6362_0._value if not local_t2p_l138_ca7e7b6362_0._state else local_t2p_l138_ca7e7b6362_0.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_8b25d505ad, unit_4bfcc7e927f9, unit_a28d0c353178
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_8b25d505ad:
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_5 as unit_4bfcc7e927f9
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_packages_client_web_src_boot_client_ts_t_8b25d505ad = True
    try:
        value_2 = local_t2p_l138_ca7e7b6362_0
        value_3 = local_t2p_l138_ca7e7b6362_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_3, True)
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_2, "lines_5937", value_4, True)
        value_6 = local_t2p_l138_ca7e7b6362_0
        def value_7():
            def invoke(argument0):
                return unit_4bfcc7e927f9.fn_packages_client_web_src_boot_client_ts_t_e1341f47e9(state, _Cell(argument0))
            def clone():
                return value_7()
            return _Function(unit_4bfcc7e927f9.fn_packages_client_web_src_boot_client_ts_t_e1341f47e9, invoke, clone, state._function_code(unit_4bfcc7e927f9.fn_packages_client_web_src_boot_client_ts_t_e1341f47e9), (state, ))
        value_8 = value_7()
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_8, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_b537aeaf69 = False
def fn_packages_client_web_src_boot_client_ts_t_b537aeaf69(state, local_t2p_l221_d6c300ab65_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_b537aeaf69"
    if not _by_value:
        local_t2p_l221_d6c300ab65_0 = local_t2p_l221_d6c300ab65_0._value if not local_t2p_l221_d6c300ab65_0._state else local_t2p_l221_d6c300ab65_0.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_b537aeaf69, unit_93e4950c2289, unit_a28d0c353178, unit_a3f5c78ce292, unit_f14490d39ac4
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_b537aeaf69:
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_a as unit_93e4950c2289
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_8 as unit_f14490d39ac4
        _linked_fn_packages_client_web_src_boot_client_ts_t_b537aeaf69 = True
    try:
        value_2 = local_t2p_l221_d6c300ab65_0
        value_3 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_2, True)
        value_4 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_3, True)
        if value_4:
            value_5 = local_t2p_l221_d6c300ab65_0
            def value_6():
                def invoke(argument0):
                    return unit_93e4950c2289.fn_packages_client_web_src_boot_client_ts_t_aa323c3aec(state, _Cell(argument0))
                def clone():
                    return value_6()
                return _Function(unit_93e4950c2289.fn_packages_client_web_src_boot_client_ts_t_aa323c3aec, invoke, clone, state._function_code(unit_93e4950c2289.fn_packages_client_web_src_boot_client_ts_t_aa323c3aec), (state, ))
            value_7 = value_6()
            value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_5, value_7, True)
        else:
            value_9 = local_t2p_l221_d6c300ab65_0
            def value_10():
                def invoke(argument0):
                    return unit_f14490d39ac4.fn_packages_client_web_src_boot_client_ts_t_ffef69ca2f(state, _Cell(argument0))
                def clone():
                    return value_10()
                return _Function(unit_f14490d39ac4.fn_packages_client_web_src_boot_client_ts_t_ffef69ca2f, invoke, clone, state._function_code(unit_f14490d39ac4.fn_packages_client_web_src_boot_client_ts_t_ffef69ca2f), (state, ))
            value_11 = value_10()
            value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_9, value_11, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_8f316ed29c = False
def fn_packages_client_web_src_boot_client_ts_t_8f316ed29c(state, local_t2p_l285_2425caa580_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_8f316ed29c"
    if not _by_value:
        local_t2p_l285_2425caa580_0 = local_t2p_l285_2425caa580_0._value if not local_t2p_l285_2425caa580_0._state else local_t2p_l285_2425caa580_0.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_8f316ed29c, unit_a28d0c353178, unit_e1a6172a35cc
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_8f316ed29c:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_7 as unit_e1a6172a35cc
        _linked_fn_packages_client_web_src_boot_client_ts_t_8f316ed29c = True
    try:
        value_2 = local_t2p_l285_2425caa580_0
        def value_3():
            def invoke(argument0):
                return unit_e1a6172a35cc.fn_packages_client_web_src_boot_client_ts_t_70b6b05534(state, _Cell(argument0))
            def clone():
                return value_3()
            return _Function(unit_e1a6172a35cc.fn_packages_client_web_src_boot_client_ts_t_70b6b05534, invoke, clone, state._function_code(unit_e1a6172a35cc.fn_packages_client_web_src_boot_client_ts_t_70b6b05534), (state, ))
        value_4 = value_3()
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_2, value_4, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_cdde4e386f = False
def fn_packages_client_web_src_boot_client_ts_t_cdde4e386f(state, local_t2p_l310_3975a271aa_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_cdde4e386f"
    if not _by_value:
        local_t2p_l310_3975a271aa_0 = local_t2p_l310_3975a271aa_0._value if not local_t2p_l310_3975a271aa_0._state else local_t2p_l310_3975a271aa_0.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_cdde4e386f, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_cfff9b7372dd, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_cdde4e386f:
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_f as unit_cfff9b7372dd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_web_src_boot_client_ts_t_cdde4e386f = True
    try:
        value_2 = local_t2p_l310_3975a271aa_0
        value_3 = local_t2p_l310_3975a271aa_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_3, "entry_4546", True)
        value_5 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_4, "fiber", True)
        value_6 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "undefined", True, True)
        value_7 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_5, value_6, True)
        value_8 = value_7
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_8,))
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_2, value_9, True)
        value_11 = local_t2p_l310_3975a271aa_0
        def value_12():
            def invoke(argument0):
                return unit_cfff9b7372dd.fn_packages_client_web_src_boot_client_ts_t_239230b551(state, _Cell(argument0))
            def clone():
                return value_12()
            return _Function(unit_cfff9b7372dd.fn_packages_client_web_src_boot_client_ts_t_239230b551, invoke, clone, state._function_code(unit_cfff9b7372dd.fn_packages_client_web_src_boot_client_ts_t_239230b551), (state, ))
        value_13 = value_12()
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_11, value_13, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_a8c8432b4d = False
def fn_packages_client_web_src_boot_client_ts_t_a8c8432b4d(state, local_t2p_l317_421895d534_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_a8c8432b4d"
    if not _by_value:
        local_t2p_l317_421895d534_0 = local_t2p_l317_421895d534_0._value if not local_t2p_l317_421895d534_0._state else local_t2p_l317_421895d534_0.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_a8c8432b4d, unit_a28d0c353178, unit_cfff9b7372dd
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_a8c8432b4d:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_f as unit_cfff9b7372dd
        _linked_fn_packages_client_web_src_boot_client_ts_t_a8c8432b4d = True
    try:
        value_2 = local_t2p_l317_421895d534_0
        value_3 = local_t2p_l317_421895d534_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_3, True)
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncBeginForOf_17608__7ca99ba829(state, value_2, value_4, "", True)
        value_6 = local_t2p_l317_421895d534_0
        def value_7():
            def invoke(argument0):
                return unit_cfff9b7372dd.fn_packages_client_web_src_boot_client_ts_t_661857332d(state, _Cell(argument0))
            def clone():
                return value_7()
            return _Function(unit_cfff9b7372dd.fn_packages_client_web_src_boot_client_ts_t_661857332d, invoke, clone, state._function_code(unit_cfff9b7372dd.fn_packages_client_web_src_boot_client_ts_t_661857332d), (state, ))
        value_8 = value_7()
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_8, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_c768377f6c = False
def fn_packages_client_web_src_boot_client_ts_t_c768377f6c(state, local_t2p_l323_ed570822ba_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_c768377f6c"
    if not _by_value:
        local_t2p_l323_ed570822ba_0 = local_t2p_l323_ed570822ba_0._value if not local_t2p_l323_ed570822ba_0._state else local_t2p_l323_ed570822ba_0.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_c768377f6c, unit_a28d0c353178, unit_ea5f73aae547
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_c768377f6c:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_3 as unit_ea5f73aae547
        _linked_fn_packages_client_web_src_boot_client_ts_t_c768377f6c = True
    try:
        value_2 = local_t2p_l323_ed570822ba_0
        value_3 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_2, "entry_4546", "entry", False, True)
        value_4 = local_t2p_l323_ed570822ba_0
        def value_5():
            def invoke(argument0):
                return unit_ea5f73aae547.fn_packages_client_web_src_boot_client_ts_t_a5d5ee7631(state, _Cell(argument0))
            def clone():
                return value_5()
            return _Function(unit_ea5f73aae547.fn_packages_client_web_src_boot_client_ts_t_a5d5ee7631, invoke, clone, state._function_code(unit_ea5f73aae547.fn_packages_client_web_src_boot_client_ts_t_a5d5ee7631), (state, ))
        value_6 = value_5()
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_4, value_6, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_af5d42c7d2 = False
def fn_packages_client_web_src_boot_client_ts_t_af5d42c7d2(state, local_t2p_l327_e6eb69a503_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_af5d42c7d2"
    if not _by_value:
        local_t2p_l327_e6eb69a503_0 = local_t2p_l327_e6eb69a503_0._value if not local_t2p_l327_e6eb69a503_0._state else local_t2p_l327_e6eb69a503_0.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_af5d42c7d2, unit_a28d0c353178, unit_ea5f73aae547
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_af5d42c7d2:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_3 as unit_ea5f73aae547
        _linked_fn_packages_client_web_src_boot_client_ts_t_af5d42c7d2 = True
    try:
        value_2 = local_t2p_l327_e6eb69a503_0
        value_3 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_2, "failures_4483", "failures", False, True)
        value_4 = local_t2p_l327_e6eb69a503_0
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_4, "isRequired_5516", "isRequired", False, True)
        value_6 = local_t2p_l327_e6eb69a503_0
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_6, "required_5599", "required", False, True)
        value_8 = local_t2p_l327_e6eb69a503_0
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_8, "lines_5937", "lines", False, True)
        value_10 = local_t2p_l327_e6eb69a503_0
        def value_11():
            def invoke(argument0):
                return unit_ea5f73aae547.fn_packages_client_web_src_boot_client_ts_t_dbc3e0defd(state, _Cell(argument0))
            def clone():
                return value_11()
            return _Function(unit_ea5f73aae547.fn_packages_client_web_src_boot_client_ts_t_dbc3e0defd, invoke, clone, state._function_code(unit_ea5f73aae547.fn_packages_client_web_src_boot_client_ts_t_dbc3e0defd), (state, ))
        value_12 = value_11()
        value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_10, value_12, True)
        return None
    except _Return as returned:
        return returned.value
