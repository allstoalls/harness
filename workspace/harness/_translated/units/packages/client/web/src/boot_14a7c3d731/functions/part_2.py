# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_packages_client_web_src_boot_ts_t2p_asyn_3a90143847 = False
def fn_packages_client_web_src_boot_ts_t2p_asyn_3a90143847(state, local_t2p_l32_adacdc6612_0, local_t2p_l33_2273933e52_1, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_ts_t2p_asyn_3a90143847"
    if not _by_value:
        local_t2p_l32_adacdc6612_0 = local_t2p_l32_adacdc6612_0._value if not local_t2p_l32_adacdc6612_0._state else local_t2p_l32_adacdc6612_0.get()
        local_t2p_l33_2273933e52_1 = local_t2p_l33_2273933e52_1._value if not local_t2p_l33_2273933e52_1._state else local_t2p_l33_2273933e52_1.get()
    global _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_3a90143847, unit_86eb62d5ffa7, unit_a28d0c353178
    if not _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_3a90143847:
        from harness._translated.units.packages.client.web.src.boot_14a7c3d731.functions import part_8 as unit_86eb62d5ffa7
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_3a90143847 = True
    try:
        value_3 = local_t2p_l33_2273933e52_1
        value_4 = local_t2p_l32_adacdc6612_0
        value_5 = _Cell(value_4)
        def value_6(capture0):
            def invoke(argument1):
                return unit_86eb62d5ffa7.fn_packages_client_web_src_boot_ts_t2p_asyn_4e046048f7(state, capture0, _Cell(argument1))
            def clone():
                value_7 = capture0._value if not capture0._state else capture0.get()
                value_8 = _Cell(value_7)
                return value_6(value_8)
            return _Function(unit_86eb62d5ffa7.fn_packages_client_web_src_boot_ts_t2p_asyn_4e046048f7, invoke, clone, state._function_code(unit_86eb62d5ffa7.fn_packages_client_web_src_boot_ts_t2p_asyn_4e046048f7), (state, capture0,))
        value_9 = value_6(value_5)
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_3, value_9, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_ts_t2p_asyn_fce5ccecad = False
def fn_packages_client_web_src_boot_ts_t2p_asyn_fce5ccecad(state, local_t2p_l129_56603719a4_0, local_t2p_l130_57da4bd172_1, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_ts_t2p_asyn_fce5ccecad"
    if not _by_value:
        local_t2p_l129_56603719a4_0 = local_t2p_l129_56603719a4_0._value if not local_t2p_l129_56603719a4_0._state else local_t2p_l129_56603719a4_0.get()
        local_t2p_l130_57da4bd172_1 = local_t2p_l130_57da4bd172_1._value if not local_t2p_l130_57da4bd172_1._state else local_t2p_l130_57da4bd172_1.get()
    global _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_fce5ccecad, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_f1f35b87b8a3
    if not _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_fce5ccecad:
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from harness._translated.units.packages.client.web.src.boot_14a7c3d731.functions import part_b as unit_f1f35b87b8a3
        _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_fce5ccecad = True
    try:
        value_3 = local_t2p_l130_57da4bd172_1
        value_4 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "globalThis", True, True)
        value_5 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_4, "__DSH_TRANSPORT__", True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_5, True)
        value_7 = local_t2p_l130_57da4bd172_1
        value_8 = local_t2p_l129_56603719a4_0
        value_9 = _Cell(value_8)
        def value_10(capture0):
            def invoke(argument1):
                return unit_f1f35b87b8a3.fn_packages_client_web_src_boot_ts_t2p_asyn_8cdf0f2836(state, capture0, _Cell(argument1))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _Cell(value_11)
                return value_10(value_12)
            return _Function(unit_f1f35b87b8a3.fn_packages_client_web_src_boot_ts_t2p_asyn_8cdf0f2836, invoke, clone, state._function_code(unit_f1f35b87b8a3.fn_packages_client_web_src_boot_ts_t2p_asyn_8cdf0f2836), (state, capture0,))
        value_13 = value_10(value_9)
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_13, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_ts_t2p_asyn_5399efd770 = False
def fn_packages_client_web_src_boot_ts_t2p_asyn_5399efd770(state, local_t2p_l138_ca7e7b6362_0, local_t2p_l139_5521bc3a57_1, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_ts_t2p_asyn_5399efd770"
    if not _by_value:
        local_t2p_l138_ca7e7b6362_0 = local_t2p_l138_ca7e7b6362_0._value if not local_t2p_l138_ca7e7b6362_0._state else local_t2p_l138_ca7e7b6362_0.get()
        local_t2p_l139_5521bc3a57_1 = local_t2p_l139_5521bc3a57_1._value if not local_t2p_l139_5521bc3a57_1._state else local_t2p_l139_5521bc3a57_1.get()
    global _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_5399efd770, unit_a28d0c353178, unit_a3f5c78ce292, unit_fd3dd3c1d566
    if not _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_5399efd770:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from harness._translated.units.packages.client.web.src.boot_14a7c3d731.functions import part_c as unit_fd3dd3c1d566
        _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_5399efd770 = True
    try:
        value_3 = local_t2p_l139_5521bc3a57_1
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_3, True)
        value_5 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_4, True)
        if value_5:
            value_6 = local_t2p_l139_5521bc3a57_1
            value_7 = local_t2p_l138_ca7e7b6362_0
            value_8 = _Cell(value_7)
            def value_9(capture0):
                def invoke(argument1):
                    return unit_fd3dd3c1d566.fn_packages_client_web_src_boot_ts_t2p_asyn_b8d7d70265(state, capture0, _Cell(argument1))
                def clone():
                    value_10 = capture0._value if not capture0._state else capture0.get()
                    value_11 = _Cell(value_10)
                    return value_9(value_11)
                return _Function(unit_fd3dd3c1d566.fn_packages_client_web_src_boot_ts_t2p_asyn_b8d7d70265, invoke, clone, state._function_code(unit_fd3dd3c1d566.fn_packages_client_web_src_boot_ts_t2p_asyn_b8d7d70265), (state, capture0,))
            value_12 = value_9(value_8)
            value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_12, True)
        else:
            value_14 = local_t2p_l139_5521bc3a57_1
            value_15 = local_t2p_l138_ca7e7b6362_0
            value_16 = _Cell(value_15)
            def value_17(capture0):
                def invoke(argument1):
                    return fn_packages_client_web_src_boot_ts_t2p_asyn_fce5ccecad(state, capture0, _Cell(argument1))
                def clone():
                    value_18 = capture0._value if not capture0._state else capture0.get()
                    value_19 = _Cell(value_18)
                    return value_17(value_19)
                return _Function(fn_packages_client_web_src_boot_ts_t2p_asyn_fce5ccecad, invoke, clone, state._function_code(fn_packages_client_web_src_boot_ts_t2p_asyn_fce5ccecad), (state, capture0,))
            value_20 = value_17(value_16)
            value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_14, value_20, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_ts_t2p_asyn_05832ef7cc = False
