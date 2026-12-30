# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_packages_client_web_src_boot_client_ts_b_8b453c0934 = False
def fn_packages_client_web_src_boot_client_ts_b_8b453c0934(state, local_t2p_l1_135d58562b_0, local_t2p_l2_2f5406a576_1, _by_value=False):
    "Generated function: fn_packages_client_web_src_boot_client_ts_b_8b453c0934"
    if not _by_value:
        local_t2p_l1_135d58562b_0 = local_t2p_l1_135d58562b_0._value if not local_t2p_l1_135d58562b_0._state else local_t2p_l1_135d58562b_0.get()
        local_t2p_l2_2f5406a576_1 = local_t2p_l2_2f5406a576_1._value if not local_t2p_l2_2f5406a576_1._state else local_t2p_l2_2f5406a576_1.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_b_8b453c0934, unit_51fda80c043a, unit_a28d0c353178, unit_e5795a3a2abf
    if not _linked_fn_packages_client_web_src_boot_client_ts_b_8b453c0934:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_0 as unit_e5795a3a2abf
        _linked_fn_packages_client_web_src_boot_client_ts_b_8b453c0934 = True
    try:
        value_3 = local_t2p_l1_135d58562b_0
        value_4 = local_t2p_l2_2f5406a576_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCreateCall_4046___db38678a25(state, value_3, value_4, True)
        local_t2p_l3_4724bf89c3_5 = value_5
        value_7 = None
        try:
            try:
                value_9 = local_t2p_l3_4724bf89c3_5
                value_10 = local_t2p_l2_2f5406a576_1
                value_11 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_10, 0.0, True)
                value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, value_9, "@t2:async:2433:2459:parameterInput", value_11, True)
                value_13 = local_t2p_l3_4724bf89c3_5
                value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_13, "options_2433", "options", True, True)
                value_15 = local_t2p_l3_4724bf89c3_5
                def value_16():
                    def invoke(argument0):
                        return unit_e5795a3a2abf.fn_packages_client_web_src_boot_client_ts_t_748f8e9a14(state, _Cell(argument0))
                    def clone():
                        return value_16()
                    return _Function(unit_e5795a3a2abf.fn_packages_client_web_src_boot_client_ts_t_748f8e9a14, invoke, clone, state._function_code(unit_e5795a3a2abf.fn_packages_client_web_src_boot_client_ts_t_748f8e9a14), (state, ))
                value_17 = value_16()
                value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncStart_22679____71b9adcd91(state, value_15, value_17, True)
                raise _Return(value_18)
            except _Thrown as value_8:
                if value_8.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l4_683efe3e44_18 = _Cell(value_8.value)
                    value_20 = local_t2p_l3_4724bf89c3_5
                    value_21 = local_t2p_l4_683efe3e44_18._value if not local_t2p_l4_683efe3e44_18._state else local_t2p_l4_683efe3e44_18.get()
                    value_22 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67(state, value_20, value_21, True)
                    value_23 = local_t2p_l3_4724bf89c3_5
                    value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncResult_8779____c593356314(state, value_23, True)
                    raise _Return(value_24)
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

_linked_fn_packages_client_web_src_boot_client_ts_e_f2ff45ecdc = False
def fn_packages_client_web_src_boot_client_ts_e_f2ff45ecdc(state, local_t2p_l9_48b1474cb7_0, local_t2p_l10_bfb1783f2d_1, local_t2p_l11_3de17e38ad_2, local_t2p_l12_ce5cecb714_3, _by_value=False):
    "Generated function: fn_packages_client_web_src_boot_client_ts_e_f2ff45ecdc"
    if not _by_value:
        local_t2p_l12_ce5cecb714_3 = local_t2p_l12_ce5cecb714_3._value if not local_t2p_l12_ce5cecb714_3._state else local_t2p_l12_ce5cecb714_3.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_e_f2ff45ecdc, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_web_src_boot_client_ts_e_f2ff45ecdc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_web_src_boot_client_ts_e_f2ff45ecdc = True
    try:
        value_5 = local_t2p_l12_ce5cecb714_3
        value_6 = 1.0
        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_6,))
        value_8 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_5, value_7, True)
        value_9 = value_8
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_9,))
        value_11 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_10, True)
        if value_11:
            value_13 = "entry"
            value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_13,))
            value_12 = value_14
        else:
            value_15 = "entries"
            value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_15,))
            value_12 = value_16
        return value_12
        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_ffc436665e = False
