# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_packages_client_web_src_boot_ts_t2p_asyn_37b382ab36 = False
def fn_packages_client_web_src_boot_ts_t2p_asyn_37b382ab36(state, local_t2p_l36_817f2a98e4_0, local_t2p_l37_91a9f6584d_1, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_ts_t2p_asyn_37b382ab36"
    if not _by_value:
        local_t2p_l36_817f2a98e4_0 = local_t2p_l36_817f2a98e4_0._value if not local_t2p_l36_817f2a98e4_0._state else local_t2p_l36_817f2a98e4_0.get()
        local_t2p_l37_91a9f6584d_1 = local_t2p_l37_91a9f6584d_1._value if not local_t2p_l37_91a9f6584d_1._state else local_t2p_l37_91a9f6584d_1.get()
    global _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_37b382ab36, unit_a28d0c353178, unit_f5c43983ab44
    if not _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_37b382ab36:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.packages.client.web.src.boot_14a7c3d731.functions import part_d as unit_f5c43983ab44
        _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_37b382ab36 = True
    try:
        value_3 = local_t2p_l37_91a9f6584d_1
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_3, "reason_4884", "reason", True, True)
        value_5 = local_t2p_l37_91a9f6584d_1
        value_6 = local_t2p_l36_817f2a98e4_0
        value_7 = _Cell(value_6)
        def value_8(capture0):
            def invoke(argument1):
                return unit_f5c43983ab44.fn_packages_client_web_src_boot_ts_t2p_asyn_2766dd443e(state, capture0, _Cell(argument1))
            def clone():
                value_9 = capture0._value if not capture0._state else capture0.get()
                value_10 = _Cell(value_9)
                return value_8(value_10)
            return _Function(unit_f5c43983ab44.fn_packages_client_web_src_boot_ts_t2p_asyn_2766dd443e, invoke, clone, state._function_code(unit_f5c43983ab44.fn_packages_client_web_src_boot_ts_t2p_asyn_2766dd443e), (state, capture0,))
        value_11 = value_8(value_7)
        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_5, value_11, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_ts_t2p_asyn_1f1015c0be = False