def fn_packages_client_web_src_boot_ts_t2p_asyn_05832ef7cc(state, local_t2p_l165_e9f40e69ab_0, local_t2p_l166_17780fbaaa_1, local_t2p_l167_539316a31d_2, _by_value=False):
    "Generated function: fn_packages_client_web_src_boot_ts_t2p_asyn_05832ef7cc"
    if not _by_value:
        local_t2p_l165_e9f40e69ab_0 = local_t2p_l165_e9f40e69ab_0._value if not local_t2p_l165_e9f40e69ab_0._state else local_t2p_l165_e9f40e69ab_0.get()
        local_t2p_l166_17780fbaaa_1 = local_t2p_l166_17780fbaaa_1._value if not local_t2p_l166_17780fbaaa_1._state else local_t2p_l166_17780fbaaa_1.get()
        local_t2p_l167_539316a31d_2 = local_t2p_l167_539316a31d_2._value if not local_t2p_l167_539316a31d_2._state else local_t2p_l167_539316a31d_2.get()
    global _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_05832ef7cc, unit_51fda80c043a, unit_9d21cac6e44f, unit_a28d0c353178
    if not _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_05832ef7cc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.packages.client.web.src.boot_14a7c3d731.functions import part_0 as unit_9d21cac6e44f
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_05832ef7cc = True
    try:
        value_4 = local_t2p_l166_17780fbaaa_1
        value_5 = local_t2p_l167_539316a31d_2
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCreateCall_4046___db38678a25(state, value_4, value_5, True)
        local_t2p_l168_b0cb593167_6 = value_6
        value_8 = None
        try:
            try:
                value_10 = local_t2p_l168_b0cb593167_6
                value_11 = local_t2p_l167_539316a31d_2
                value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
                value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, value_10, "@t2:async:2099:2136:parameterInput", value_12, True)
                value_14 = local_t2p_l168_b0cb593167_6
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_14, "onFailure_2099", "onFailure", True, True)
                value_16 = local_t2p_l168_b0cb593167_6
                value_17 = local_t2p_l165_e9f40e69ab_0
                value_18 = _Cell(value_17)
                def value_19(capture0):
                    def invoke(argument1):
                        return unit_9d21cac6e44f.fn_packages_client_web_src_boot_ts_t2p_asyn_9dc60204a1(state, capture0, _Cell(argument1))
                    def clone():
                        value_20 = capture0._value if not capture0._state else capture0.get()
                        value_21 = _Cell(value_20)
                        return value_19(value_21)
                    return _Function(unit_9d21cac6e44f.fn_packages_client_web_src_boot_ts_t2p_asyn_9dc60204a1, invoke, clone, state._function_code(unit_9d21cac6e44f.fn_packages_client_web_src_boot_ts_t2p_asyn_9dc60204a1), (state, capture0,))
                value_22 = value_19(value_18)
                value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncStart_22679____71b9adcd91(state, value_16, value_22, True)
                raise _Return(value_23)
            except _Thrown as value_9:
                if value_9.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l169_cfb1510321_23 = _Cell(value_9.value)
                    value_25 = local_t2p_l168_b0cb593167_6
                    value_26 = local_t2p_l169_cfb1510321_23._value if not local_t2p_l169_cfb1510321_23._state else local_t2p_l169_cfb1510321_23.get()
                    value_27 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67(state, value_25, value_26, True)
                    value_28 = local_t2p_l168_b0cb593167_6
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

