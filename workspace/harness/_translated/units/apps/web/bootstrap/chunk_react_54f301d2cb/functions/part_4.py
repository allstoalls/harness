# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_chunk_react_mjs_t2p_call_6307____779d7edca9 = False
def fn_chunk_react_mjs_t2p_call_6307____779d7edca9(state, local_t2p_l415_301f0c8f2d_0, local_t2p_l416_80449e707c_1, local_t2p_l417_d86c330bbb_2, local_t2p_l418_86f5d81ddc_3, local_t2p_l419_2e543eb58d_4, _by_value=False):
    "Generated function: fn_chunk_react_mjs_t2p_call_6307____779d7edca9"
    if not _by_value:
        local_t2p_l415_301f0c8f2d_0 = local_t2p_l415_301f0c8f2d_0._value if not local_t2p_l415_301f0c8f2d_0._state else local_t2p_l415_301f0c8f2d_0.get()
        local_t2p_l416_80449e707c_1 = local_t2p_l416_80449e707c_1._value if not local_t2p_l416_80449e707c_1._state else local_t2p_l416_80449e707c_1.get()
        local_t2p_l417_d86c330bbb_2 = local_t2p_l417_d86c330bbb_2._value if not local_t2p_l417_d86c330bbb_2._state else local_t2p_l417_d86c330bbb_2.get()
        local_t2p_l418_86f5d81ddc_3 = local_t2p_l418_86f5d81ddc_3._value if not local_t2p_l418_86f5d81ddc_3._state else local_t2p_l418_86f5d81ddc_3.get()
        local_t2p_l419_2e543eb58d_4 = local_t2p_l419_2e543eb58d_4._value if not local_t2p_l419_2e543eb58d_4._state else local_t2p_l419_2e543eb58d_4.get()
    global _linked_fn_chunk_react_mjs_t2p_call_6307____779d7edca9, unit_32c13d1df817, unit_51fda80c043a
    if not _linked_fn_chunk_react_mjs_t2p_call_6307____779d7edca9:
        from harness._translated.units.apps.web.bootstrap.chunk_react_54f301d2cb.functions import part_6 as unit_32c13d1df817
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_chunk_react_mjs_t2p_call_6307____779d7edca9 = True
    try:
        value_6 = local_t2p_l415_301f0c8f2d_0
        value_7 = local_t2p_l419_2e543eb58d_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l416_80449e707c_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l417_d86c330bbb_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l418_86f5d81ddc_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l419_2e543eb58d_4
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 0.0, True)
        value_17 = local_t2p_l419_2e543eb58d_4
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 1.0, True)
        value_19 = local_t2p_l419_2e543eb58d_4
        value_20 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_19, 2.0, True)
        value_21 = unit_32c13d1df817.fn_chunk_react_mjs_t2p_fn_6307____94f5780143(state, value_6, value_8, value_10, value_12, value_14, value_16, value_18, value_20, True)
        return value_21
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_mjs_t2p_call_6628____29e7a85616 = False
def fn_chunk_react_mjs_t2p_call_6628____29e7a85616(state, local_t2p_l441_8510a59661_0, local_t2p_l442_981916214f_1, local_t2p_l443_7cdff1acde_2, local_t2p_l444_0c7325cf67_3, local_t2p_l445_8af2c7bced_4, local_t2p_l446_a340583acc_5, _by_value=False):
    "Generated function: fn_chunk_react_mjs_t2p_call_6628____29e7a85616"
    if not _by_value:
        local_t2p_l441_8510a59661_0 = local_t2p_l441_8510a59661_0._value if not local_t2p_l441_8510a59661_0._state else local_t2p_l441_8510a59661_0.get()
        local_t2p_l442_981916214f_1 = local_t2p_l442_981916214f_1._value if not local_t2p_l442_981916214f_1._state else local_t2p_l442_981916214f_1.get()
        local_t2p_l443_7cdff1acde_2 = local_t2p_l443_7cdff1acde_2._value if not local_t2p_l443_7cdff1acde_2._state else local_t2p_l443_7cdff1acde_2.get()
        local_t2p_l444_0c7325cf67_3 = local_t2p_l444_0c7325cf67_3._value if not local_t2p_l444_0c7325cf67_3._state else local_t2p_l444_0c7325cf67_3.get()
        local_t2p_l445_8af2c7bced_4 = local_t2p_l445_8af2c7bced_4._value if not local_t2p_l445_8af2c7bced_4._state else local_t2p_l445_8af2c7bced_4.get()
        local_t2p_l446_a340583acc_5 = local_t2p_l446_a340583acc_5._value if not local_t2p_l446_a340583acc_5._state else local_t2p_l446_a340583acc_5.get()
    global _linked_fn_chunk_react_mjs_t2p_call_6628____29e7a85616, unit_51fda80c043a, unit_caee31b77d92
    if not _linked_fn_chunk_react_mjs_t2p_call_6628____29e7a85616:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.apps.web.bootstrap.chunk_react_54f301d2cb.functions import part_d as unit_caee31b77d92
        _linked_fn_chunk_react_mjs_t2p_call_6628____29e7a85616 = True
    try:
        value_7 = local_t2p_l441_8510a59661_0
        value_8 = local_t2p_l442_981916214f_1
        value_9 = local_t2p_l446_a340583acc_5
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l443_7cdff1acde_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l444_0c7325cf67_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l445_8af2c7bced_4
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l446_a340583acc_5
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 0.0, True)
        value_19 = unit_caee31b77d92.fn_chunk_react_mjs_t2p_fn_6628____c9aa95947b(state, value_7, value_8, value_10, value_12, value_14, value_16, value_18, True)
        return value_19
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_mjs_t2p_fn_11633____eb4aee5623 = False
def fn_chunk_react_mjs_t2p_fn_11633____eb4aee5623(state, local_t2p_l934_aad8be63d6_0, local_t2p_l935_a115a2bb49_1, local_t2p_l936_06c9f58fca_2, local_t2p_l937_05a72c8605_3):
    "Generated function: fn_chunk_react_mjs_t2p_fn_11633____eb4aee5623"
    global _linked_fn_chunk_react_mjs_t2p_fn_11633____eb4aee5623, unit_232313f05355, unit_7b3fe7ddb961, unit_d79bc5f7d0bd
    if not _linked_fn_chunk_react_mjs_t2p_fn_11633____eb4aee5623:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_chunk_react_mjs_t2p_fn_11633____eb4aee5623 = True
    try:
        value_5 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l938_4acf75f896_5 = value_5
        value_7 = local_t2p_l938_4acf75f896_5
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        value_9 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_7, "current", value_8, True)
        value_10 = local_t2p_l938_4acf75f896_5
        value_11 = value_10
        return value_11
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_12
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_mjs_t2p_call_14146____bd61911a0f = False
def fn_chunk_react_mjs_t2p_call_14146____bd61911a0f(state, local_t2p_l1559_4bd30f882e_0, local_t2p_l1560_43509ccb20_1, local_t2p_l1561_edcb7472f4_2, local_t2p_l1562_371ed14b4b_3, local_t2p_l1563_0b31a137e5_4, _by_value=False):
    "Generated function: fn_chunk_react_mjs_t2p_call_14146____bd61911a0f"
    if not _by_value:
        local_t2p_l1559_4bd30f882e_0 = local_t2p_l1559_4bd30f882e_0._value if not local_t2p_l1559_4bd30f882e_0._state else local_t2p_l1559_4bd30f882e_0.get()
        local_t2p_l1560_43509ccb20_1 = local_t2p_l1560_43509ccb20_1._value if not local_t2p_l1560_43509ccb20_1._state else local_t2p_l1560_43509ccb20_1.get()
        local_t2p_l1561_edcb7472f4_2 = local_t2p_l1561_edcb7472f4_2._value if not local_t2p_l1561_edcb7472f4_2._state else local_t2p_l1561_edcb7472f4_2.get()
        local_t2p_l1563_0b31a137e5_4 = local_t2p_l1563_0b31a137e5_4._value if not local_t2p_l1563_0b31a137e5_4._state else local_t2p_l1563_0b31a137e5_4.get()
    global _linked_fn_chunk_react_mjs_t2p_call_14146____bd61911a0f, unit_51fda80c043a, unit_bf63f832f1f1
    if not _linked_fn_chunk_react_mjs_t2p_call_14146____bd61911a0f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.apps.web.bootstrap.chunk_react_54f301d2cb.functions import part_2 as unit_bf63f832f1f1
        _linked_fn_chunk_react_mjs_t2p_call_14146____bd61911a0f = True
    try:
        value_6 = local_t2p_l1559_4bd30f882e_0
        value_7 = local_t2p_l1563_0b31a137e5_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1560_43509ccb20_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1561_edcb7472f4_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l1563_0b31a137e5_4
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l1563_0b31a137e5_4
        value_17 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_16, 1.0, True)
        value_18 = unit_bf63f832f1f1.fn_chunk_react_mjs_t2p_fn_14146____ecc4725570(state, value_6, value_8, value_10, value_12, value_15, value_17, True)
        return value_18
        return None
    except _Return as returned:
        return returned.value