def fn_packages_client_web_src_boot_ts_t2p_asyn_1f1015c0be(state, local_t2p_l50_a93244f920_0, local_t2p_l51_495981ac44_1, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_ts_t2p_asyn_1f1015c0be"
    if not _by_value:
        local_t2p_l50_a93244f920_0 = local_t2p_l50_a93244f920_0._value if not local_t2p_l50_a93244f920_0._state else local_t2p_l50_a93244f920_0.get()
        local_t2p_l51_495981ac44_1 = local_t2p_l51_495981ac44_1._value if not local_t2p_l51_495981ac44_1._state else local_t2p_l51_495981ac44_1.get()
    global _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_1f1015c0be, unit_86eb62d5ffa7, unit_a28d0c353178
    if not _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_1f1015c0be:
        from harness._translated.units.packages.client.web.src.boot_14a7c3d731.functions import part_8 as unit_86eb62d5ffa7
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_1f1015c0be = True
    try:
        value_3 = local_t2p_l51_495981ac44_1
        value_4 = local_t2p_l51_495981ac44_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = local_t2p_l50_a93244f920_0
        value_7 = _Cell(value_6)
        def value_8(capture0):
            def invoke(argument1):
                return unit_86eb62d5ffa7.fn_packages_client_web_src_boot_ts_t2p_asyn_667d9919f3(state, capture0, _Cell(argument1))
            def clone():
                value_9 = capture0._value if not capture0._state else capture0.get()
                value_10 = _Cell(value_9)
                return value_8(value_10)
            return _Function(unit_86eb62d5ffa7.fn_packages_client_web_src_boot_ts_t2p_asyn_667d9919f3, invoke, clone, state._function_code(unit_86eb62d5ffa7.fn_packages_client_web_src_boot_ts_t2p_asyn_667d9919f3), (state, capture0,))
        value_11 = value_8(value_7)
        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_3, value_5, value_11, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_ts_t2p_call_021dc8942e = False
def fn_packages_client_web_src_boot_ts_t2p_call_021dc8942e(state, local_t2p_l63_db453540ac_0, local_t2p_l64_adcd6ff785_1, local_t2p_l65_f9c133897b_2, local_t2p_l66_5e235f308e_3, local_t2p_l67_c324e1f797_4, local_t2p_l68_7c1e8a52bd_5, _by_value=False):
    "Generated function: fn_packages_client_web_src_boot_ts_t2p_call_021dc8942e"
    if not _by_value:
        local_t2p_l63_db453540ac_0 = local_t2p_l63_db453540ac_0._value if not local_t2p_l63_db453540ac_0._state else local_t2p_l63_db453540ac_0.get()
        local_t2p_l64_adcd6ff785_1 = local_t2p_l64_adcd6ff785_1._value if not local_t2p_l64_adcd6ff785_1._state else local_t2p_l64_adcd6ff785_1.get()
        local_t2p_l65_f9c133897b_2 = local_t2p_l65_f9c133897b_2._value if not local_t2p_l65_f9c133897b_2._state else local_t2p_l65_f9c133897b_2.get()
        local_t2p_l66_5e235f308e_3 = local_t2p_l66_5e235f308e_3._value if not local_t2p_l66_5e235f308e_3._state else local_t2p_l66_5e235f308e_3.get()
        local_t2p_l68_7c1e8a52bd_5 = local_t2p_l68_7c1e8a52bd_5._value if not local_t2p_l68_7c1e8a52bd_5._state else local_t2p_l68_7c1e8a52bd_5.get()
    global _linked_fn_packages_client_web_src_boot_ts_t2p_call_021dc8942e, unit_51fda80c043a, unit_de94e0138970
    if not _linked_fn_packages_client_web_src_boot_ts_t2p_call_021dc8942e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.packages.client.web.src.boot_14a7c3d731.functions import part_6 as unit_de94e0138970
        _linked_fn_packages_client_web_src_boot_ts_t2p_call_021dc8942e = True
    try:
        value_7 = local_t2p_l63_db453540ac_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l64_adcd6ff785_1
        value_10 = local_t2p_l68_7c1e8a52bd_5
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l65_f9c133897b_2
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l66_5e235f308e_3
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l68_7c1e8a52bd_5
        value_17 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_16, 0.0, True)
        value_18 = local_t2p_l68_7c1e8a52bd_5
        value_19 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_18, 1.0, True)
        value_20 = unit_de94e0138970.fn_packages_client_web_src_boot_ts_t2p_fn_4_85efb9ffe3(state, value_8, value_9, value_11, value_13, value_15, value_17, value_19, True)
        return value_20
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_ts_t2p_asyn_39e825005d = False
def fn_packages_client_web_src_boot_ts_t2p_asyn_39e825005d(state, local_t2p_l83_8862fa430a_0, local_t2p_l84_b80febd6a6_1, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_ts_t2p_asyn_39e825005d"
    if not _by_value:
        local_t2p_l83_8862fa430a_0 = local_t2p_l83_8862fa430a_0._value if not local_t2p_l83_8862fa430a_0._state else local_t2p_l83_8862fa430a_0.get()
        local_t2p_l84_b80febd6a6_1 = local_t2p_l84_b80febd6a6_1._value if not local_t2p_l84_b80febd6a6_1._state else local_t2p_l84_b80febd6a6_1.get()
    global _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_39e825005d, unit_4d89f1d7a209, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_dea920580024
    if not _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_39e825005d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.packages.client.web.src.boot_14a7c3d731.functions import part_4 as unit_dea920580024
        _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_39e825005d = True
    try:
        value_3 = local_t2p_l84_b80febd6a6_1
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_3, True)
        local_t2p_l85_d19e62c43f_4 = value_4
        value_6 = "ctx"
        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_6,))
        local_t2p_l86_e42fdd540d_7 = value_7
        value_9 = local_t2p_l84_b80febd6a6_1
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_9, "ctx_3980", True)
        local_t2p_l87_b8501ed3b0_10 = value_10
        value_12 = local_t2p_l85_d19e62c43f_4
        value_13 = local_t2p_l86_e42fdd540d_7
        value_14 = local_t2p_l87_b8501ed3b0_10
        value_15 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_12, value_13, value_14, True, True)
        value_16 = local_t2p_l87_b8501ed3b0_10
        value_17 = value_16
        value_18 = value_17
        value_19 = local_t2p_l84_b80febd6a6_1
        value_20 = local_t2p_l83_8862fa430a_0
        value_21 = _Cell(value_20)
        def value_22(capture0):
            def invoke(argument1):
                return unit_dea920580024.fn_packages_client_web_src_boot_ts_t2p_asyn_a7e2b6bc90(state, capture0, _Cell(argument1))
            def clone():
                value_23 = capture0._value if not capture0._state else capture0.get()
                value_24 = _Cell(value_23)
                return value_22(value_24)
            return _Function(unit_dea920580024.fn_packages_client_web_src_boot_ts_t2p_asyn_a7e2b6bc90, invoke, clone, state._function_code(unit_dea920580024.fn_packages_client_web_src_boot_ts_t2p_asyn_a7e2b6bc90), (state, capture0,))
        value_25 = value_22(value_21)
        value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_19, value_25, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_ts_t2p_asyn_8cdf0f2836 = False