_linked_fn_packages_client_web_src_boot_ts_t2p_asyn_ac3f59836a = False
def fn_packages_client_web_src_boot_ts_t2p_asyn_ac3f59836a(state, local_t2p_l197_205f8a75d2_0, local_t2p_l198_da5bf2b888_1, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_ts_t2p_asyn_ac3f59836a"
    if not _by_value:
        local_t2p_l197_205f8a75d2_0 = local_t2p_l197_205f8a75d2_0._value if not local_t2p_l197_205f8a75d2_0._state else local_t2p_l197_205f8a75d2_0.get()
        local_t2p_l198_da5bf2b888_1 = local_t2p_l198_da5bf2b888_1._value if not local_t2p_l198_da5bf2b888_1._state else local_t2p_l198_da5bf2b888_1.get()
    global _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_ac3f59836a, unit_a28d0c353178, unit_b90ca878708d
    if not _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_ac3f59836a:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.packages.client.web.src.boot_14a7c3d731.functions import part_f as unit_b90ca878708d
        _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_ac3f59836a = True
    try:
        value_3 = local_t2p_l198_da5bf2b888_1
        value_4 = local_t2p_l197_205f8a75d2_0
        value_5 = _Cell(value_4)
        def value_6(capture0):
            def invoke(argument1):
                return unit_b90ca878708d.fn_packages_client_web_src_boot_ts_t2p_asyn_4535b29df4(state, capture0, _Cell(argument1))
            def clone():
                value_7 = capture0._value if not capture0._state else capture0.get()
                value_8 = _Cell(value_7)
                return value_6(value_8)
            return _Function(unit_b90ca878708d.fn_packages_client_web_src_boot_ts_t2p_asyn_4535b29df4, invoke, clone, state._function_code(unit_b90ca878708d.fn_packages_client_web_src_boot_ts_t2p_asyn_4535b29df4), (state, capture0,))
        value_9 = value_6(value_5)
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_3, value_9, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_ts_t2p_call_ad53a1b6e1 = False
def fn_packages_client_web_src_boot_ts_t2p_call_ad53a1b6e1(state, local_t2p_l265_b22032509d_0, local_t2p_l266_fee92970db_1, local_t2p_l267_652bd99482_2, local_t2p_l268_7121389634_3, local_t2p_l269_2fffba3d24_4, _by_value=False):
    "Generated function: fn_packages_client_web_src_boot_ts_t2p_call_ad53a1b6e1"
    if not _by_value:
        local_t2p_l265_b22032509d_0 = local_t2p_l265_b22032509d_0._value if not local_t2p_l265_b22032509d_0._state else local_t2p_l265_b22032509d_0.get()
        local_t2p_l266_fee92970db_1 = local_t2p_l266_fee92970db_1._value if not local_t2p_l266_fee92970db_1._state else local_t2p_l266_fee92970db_1.get()
        local_t2p_l267_652bd99482_2 = local_t2p_l267_652bd99482_2._value if not local_t2p_l267_652bd99482_2._state else local_t2p_l267_652bd99482_2.get()
        local_t2p_l269_2fffba3d24_4 = local_t2p_l269_2fffba3d24_4._value if not local_t2p_l269_2fffba3d24_4._state else local_t2p_l269_2fffba3d24_4.get()
    global _linked_fn_packages_client_web_src_boot_ts_t2p_call_ad53a1b6e1, unit_51fda80c043a, unit_de94e0138970
    if not _linked_fn_packages_client_web_src_boot_ts_t2p_call_ad53a1b6e1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.packages.client.web.src.boot_14a7c3d731.functions import part_6 as unit_de94e0138970
        _linked_fn_packages_client_web_src_boot_ts_t2p_call_ad53a1b6e1 = True
    try:
        value_6 = local_t2p_l265_b22032509d_0
        value_7 = _Cell(value_6)
        value_8 = local_t2p_l269_2fffba3d24_4
        value_9 = _Cell(value_8)
        value_10 = local_t2p_l266_fee92970db_1
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l267_652bd99482_2
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l269_2fffba3d24_4
        value_15 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_14, 0.0, True)
        value_16 = _Cell(value_15)
        value_17 = unit_de94e0138970.fn_packages_client_web_src_boot_ts_t2p_fn_5_7ba1776458(state, value_7, value_9, value_11, value_13, value_16)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_ts_t2p_asyn_b0699e6304 = False