def fn_packages_client_web_src_boot_client_ts_t_ffc436665e(state):
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_ffc436665e"
    global _linked_fn_packages_client_web_src_boot_client_ts_t_ffc436665e, unit_680ca2b4839a
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_ffc436665e:
        from harness._translated.units.packages.client.web.src import loader_status_0425777b31 as unit_680ca2b4839a
        _linked_fn_packages_client_web_src_boot_client_ts_t_ffc436665e = True
    _leaf_result = None
    value_1 = state.global_packages_client_web_src_loader_status_ts_e4659bac62
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn_packages_client_web_src_boot_client_ts_t_91897a4321 = False
def fn_packages_client_web_src_boot_client_ts_t_91897a4321(state, local_t2p_l47_e24738c294_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_91897a4321"
    if not _by_value:
        local_t2p_l47_e24738c294_0 = local_t2p_l47_e24738c294_0._value if not local_t2p_l47_e24738c294_0._state else local_t2p_l47_e24738c294_0.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_91897a4321, unit_a28d0c353178, unit_cfff9b7372dd
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_91897a4321:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_f as unit_cfff9b7372dd
        _linked_fn_packages_client_web_src_boot_client_ts_t_91897a4321 = True
    try:
        value_2 = local_t2p_l47_e24738c294_0
        value_3 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_2, "entry_3019", "entry", False, True)
        value_4 = local_t2p_l47_e24738c294_0
        def value_5():
            def invoke(argument0):
                return unit_cfff9b7372dd.fn_packages_client_web_src_boot_client_ts_t_1028a8da5e(state, _Cell(argument0))
            def clone():
                return value_5()
            return _Function(unit_cfff9b7372dd.fn_packages_client_web_src_boot_client_ts_t_1028a8da5e, invoke, clone, state._function_code(unit_cfff9b7372dd.fn_packages_client_web_src_boot_client_ts_t_1028a8da5e), (state, ))
        value_6 = value_5()
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_4, value_6, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_abd6624a43 = False
def fn_packages_client_web_src_boot_client_ts_t_abd6624a43(state, local_t2p_l64_adcd6ff785_0, local_t2p_l65_f9c133897b_1, local_t2p_l66_5e235f308e_2, local_t2p_l67_c324e1f797_3, _by_value=False):
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_abd6624a43"
    if not _by_value:
        local_t2p_l67_c324e1f797_3 = local_t2p_l67_c324e1f797_3._value if not local_t2p_l67_c324e1f797_3._state else local_t2p_l67_c324e1f797_3.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_abd6624a43, unit_a3f5c78ce292
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_abd6624a43:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_packages_client_web_src_boot_client_ts_t_abd6624a43 = True
    try:
        value_5 = local_t2p_l67_c324e1f797_3
        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_5, "id", True)
        return value_6
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_21e994f4c0 = False
def fn_packages_client_web_src_boot_client_ts_t_21e994f4c0(state, local_t2p_l126_a538c967b7_0, local_t2p_l127_ca7e0756c7_1, local_t2p_l128_3a025aedb1_2, local_t2p_l129_56603719a4_3, _by_value=False):
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_21e994f4c0"
    if not _by_value:
        local_t2p_l126_a538c967b7_0 = local_t2p_l126_a538c967b7_0._value if not local_t2p_l126_a538c967b7_0._state else local_t2p_l126_a538c967b7_0.get()
        local_t2p_l127_ca7e0756c7_1 = local_t2p_l127_ca7e0756c7_1._value if not local_t2p_l127_ca7e0756c7_1._state else local_t2p_l127_ca7e0756c7_1.get()
        local_t2p_l129_56603719a4_3 = local_t2p_l129_56603719a4_3._value if not local_t2p_l129_56603719a4_3._state else local_t2p_l129_56603719a4_3.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_21e994f4c0, unit_51fda80c043a
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_21e994f4c0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_packages_client_web_src_boot_client_ts_t_21e994f4c0 = True
    try:
        value_5 = local_t2p_l127_ca7e0756c7_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l129_56603719a4_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l126_a538c967b7_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l129_56603719a4_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = fn_packages_client_web_src_boot_client_ts_e_f2ff45ecdc(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_c6061c72f7 = False
def fn_packages_client_web_src_boot_client_ts_t_c6061c72f7(state, local_t2p_l261_2cf8e99793_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_c6061c72f7"
    if not _by_value:
        local_t2p_l261_2cf8e99793_0 = local_t2p_l261_2cf8e99793_0._value if not local_t2p_l261_2cf8e99793_0._state else local_t2p_l261_2cf8e99793_0.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_c6061c72f7, unit_a28d0c353178, unit_f31d911e58cc
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_c6061c72f7:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_d as unit_f31d911e58cc
        _linked_fn_packages_client_web_src_boot_client_ts_t_c6061c72f7 = True
    try:
        value_2 = local_t2p_l261_2cf8e99793_0
        value_3 = local_t2p_l261_2cf8e99793_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_3, True)
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncArgument_8269____5a30abf791(state, value_2, "@t2:async:5347:5403:arguments", value_4, True)
        value_6 = local_t2p_l261_2cf8e99793_0
        def value_7():
            def invoke(argument0):
                return unit_f31d911e58cc.fn_packages_client_web_src_boot_client_ts_t_56704351d3(state, _Cell(argument0))
            def clone():
                return value_7()
            return _Function(unit_f31d911e58cc.fn_packages_client_web_src_boot_client_ts_t_56704351d3, invoke, clone, state._function_code(unit_f31d911e58cc.fn_packages_client_web_src_boot_client_ts_t_56704351d3), (state, ))
        value_8 = value_7()
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_8, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_ee0dd7db13 = False
def fn_packages_client_web_src_boot_client_ts_t_ee0dd7db13(state, local_t2p_l269_2fffba3d24_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_ee0dd7db13"
    if not _by_value:
        local_t2p_l269_2fffba3d24_0 = local_t2p_l269_2fffba3d24_0._value if not local_t2p_l269_2fffba3d24_0._state else local_t2p_l269_2fffba3d24_0.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_ee0dd7db13, unit_71f191ac0b89, unit_7b3fe7ddb961, unit_a28d0c353178
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_ee0dd7db13:
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_1 as unit_71f191ac0b89
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_packages_client_web_src_boot_client_ts_t_ee0dd7db13 = True
    try:
        value_2 = local_t2p_l269_2fffba3d24_0
        value_3 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_2, "@t2:async:5348:5402:objectLiteral", True)
        local_t2p_l270_e75ef8568a_3 = value_3
        value_5 = local_t2p_l270_e75ef8568a_3
        value_6 = local_t2p_l269_2fffba3d24_0
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_6, "name_4589", True)
        value_8 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_5, "name", value_7, True)
        value_9 = local_t2p_l269_2fffba3d24_0
        def value_10():
            def invoke(argument0):
                return unit_71f191ac0b89.fn_packages_client_web_src_boot_client_ts_t_4581ff1f0e(state, _Cell(argument0))
            def clone():
                return value_10()
            return _Function(unit_71f191ac0b89.fn_packages_client_web_src_boot_client_ts_t_4581ff1f0e, invoke, clone, state._function_code(unit_71f191ac0b89.fn_packages_client_web_src_boot_client_ts_t_4581ff1f0e), (state, ))
        value_11 = value_10()
        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_9, value_11, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_e1a488a0c1 = False
def fn_packages_client_web_src_boot_client_ts_t_e1a488a0c1(state, local_t2p_l349_5e2d6d5316_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_e1a488a0c1"
    if not _by_value:
        local_t2p_l349_5e2d6d5316_0 = local_t2p_l349_5e2d6d5316_0._value if not local_t2p_l349_5e2d6d5316_0._state else local_t2p_l349_5e2d6d5316_0.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_e1a488a0c1, unit_a28d0c353178
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_e1a488a0c1:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_packages_client_web_src_boot_client_ts_t_e1a488a0c1 = True
    try:
        value_2 = local_t2p_l349_5e2d6d5316_0
        value_3 = local_t2p_l349_5e2d6d5316_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_3, True)
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_2, value_4, True)
        return None
    except _Return as returned:
        return returned.value