def fn_packages_client_web_src_boot_ts_t2p_asyn_8cdf0f2836(state, local_t2p_l127_ca7e0756c7_0, local_t2p_l128_3a025aedb1_1, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_ts_t2p_asyn_8cdf0f2836"
    if not _by_value:
        local_t2p_l127_ca7e0756c7_0 = local_t2p_l127_ca7e0756c7_0._value if not local_t2p_l127_ca7e0756c7_0._state else local_t2p_l127_ca7e0756c7_0.get()
        local_t2p_l128_3a025aedb1_1 = local_t2p_l128_3a025aedb1_1._value if not local_t2p_l128_3a025aedb1_1._state else local_t2p_l128_3a025aedb1_1.get()
    global _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_8cdf0f2836, unit_a28d0c353178, unit_ff604e797b52
    if not _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_8cdf0f2836:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.packages.client.web.src.boot_14a7c3d731.functions import part_7 as unit_ff604e797b52
        _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_8cdf0f2836 = True
    try:
        value_3 = local_t2p_l128_3a025aedb1_1
        value_4 = local_t2p_l128_3a025aedb1_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_3, "transport_3349", value_5, True)
        value_7 = local_t2p_l128_3a025aedb1_1
        value_8 = local_t2p_l127_ca7e0756c7_0
        value_9 = _Cell(value_8)
        def value_10(capture0):
            def invoke(argument1):
                return unit_ff604e797b52.fn_packages_client_web_src_boot_ts_t2p_asyn_534c80f074(state, capture0, _Cell(argument1))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _Cell(value_11)
                return value_10(value_12)
            return _Function(unit_ff604e797b52.fn_packages_client_web_src_boot_ts_t2p_asyn_534c80f074, invoke, clone, state._function_code(unit_ff604e797b52.fn_packages_client_web_src_boot_ts_t2p_asyn_534c80f074), (state, capture0,))
        value_13 = value_10(value_9)
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_13, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_ts_t2p_asyn_298c30374d = False
def fn_packages_client_web_src_boot_ts_t2p_asyn_298c30374d(state, local_t2p_l172_329f1406cf_0, local_t2p_l173_06567c6827_1, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_ts_t2p_asyn_298c30374d"
    if not _by_value:
        local_t2p_l172_329f1406cf_0 = local_t2p_l172_329f1406cf_0._value if not local_t2p_l172_329f1406cf_0._state else local_t2p_l172_329f1406cf_0.get()
        local_t2p_l173_06567c6827_1 = local_t2p_l173_06567c6827_1._value if not local_t2p_l173_06567c6827_1._state else local_t2p_l173_06567c6827_1.get()
    global _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_298c30374d, unit_4dbcdaf8949f, unit_a28d0c353178
    if not _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_298c30374d:
        from harness._translated.units.packages.client.web.src.boot_14a7c3d731.functions import part_a as unit_4dbcdaf8949f
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_298c30374d = True
    try:
        value_3 = local_t2p_l173_06567c6827_1
        value_4 = local_t2p_l172_329f1406cf_0
        value_5 = _Cell(value_4)
        def value_6(capture0):
            def invoke(argument1):
                return unit_4dbcdaf8949f.fn_packages_client_web_src_boot_ts_t2p_asyn_827c21fd0f(state, capture0, _Cell(argument1))
            def clone():
                value_7 = capture0._value if not capture0._state else capture0.get()
                value_8 = _Cell(value_7)
                return value_6(value_8)
            return _Function(unit_4dbcdaf8949f.fn_packages_client_web_src_boot_ts_t2p_asyn_827c21fd0f, invoke, clone, state._function_code(unit_4dbcdaf8949f.fn_packages_client_web_src_boot_ts_t2p_asyn_827c21fd0f), (state, capture0,))
        value_9 = value_6(value_5)
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncLeave_14039____2c311d4235(state, value_3, value_9, 0.0, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_ts_t2p_asyn_e06b5065eb = False
def fn_packages_client_web_src_boot_ts_t2p_asyn_e06b5065eb(state, local_t2p_l178_3fae759af4_0, local_t2p_l179_3f91bb9e57_1, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_ts_t2p_asyn_e06b5065eb"
    if not _by_value:
        local_t2p_l179_3f91bb9e57_1 = local_t2p_l179_3f91bb9e57_1._value if not local_t2p_l179_3f91bb9e57_1._state else local_t2p_l179_3f91bb9e57_1.get()
    global _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_e06b5065eb, unit_a28d0c353178
    if not _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_e06b5065eb:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_e06b5065eb = True
    try:
        value_3 = local_t2p_l179_3f91bb9e57_1
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncEndFinally_20493__6d443c59dc(state, value_3, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_ts_t2p_asyn_eb1f9d811b = False
def fn_packages_client_web_src_boot_ts_t2p_asyn_eb1f9d811b(state, local_t2p_l215_d22d0faa12_0, local_t2p_l216_8c17a7d239_1, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_ts_t2p_asyn_eb1f9d811b"
    if not _by_value:
        local_t2p_l215_d22d0faa12_0 = local_t2p_l215_d22d0faa12_0._value if not local_t2p_l215_d22d0faa12_0._state else local_t2p_l215_d22d0faa12_0.get()
        local_t2p_l216_8c17a7d239_1 = local_t2p_l216_8c17a7d239_1._value if not local_t2p_l216_8c17a7d239_1._state else local_t2p_l216_8c17a7d239_1.get()
    global _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_eb1f9d811b, unit_a28d0c353178, unit_dea920580024
    if not _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_eb1f9d811b:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.packages.client.web.src.boot_14a7c3d731.functions import part_4 as unit_dea920580024
        _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_eb1f9d811b = True
    try:
        value_3 = local_t2p_l216_8c17a7d239_1
        value_4 = local_t2p_l215_d22d0faa12_0
        value_5 = _Cell(value_4)
        def value_6(capture0):
            def invoke(argument1):
                return unit_dea920580024.fn_packages_client_web_src_boot_ts_t2p_asyn_8729da886a(state, capture0, _Cell(argument1))
            def clone():
                value_7 = capture0._value if not capture0._state else capture0.get()
                value_8 = _Cell(value_7)
                return value_6(value_8)
            return _Function(unit_dea920580024.fn_packages_client_web_src_boot_ts_t2p_asyn_8729da886a, invoke, clone, state._function_code(unit_dea920580024.fn_packages_client_web_src_boot_ts_t2p_asyn_8729da886a), (state, capture0,))
        value_9 = value_6(value_5)
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_3, value_9, True)
        return None
    except _Return as returned:
        return returned.value