def fn_packages_client_web_src_boot_ts_t2p_asyn_b0699e6304(state, local_t2p_l310_3975a271aa_0, local_t2p_l311_53ad2dc0e0_1, local_t2p_l312_ab6f8b126c_2, _by_value=False):
    "Generated function: fn_packages_client_web_src_boot_ts_t2p_asyn_b0699e6304"
    if not _by_value:
        local_t2p_l310_3975a271aa_0 = local_t2p_l310_3975a271aa_0._value if not local_t2p_l310_3975a271aa_0._state else local_t2p_l310_3975a271aa_0.get()
        local_t2p_l311_53ad2dc0e0_1 = local_t2p_l311_53ad2dc0e0_1._value if not local_t2p_l311_53ad2dc0e0_1._state else local_t2p_l311_53ad2dc0e0_1.get()
        local_t2p_l312_ab6f8b126c_2 = local_t2p_l312_ab6f8b126c_2._value if not local_t2p_l312_ab6f8b126c_2._state else local_t2p_l312_ab6f8b126c_2.get()
    global _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_b0699e6304, unit_51fda80c043a, unit_a28d0c353178, unit_b90ca878708d
    if not _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_b0699e6304:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.packages.client.web.src.boot_14a7c3d731.functions import part_f as unit_b90ca878708d
        _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_b0699e6304 = True
    try:
        value_4 = local_t2p_l311_53ad2dc0e0_1
        value_5 = local_t2p_l312_ab6f8b126c_2
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCreateCall_4046___db38678a25(state, value_4, value_5, True)
        local_t2p_l313_f74b5ddcdd_6 = value_6
        value_8 = None
        try:
            try:
                value_10 = local_t2p_l313_f74b5ddcdd_6
                value_11 = local_t2p_l312_ab6f8b126c_2
                value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
                value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, value_10, "@t2:async:5632:5659:parameterInput", value_12, True)
                value_14 = local_t2p_l313_f74b5ddcdd_6
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_14, "modules_5632", "modules", True, True)
                value_16 = local_t2p_l313_f74b5ddcdd_6
                value_17 = local_t2p_l310_3975a271aa_0
                value_18 = _Cell(value_17)
                def value_19(capture0):
                    def invoke(argument1):
                        return unit_b90ca878708d.fn_packages_client_web_src_boot_ts_t2p_asyn_2114c10aae(state, capture0, _Cell(argument1))
                    def clone():
                        value_20 = capture0._value if not capture0._state else capture0.get()
                        value_21 = _Cell(value_20)
                        return value_19(value_21)
                    return _Function(unit_b90ca878708d.fn_packages_client_web_src_boot_ts_t2p_asyn_2114c10aae, invoke, clone, state._function_code(unit_b90ca878708d.fn_packages_client_web_src_boot_ts_t2p_asyn_2114c10aae), (state, capture0,))
                value_22 = value_19(value_18)
                value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncStart_22679____71b9adcd91(state, value_16, value_22, True)
                raise _Return(value_23)
            except _Thrown as value_9:
                if value_9.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l314_1c638b37ab_23 = _Cell(value_9.value)
                    value_25 = local_t2p_l313_f74b5ddcdd_6
                    value_26 = local_t2p_l314_1c638b37ab_23._value if not local_t2p_l314_1c638b37ab_23._state else local_t2p_l314_1c638b37ab_23.get()
                    value_27 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67(state, value_25, value_26, True)
                    value_28 = local_t2p_l313_f74b5ddcdd_6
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

_linked_fn_packages_client_web_src_boot_ts_t2p_modu_10d1f94d41 = False
def fn_packages_client_web_src_boot_ts_t2p_modu_10d1f94d41(state):
    "Generated function: fn_packages_client_web_src_boot_ts_t2p_modu_10d1f94d41"
    global _linked_fn_packages_client_web_src_boot_ts_t2p_modu_10d1f94d41, unit_d92e9b45c96d
    if not _linked_fn_packages_client_web_src_boot_ts_t2p_modu_10d1f94d41:
        from harness._translated.units.packages.client.web.src import boot_14a7c3d731 as unit_d92e9b45c96d
        _linked_fn_packages_client_web_src_boot_ts_t2p_modu_10d1f94d41 = True
    _leaf_result = None
    value_1 = state.global_packages_client_web_src_boot_ts_t2p_modu_3733135614
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result
