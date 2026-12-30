# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_chunk_react_virtual_mjs_t2p_fn_1360____d405c80fcc = False
def fn_chunk_react_virtual_mjs_t2p_fn_1360____d405c80fcc(state, local_t2p_l116_1b5eaeac14_0, local_t2p_l117_eddef7ff3e_1, local_t2p_l118_0f6ac37989_2, local_t2p_l119_ee62bc8e3f_3, local_t2p_l120_83e9545801_4, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_1360____d405c80fcc"
    if not _by_value:
        local_t2p_l116_1b5eaeac14_0 = local_t2p_l116_1b5eaeac14_0._value if not local_t2p_l116_1b5eaeac14_0._state else local_t2p_l116_1b5eaeac14_0.get()
        local_t2p_l120_83e9545801_4 = local_t2p_l120_83e9545801_4._value if not local_t2p_l120_83e9545801_4._state else local_t2p_l120_83e9545801_4.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_1360____d405c80fcc, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_1360____d405c80fcc:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_1360____d405c80fcc = True
    try:
        value_6 = local_t2p_l120_83e9545801_4
        local_t2p_l121_e79894b9e9_6 = value_6
        value_8 = local_t2p_l116_1b5eaeac14_0
        value_9 = local_t2p_l121_e79894b9e9_6
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_8, value_9, True)
        value_11 = local_t2p_l121_e79894b9e9_6
        value_12 = value_11
        value_13 = value_12
        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_14
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_call_31620___ff9b2bf6bb = False
def fn_chunk_react_virtual_mjs_t2p_call_31620___ff9b2bf6bb(state, local_t2p_l201_6cec617665_0, local_t2p_l202_29620d5fd4_1, local_t2p_l203_4e0e49947a_2, local_t2p_l204_5d2babe075_3, local_t2p_l205_1523613f66_4, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_31620___ff9b2bf6bb"
    if not _by_value:
        local_t2p_l201_6cec617665_0 = local_t2p_l201_6cec617665_0._value if not local_t2p_l201_6cec617665_0._state else local_t2p_l201_6cec617665_0.get()
        local_t2p_l202_29620d5fd4_1 = local_t2p_l202_29620d5fd4_1._value if not local_t2p_l202_29620d5fd4_1._state else local_t2p_l202_29620d5fd4_1.get()
        local_t2p_l203_4e0e49947a_2 = local_t2p_l203_4e0e49947a_2._value if not local_t2p_l203_4e0e49947a_2._state else local_t2p_l203_4e0e49947a_2.get()
        local_t2p_l205_1523613f66_4 = local_t2p_l205_1523613f66_4._value if not local_t2p_l205_1523613f66_4._state else local_t2p_l205_1523613f66_4.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_31620___ff9b2bf6bb, unit_30ef3e2726d9, unit_51fda80c043a
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_31620___ff9b2bf6bb:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_9 as unit_30ef3e2726d9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_chunk_react_virtual_mjs_t2p_call_31620___ff9b2bf6bb = True
    try:
        value_6 = local_t2p_l201_6cec617665_0
        value_7 = local_t2p_l205_1523613f66_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l202_29620d5fd4_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l203_4e0e49947a_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l205_1523613f66_4
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
        value_15 = unit_30ef3e2726d9.fn_chunk_react_virtual_mjs_t2p_fn_31620____c2ba43bbad(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_fn_32785____bdbcf1df0c = False
def fn_chunk_react_virtual_mjs_t2p_fn_32785____bdbcf1df0c(state, local_t2p_l286_8dc26dbca8_0, local_t2p_l287_01dde00aec_1, local_t2p_l288_8122bdc4d3_2, local_t2p_l289_4cb4af9464_3, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_32785____bdbcf1df0c"
    if not _by_value:
        local_t2p_l289_4cb4af9464_3 = local_t2p_l289_4cb4af9464_3._value if not local_t2p_l289_4cb4af9464_3._state else local_t2p_l289_4cb4af9464_3.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_32785____bdbcf1df0c, unit_978244ecfe9e, unit_d79bc5f7d0bd
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_32785____bdbcf1df0c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_32785____bdbcf1df0c = True
    try:
        value_5 = local_t2p_l289_4cb4af9464_3
        value_6 = 1.0
        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_6,))
        value_8 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_5, value_7, True)
        return value_8
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_fn_34779____196f88105b = False
def fn_chunk_react_virtual_mjs_t2p_fn_34779____196f88105b(state, local_t2p_l441_8510a59661_0, local_t2p_l442_981916214f_1, local_t2p_l443_7cdff1acde_2, local_t2p_l444_0c7325cf67_3, local_t2p_l445_8af2c7bced_4, local_t2p_l446_a340583acc_5, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_34779____196f88105b"
    if not _by_value:
        local_t2p_l441_8510a59661_0 = local_t2p_l441_8510a59661_0._value if not local_t2p_l441_8510a59661_0._state else local_t2p_l441_8510a59661_0.get()
        local_t2p_l442_981916214f_1 = local_t2p_l442_981916214f_1._value if not local_t2p_l442_981916214f_1._state else local_t2p_l442_981916214f_1.get()
        local_t2p_l443_7cdff1acde_2 = local_t2p_l443_7cdff1acde_2._value if not local_t2p_l443_7cdff1acde_2._state else local_t2p_l443_7cdff1acde_2.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_34779____196f88105b, unit_232313f05355, unit_4e31027b0653, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_34779____196f88105b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_d as unit_4e31027b0653
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_34779____196f88105b = True
    try:
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "v", False, True)
        local_t2p_l447_55e12650b7_7 = value_7
        value_9 = local_t2p_l447_55e12650b7_7
        value_10 = local_t2p_l441_8510a59661_0
        value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_10, True)
        value_12 = local_t2p_l443_7cdff1acde_2
        value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_12, True)
        value_14 = _Cell(value_13)
        value_15 = _Vector([value_14], 1)
        local_t2p_l448_5962b1b3fa_15 = _Cell(value_15)
        value_17 = local_t2p_l448_5962b1b3fa_15
        value_18 = value_17
        value_19 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_11, value_18, True)
        value_20 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_9, value_19, True)
        value_21 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        local_t2p_l449_a4336b834a_21 = value_21
        value_23 = local_t2p_l449_a4336b834a_21
        value_24 = "assign"
        value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_24,))
        value_26 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_23, value_25, True)
        local_t2p_l450_ac16e4845a_26 = value_26
        value_28 = local_t2p_l449_a4336b834a_21
        value_29 = local_t2p_l450_ac16e4845a_26
        value_30 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_28, value_29, True)
        local_t2p_l451_be64301109_30 = value_30
        value_32 = local_t2p_l451_be64301109_30
        value_33 = local_t2p_l449_a4336b834a_21
        value_34 = local_t2p_l450_ac16e4845a_26
        value_35 = local_t2p_l447_55e12650b7_7
        value_36 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_35, True)
        value_37 = _Cell(value_36)
        value_38 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l452_bb5b1c697e_38 = value_38
        value_40 = local_t2p_l452_bb5b1c697e_38
        value_41 = local_t2p_l442_981916214f_1
        value_42 = _Cell(value_41)
        value_43 = local_t2p_l447_55e12650b7_7
        value_44 = _Cell(value_43)
        def value_45(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return unit_4e31027b0653.fn_chunk_react_virtual_mjs_t2p_call_34862___0e95f503b6(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_46 = capture0._value if not capture0._state else capture0.get()
                value_47 = _Cell(value_46)
                value_48 = capture1._value if not capture1._state else capture1.get()
                value_49 = _Cell(value_48)
                return value_45(value_47, value_49)
            return _Function(unit_4e31027b0653.fn_chunk_react_virtual_mjs_t2p_call_34862___0e95f503b6, invoke, clone, state._function_code(unit_4e31027b0653.fn_chunk_react_virtual_mjs_t2p_call_34862___0e95f503b6), (state, capture0, capture1,))
        value_50 = value_45(value_42, value_44)
        value_51 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "containerRef", 1.0, "node=>{const state=directRef.current;state.container=node;state.lastSize=null;if(node&&state.enabled){const total=v.getTotalSize();state.lastSize=total;const axis=v.options.horizontal?`width`:`height`;node.style[axis]=`${total}px`}}", False, True, value_50, True)
        value_52 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_40, "containerRef", value_51, True)
        value_53 = local_t2p_l452_bb5b1c697e_38
        value_54 = value_53
        value_55 = _Cell(value_54)
        value_56 = _Vector([value_37, value_55], 2)
        local_t2p_l453_89415d9cf4_56 = _Cell(value_56)
        value_58 = local_t2p_l453_89415d9cf4_56
        value_59 = value_58
        value_60 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_32, value_33, value_34, value_59, True)
        value_61 = value_60
        return value_61
        value_62 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_62
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_call_1861____ee108e5890 = False
def fn_chunk_react_virtual_mjs_t2p_call_1861____ee108e5890(state, local_t2p_l720_5eb1284116_0, local_t2p_l721_7cc20d5e03_1, local_t2p_l722_eadf510c11_2, local_t2p_l723_b1605f31d7_3, local_t2p_l724_f6c3da6884_4, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_1861____ee108e5890"
    if not _by_value:
        local_t2p_l720_5eb1284116_0 = local_t2p_l720_5eb1284116_0._value if not local_t2p_l720_5eb1284116_0._state else local_t2p_l720_5eb1284116_0.get()
        local_t2p_l721_7cc20d5e03_1 = local_t2p_l721_7cc20d5e03_1._value if not local_t2p_l721_7cc20d5e03_1._state else local_t2p_l721_7cc20d5e03_1.get()
        local_t2p_l722_eadf510c11_2 = local_t2p_l722_eadf510c11_2._value if not local_t2p_l722_eadf510c11_2._state else local_t2p_l722_eadf510c11_2.get()
        local_t2p_l724_f6c3da6884_4 = local_t2p_l724_f6c3da6884_4._value if not local_t2p_l724_f6c3da6884_4._state else local_t2p_l724_f6c3da6884_4.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_1861____ee108e5890, unit_8e3a9c397fa9
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_1861____ee108e5890:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_6 as unit_8e3a9c397fa9
        _linked_fn_chunk_react_virtual_mjs_t2p_call_1861____ee108e5890 = True
    try:
        value_6 = local_t2p_l720_5eb1284116_0
        value_7 = local_t2p_l724_f6c3da6884_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l721_7cc20d5e03_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l722_eadf510c11_2
        value_12 = _Cell(value_11)
        value_13 = unit_8e3a9c397fa9.fn_chunk_react_virtual_mjs_t2p_fn_1861____1750293061(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_call_2224____6d2f2c6637 = False
def fn_chunk_react_virtual_mjs_t2p_call_2224____6d2f2c6637(state, local_t2p_l743_aba8945b7f_0, local_t2p_l744_2ee26dfba0_1, local_t2p_l745_f8b0d923a9_2, local_t2p_l746_59fb67cb5d_3, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_2224____6d2f2c6637"
    if not _by_value:
        local_t2p_l743_aba8945b7f_0 = local_t2p_l743_aba8945b7f_0._value if not local_t2p_l743_aba8945b7f_0._state else local_t2p_l743_aba8945b7f_0.get()
        local_t2p_l744_2ee26dfba0_1 = local_t2p_l744_2ee26dfba0_1._value if not local_t2p_l744_2ee26dfba0_1._state else local_t2p_l744_2ee26dfba0_1.get()
        local_t2p_l746_59fb67cb5d_3 = local_t2p_l746_59fb67cb5d_3._value if not local_t2p_l746_59fb67cb5d_3._state else local_t2p_l746_59fb67cb5d_3.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_2224____6d2f2c6637, unit_408a44ecdc23, unit_51fda80c043a
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_2224____6d2f2c6637:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_4 as unit_408a44ecdc23
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_chunk_react_virtual_mjs_t2p_call_2224____6d2f2c6637 = True
    try:
        value_5 = local_t2p_l746_59fb67cb5d_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l743_aba8945b7f_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l744_2ee26dfba0_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l746_59fb67cb5d_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_408a44ecdc23.fn_chunk_react_virtual_mjs_t2p_fn_2224____4a72793251(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_fn_4219____dda53e74fc = False
def fn_chunk_react_virtual_mjs_t2p_fn_4219____dda53e74fc(state, local_t2p_l971_7d5ffef7e2_0, local_t2p_l972_aad8dd7193_1, local_t2p_l973_88efa1536a_2, local_t2p_l974_6c445a6902_3, local_t2p_l975_343ca477a0_4, local_t2p_l976_f1addb610b_5, local_t2p_l977_5ddcbbd744_6, local_t2p_l978_83591d0c96_7, local_t2p_l979_34bd622c05_8, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_4219____dda53e74fc"
    if not _by_value:
        local_t2p_l971_7d5ffef7e2_0 = local_t2p_l971_7d5ffef7e2_0._value if not local_t2p_l971_7d5ffef7e2_0._state else local_t2p_l971_7d5ffef7e2_0.get()
        local_t2p_l972_aad8dd7193_1 = local_t2p_l972_aad8dd7193_1._value if not local_t2p_l972_aad8dd7193_1._state else local_t2p_l972_aad8dd7193_1.get()
        local_t2p_l973_88efa1536a_2 = local_t2p_l973_88efa1536a_2._value if not local_t2p_l973_88efa1536a_2._state else local_t2p_l973_88efa1536a_2.get()
        local_t2p_l974_6c445a6902_3 = local_t2p_l974_6c445a6902_3._value if not local_t2p_l974_6c445a6902_3._state else local_t2p_l974_6c445a6902_3.get()
        local_t2p_l975_343ca477a0_4 = local_t2p_l975_343ca477a0_4._value if not local_t2p_l975_343ca477a0_4._state else local_t2p_l975_343ca477a0_4.get()
        local_t2p_l979_34bd622c05_8 = local_t2p_l979_34bd622c05_8._value if not local_t2p_l979_34bd622c05_8._state else local_t2p_l979_34bd622c05_8.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_4219____dda53e74fc, unit_ac2a4879f67a, unit_aeda36f2ade4
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_4219____dda53e74fc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_3 as unit_aeda36f2ade4
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_4219____dda53e74fc = True
    try:
        value_10 = local_t2p_l971_7d5ffef7e2_0
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l972_aad8dd7193_1
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l973_88efa1536a_2
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l974_6c445a6902_3
        value_17 = _Cell(value_16)
        value_18 = local_t2p_l975_343ca477a0_4
        value_19 = _Cell(value_18)
        value_20 = local_t2p_l979_34bd622c05_8
        value_21 = _Cell(value_20)
        def value_22(capture0, capture1, capture2, capture3, capture4, capture5):
            def invoke(argument6, argument7, argument8, argument9):
                return unit_aeda36f2ade4.fn_chunk_react_virtual_mjs_t2p_call_4232____f62780b050(state, capture0, capture1, capture2, capture3, capture4, capture5, _Cell(argument6), _Cell(argument7), _Cell(argument8), _Cell(argument9))
            def clone():
                value_23 = capture0._value if not capture0._state else capture0.get()
                value_24 = _storage._copy_e18b50ad06c684(value_23, True)
                value_25 = _Cell(value_24)
                value_26 = capture1._value if not capture1._state else capture1.get()
                value_27 = _storage._copy_e18b50ad06c684(value_26, True)
                value_28 = _Cell(value_27)
                value_29 = capture2._value if not capture2._state else capture2.get()
                value_30 = _Cell(value_29)
                value_31 = capture3._value if not capture3._state else capture3.get()
                value_32 = _Cell(value_31)
                value_33 = capture4._value if not capture4._state else capture4.get()
                value_34 = _Cell(value_33)
                value_35 = capture5._value if not capture5._state else capture5.get()
                value_36 = _storage._copy_e18b50ad06c684(value_35, True)
                value_37 = _Cell(value_36)
                return value_22(value_25, value_28, value_30, value_32, value_34, value_37)
            return _Function(unit_aeda36f2ade4.fn_chunk_react_virtual_mjs_t2p_call_4232____f62780b050, invoke, clone, state._function_code(unit_aeda36f2ade4.fn_chunk_react_virtual_mjs_t2p_call_4232____f62780b050), (state, capture0, capture1, capture2, capture3, capture4, capture5,))
        value_38 = value_22(value_11, value_13, value_15, value_17, value_19, value_21)
        value_39 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 0.0, "()=>{offset=readOffset(element);fallback?.();cb(offset,isScrolling)}", False, True, value_38, True)
        return value_39
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_fn_4545____c243880a38 = False
def fn_chunk_react_virtual_mjs_t2p_fn_4545____c243880a38(state, local_t2p_l989_7163d6439f_0, local_t2p_l990_71e5d6f3a1_1, local_t2p_l991_c63456b38a_2, local_t2p_l992_84ffb169fd_3, local_t2p_l993_41c02d6681_4, local_t2p_l994_e408dcbc06_5, local_t2p_l995_e0740b51c7_6, local_t2p_l996_fe74c5e2ac_7, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_4545____c243880a38"
    if not _by_value:
        local_t2p_l989_7163d6439f_0 = local_t2p_l989_7163d6439f_0._value if not local_t2p_l989_7163d6439f_0._state else local_t2p_l989_7163d6439f_0.get()
        local_t2p_l990_71e5d6f3a1_1 = local_t2p_l990_71e5d6f3a1_1._value if not local_t2p_l990_71e5d6f3a1_1._state else local_t2p_l990_71e5d6f3a1_1.get()
        local_t2p_l991_c63456b38a_2 = local_t2p_l991_c63456b38a_2._value if not local_t2p_l991_c63456b38a_2._state else local_t2p_l991_c63456b38a_2.get()
        local_t2p_l992_84ffb169fd_3 = local_t2p_l992_84ffb169fd_3._value if not local_t2p_l992_84ffb169fd_3._state else local_t2p_l992_84ffb169fd_3.get()
        local_t2p_l993_41c02d6681_4 = local_t2p_l993_41c02d6681_4._value if not local_t2p_l993_41c02d6681_4._state else local_t2p_l993_41c02d6681_4.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_4545____c243880a38, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_4545____c243880a38:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_4545____c243880a38 = True
    try:
        value_9 = local_t2p_l989_7163d6439f_0
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_9, True)
        local_t2p_l997_2b492acdb8_10 = value_10
        value_12 = local_t2p_l997_2b492acdb8_10
        value_13 = "removeEventListener"
        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_13,))
        value_15 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_12, value_14, True)
        local_t2p_l998_cf72a4614e_15 = value_15
        value_17 = local_t2p_l997_2b492acdb8_10
        value_18 = local_t2p_l998_cf72a4614e_15
        value_19 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_17, value_18, True)
        local_t2p_l999_3cd42adecc_19 = value_19
        value_21 = local_t2p_l999_3cd42adecc_19
        value_22 = local_t2p_l997_2b492acdb8_10
        value_23 = local_t2p_l998_cf72a4614e_15
        value_24 = "scroll"
        value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_24,))
        value_26 = _Cell(value_25)
        value_27 = local_t2p_l992_84ffb169fd_3
        value_28 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_27, True)
        value_29 = _Cell(value_28)
        value_30 = _Vector([value_26, value_29], 2)
        local_t2p_l1000_690feb8b54_30 = _Cell(value_30)
        value_32 = local_t2p_l1000_690feb8b54_30
        value_33 = value_32
        value_34 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_21, value_22, value_23, value_33, True)
        value_35 = value_34
        value_36 = local_t2p_l990_71e5d6f3a1_1
        value_37 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_36, True)
        value_38 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_37, True)
        if value_38:
            value_39 = local_t2p_l989_7163d6439f_0
            value_40 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_39, True)
            local_t2p_l1001_6a48753693_40 = value_40
            value_42 = local_t2p_l1001_6a48753693_40
            value_43 = "removeEventListener"
            value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_43,))
            value_45 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_42, value_44, True)
            local_t2p_l1002_a29de88e82_45 = value_45
            value_47 = local_t2p_l1001_6a48753693_40
            value_48 = local_t2p_l1002_a29de88e82_45
            value_49 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_47, value_48, True)
            local_t2p_l1003_db9667e87b_49 = value_49
            value_51 = local_t2p_l1003_db9667e87b_49
            value_52 = local_t2p_l1001_6a48753693_40
            value_53 = local_t2p_l1002_a29de88e82_45
            value_54 = "scrollend"
            value_55 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_54,))
            value_56 = _Cell(value_55)
            value_57 = local_t2p_l993_41c02d6681_4
            value_58 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_57, True)
            value_59 = _Cell(value_58)
            value_60 = _Vector([value_56, value_59], 2)
            local_t2p_l1004_c427ada3bf_60 = _Cell(value_60)
            value_62 = local_t2p_l1004_c427ada3bf_60
            value_63 = value_62
            value_64 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_51, value_52, value_53, value_63, True)
            value_65 = value_64
        else:
            pass
        value_66 = local_t2p_l991_c63456b38a_2
        value_67 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_66, True)
        local_t2p_l1005_b9cccd6e93_67 = value_67
        value_69 = local_t2p_l1005_b9cccd6e93_67
        value_70 = value_69.tag
        value_71 = value_70 == 0
        value_72 = value_71
        if not value_71:
            value_73 = local_t2p_l1005_b9cccd6e93_67
            value_74 = value_73.tag
            value_75 = value_74 == 1
            value_72 = value_75
        if value_72:
            value_77 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_76 = value_77
        else:
            value_78 = local_t2p_l1005_b9cccd6e93_67
            local_t2p_l1006_14395d4aad_78 = value_78
            value_80 = local_t2p_l1006_14395d4aad_78
            value_81 = "cancel"
            value_82 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_81,))
            value_83 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_80, value_82, True)
            local_t2p_l1007_cf393ce8a8_83 = value_83
            value_85 = local_t2p_l1006_14395d4aad_78
            value_86 = local_t2p_l1007_cf393ce8a8_83
            value_87 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_85, value_86, True)
            local_t2p_l1008_bf0a245b94_87 = value_87
            value_89 = local_t2p_l1008_bf0a245b94_87
            value_90 = local_t2p_l1006_14395d4aad_78
            value_91 = local_t2p_l1007_cf393ce8a8_83
            value_92 = _Vector([], 0)
            local_t2p_l1009_59750beb02_92 = _Cell(value_92)
            value_94 = local_t2p_l1009_59750beb02_92
            value_95 = value_94
            value_96 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_89, value_90, value_91, value_95, True)
            value_97 = value_96
            value_76 = value_97
        value_98 = value_76
        value_99 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_99
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_fn_3829____3f2a3c592e = False
def fn_chunk_react_virtual_mjs_t2p_fn_3829____3f2a3c592e(state, local_t2p_l1019_ac9ed1027f_0, local_t2p_l1020_1030a3f7bd_1, local_t2p_l1021_4bcb4f8976_2, local_t2p_l1022_a0269abee9_3, local_t2p_l1023_c295018892_4, local_t2p_l1024_b77f686448_5, local_t2p_l1025_d9659c70bd_6, local_t2p_l1026_e9986fd524_7, local_t2p_l1027_13f322c0dc_8, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_3829____3f2a3c592e"
    if not _by_value:
        local_t2p_l1019_ac9ed1027f_0 = local_t2p_l1019_ac9ed1027f_0._value if not local_t2p_l1019_ac9ed1027f_0._state else local_t2p_l1019_ac9ed1027f_0.get()
        local_t2p_l1020_1030a3f7bd_1 = local_t2p_l1020_1030a3f7bd_1._value if not local_t2p_l1020_1030a3f7bd_1._state else local_t2p_l1020_1030a3f7bd_1.get()
        local_t2p_l1021_4bcb4f8976_2 = local_t2p_l1021_4bcb4f8976_2._value if not local_t2p_l1021_4bcb4f8976_2._state else local_t2p_l1021_4bcb4f8976_2.get()
        local_t2p_l1025_d9659c70bd_6 = local_t2p_l1025_d9659c70bd_6._value if not local_t2p_l1025_d9659c70bd_6._state else local_t2p_l1025_d9659c70bd_6.get()
        local_t2p_l1026_e9986fd524_7 = local_t2p_l1026_e9986fd524_7._value if not local_t2p_l1026_e9986fd524_7._state else local_t2p_l1026_e9986fd524_7.get()
        local_t2p_l1027_13f322c0dc_8 = local_t2p_l1027_13f322c0dc_8._value if not local_t2p_l1027_13f322c0dc_8._state else local_t2p_l1027_13f322c0dc_8.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_3829____3f2a3c592e, unit_408a44ecdc23, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_b7330de0a65b, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_3829____3f2a3c592e:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_4 as unit_408a44ecdc23
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_c as unit_b7330de0a65b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_3829____3f2a3c592e = True
    try:
        value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "element", False, True)
        local_t2p_l1028_479a90378c_10 = value_10
        value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "targetWindow", False, True)
        local_t2p_l1029_2426763fb3_12 = value_12
        value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "registerScrollendEvent", False, True)
        local_t2p_l1030_27ce635381_14 = value_14
        value_16 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "offset", True, True)
        local_t2p_l1031_6529ea265b_16 = value_16
        value_18 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "fallback", False, True)
        local_t2p_l1032_ef2c76b35d_18 = value_18
        value_20 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "createHandler", False, True)
        local_t2p_l1033_2226c52d3e_20 = value_20
        value_22 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "handler", False, True)
        local_t2p_l1034_89709077ed_22 = value_22
        value_24 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "endHandler", False, True)
        local_t2p_l1035_96afe2a29e_24 = value_24
        value_26 = local_t2p_l1028_479a90378c_10
        value_27 = local_t2p_l1025_d9659c70bd_6
        value_28 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_27, "scrollElement", True)
        value_29 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_26, value_28, True)
        value_30 = local_t2p_l1028_479a90378c_10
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
        value_38 = local_t2p_l1029_2426763fb3_12
        value_39 = local_t2p_l1025_d9659c70bd_6
        value_40 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_39, "targetWindow", True)
        value_41 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_38, value_40, True)
        value_42 = local_t2p_l1029_2426763fb3_12
        value_43 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_42, True)
        value_44 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_43, True)
        value_45 = not (value_44)
        value_46 = value_45
        value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_46,))
        value_48 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_47, True)
        if value_48:
            value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            return value_49
        else:
            pass
        value_50 = local_t2p_l1030_27ce635381_14
        value_51 = local_t2p_l1025_d9659c70bd_6
        value_52 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_51, "options", True)
        value_53 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_52, "useScrollendEvent", True)
        local_t2p_l1036_fc230e2556_53 = value_53
        value_55 = local_t2p_l1036_fc230e2556_53
        value_56 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_55, True)
        if value_56:
            value_58 = local_t2p_l1021_4bcb4f8976_2
            value_59 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_58, True)
            value_57 = value_59
        else:
            value_60 = local_t2p_l1036_fc230e2556_53
            value_57 = value_60
        value_61 = value_57
        value_62 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_50, value_61, True)
        value_63 = local_t2p_l1031_6529ea265b_16
        value_64 = 0.0
        value_65 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_64,))
        value_66 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_63, value_65, True)
        value_67 = local_t2p_l1032_ef2c76b35d_18
        value_68 = local_t2p_l1030_27ce635381_14
        value_69 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_68, True)
        value_70 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_69, True)
        if value_70:
            value_72 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
            value_71 = value_72
        else:
            value_73 = local_t2p_l1019_ac9ed1027f_0
            value_74 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_73, True)
            value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_76 = local_t2p_l1029_2426763fb3_12
            value_77 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_76, True)
            value_78 = _Cell(value_77)
            value_79 = local_t2p_l1026_e9986fd524_7
            value_80 = _Cell(value_79)
            value_81 = local_t2p_l1031_6529ea265b_16
            value_82 = _Cell(value_81)
            def value_83(capture0, capture1):
                def invoke(argument2, argument3, argument4, argument5):
                    return unit_408a44ecdc23.fn_chunk_react_virtual_mjs_t2p_call_4138____5771acb38b(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                def clone():
                    value_84 = capture0._value if not capture0._state else capture0.get()
                    value_85 = _storage._copy_e18b50ad06c684(value_84, True)
                    value_86 = _Cell(value_85)
                    value_87 = capture1._value if not capture1._state else capture1.get()
                    value_88 = _Cell(value_87)
                    return value_83(value_86, value_88)
                return _Function(unit_408a44ecdc23.fn_chunk_react_virtual_mjs_t2p_call_4138____5771acb38b, invoke, clone, state._function_code(unit_408a44ecdc23.fn_chunk_react_virtual_mjs_t2p_call_4138____5771acb38b), (state, capture0, capture1,))
            value_89 = value_83(value_80, value_82)
            value_90 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 0.0, "()=>cb(offset,false)", False, True, value_89, True)
            value_91 = _Cell(value_90)
            value_92 = local_t2p_l1025_d9659c70bd_6
            value_93 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_92, "options", True)
            value_94 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_93, "isScrollingResetDelay", True)
            value_95 = _Cell(value_94)
            value_96 = _Vector([value_78, value_91, value_95], 3)
            local_t2p_l1037_810c09e7d3_96 = _Cell(value_96)
            value_98 = local_t2p_l1037_810c09e7d3_96
            value_99 = value_98
            value_100 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_74, value_75, value_99, "debounce", True, True)
            value_71 = value_100
        value_101 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_67, value_71, True)
        value_102 = local_t2p_l1033_2226c52d3e_20
        value_103 = local_t2p_l1026_e9986fd524_7
        value_104 = _Cell(value_103)
        value_105 = local_t2p_l1027_13f322c0dc_8
        value_106 = _Cell(value_105)
        value_107 = local_t2p_l1028_479a90378c_10
        value_108 = _Cell(value_107)
        value_109 = local_t2p_l1031_6529ea265b_16
        value_110 = _Cell(value_109)
        value_111 = local_t2p_l1032_ef2c76b35d_18
        value_112 = _Cell(value_111)
        def value_113(capture0, capture1, capture2, capture3, capture4):
            def invoke(argument5, argument6, argument7, argument8):
                return unit_408a44ecdc23.fn_chunk_react_virtual_mjs_t2p_call_4219____6e35f2db0b(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5), _Cell(argument6), _Cell(argument7), _Cell(argument8))
            def clone():
                value_114 = capture0._value if not capture0._state else capture0.get()
                value_115 = _storage._copy_e18b50ad06c684(value_114, True)
                value_116 = _Cell(value_115)
                value_117 = capture1._value if not capture1._state else capture1.get()
                value_118 = _storage._copy_e18b50ad06c684(value_117, True)
                value_119 = _Cell(value_118)
                value_120 = capture2._value if not capture2._state else capture2.get()
                value_121 = _Cell(value_120)
                value_122 = capture3._value if not capture3._state else capture3.get()
                value_123 = _Cell(value_122)
                value_124 = capture4._value if not capture4._state else capture4.get()
                value_125 = _Cell(value_124)
                return value_113(value_116, value_119, value_121, value_123, value_125)
            return _Function(unit_408a44ecdc23.fn_chunk_react_virtual_mjs_t2p_call_4219____6e35f2db0b, invoke, clone, state._function_code(unit_408a44ecdc23.fn_chunk_react_virtual_mjs_t2p_call_4219____6e35f2db0b), (state, capture0, capture1, capture2, capture3, capture4,))
        value_126 = value_113(value_104, value_106, value_108, value_110, value_112)
        value_127 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "createHandler", 1.0, "isScrolling=>()=>{offset=readOffset(element);fallback?.();cb(offset,isScrolling)}", False, True, value_126, True)
        value_128 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_102, value_127, True)
        value_129 = local_t2p_l1034_89709077ed_22
        value_130 = local_t2p_l1033_2226c52d3e_20
        value_131 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_130, True)
        value_132 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_133 = True
        value_134 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_133,))
        value_135 = _Cell(value_134)
        value_136 = _Vector([value_135], 1)
        local_t2p_l1038_e517f62b16_136 = _Cell(value_136)
        value_138 = local_t2p_l1038_e517f62b16_136
        value_139 = value_138
        value_140 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_131, value_132, value_139, "createHandler", True, True)
        value_141 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_129, value_140, True)
        value_142 = local_t2p_l1035_96afe2a29e_24
        value_143 = local_t2p_l1033_2226c52d3e_20
        value_144 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_143, True)
        value_145 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_146 = False
        value_147 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_146,))
        value_148 = _Cell(value_147)
        value_149 = _Vector([value_148], 1)
        local_t2p_l1039_1785849b0e_149 = _Cell(value_149)
        value_151 = local_t2p_l1039_1785849b0e_149
        value_152 = value_151
        value_153 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_144, value_145, value_152, "createHandler", True, True)
        value_154 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_142, value_153, True)
        value_155 = local_t2p_l1028_479a90378c_10
        value_156 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_155, True)
        local_t2p_l1040_4a3a623d6b_156 = value_156
        value_158 = local_t2p_l1040_4a3a623d6b_156
        value_159 = "addEventListener"
        value_160 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_159,))
        value_161 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_158, value_160, True)
        local_t2p_l1041_ac7d1b4b58_161 = value_161
        value_163 = local_t2p_l1040_4a3a623d6b_156
        value_164 = local_t2p_l1041_ac7d1b4b58_161
        value_165 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_163, value_164, True)
        local_t2p_l1042_a61ab5391d_165 = value_165
        value_167 = local_t2p_l1042_a61ab5391d_165
        value_168 = local_t2p_l1040_4a3a623d6b_156
        value_169 = local_t2p_l1041_ac7d1b4b58_161
        value_170 = "scroll"
        value_171 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_170,))
        value_172 = _Cell(value_171)
        value_173 = local_t2p_l1034_89709077ed_22
        value_174 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_173, True)
        value_175 = _Cell(value_174)
        value_176 = local_t2p_l1020_1030a3f7bd_1
        value_177 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_176, True)
        value_178 = _Cell(value_177)
        value_179 = _Vector([value_172, value_175, value_178], 3)
        local_t2p_l1043_5ebca06a31_179 = _Cell(value_179)
        value_181 = local_t2p_l1043_5ebca06a31_179
        value_182 = value_181
        value_183 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_167, value_168, value_169, value_182, True)
        value_184 = value_183
        value_185 = local_t2p_l1030_27ce635381_14
        value_186 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_185, True)
        value_187 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_186, True)
        if value_187:
            value_188 = local_t2p_l1028_479a90378c_10
            value_189 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_188, True)
            local_t2p_l1044_8a09be45bd_189 = value_189
            value_191 = local_t2p_l1044_8a09be45bd_189
            value_192 = "addEventListener"
            value_193 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_192,))
            value_194 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_191, value_193, True)
            local_t2p_l1045_ab2d5a769b_194 = value_194
            value_196 = local_t2p_l1044_8a09be45bd_189
            value_197 = local_t2p_l1045_ab2d5a769b_194
            value_198 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_196, value_197, True)
            local_t2p_l1046_8a5979f102_198 = value_198
            value_200 = local_t2p_l1046_8a5979f102_198
            value_201 = local_t2p_l1044_8a09be45bd_189
            value_202 = local_t2p_l1045_ab2d5a769b_194
            value_203 = "scrollend"
            value_204 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_203,))
            value_205 = _Cell(value_204)
            value_206 = local_t2p_l1035_96afe2a29e_24
            value_207 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_206, True)
            value_208 = _Cell(value_207)
            value_209 = local_t2p_l1020_1030a3f7bd_1
            value_210 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_209, True)
            value_211 = _Cell(value_210)
            value_212 = _Vector([value_205, value_208, value_211], 3)
            local_t2p_l1047_ebda1aa032_212 = _Cell(value_212)
            value_214 = local_t2p_l1047_ebda1aa032_212
            value_215 = value_214
            value_216 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_200, value_201, value_202, value_215, True)
            value_217 = value_216
        else:
            pass
        value_218 = local_t2p_l1028_479a90378c_10
        value_219 = _Cell(value_218)
        value_220 = local_t2p_l1030_27ce635381_14
        value_221 = _Cell(value_220)
        value_222 = local_t2p_l1032_ef2c76b35d_18
        value_223 = _Cell(value_222)
        value_224 = local_t2p_l1034_89709077ed_22
        value_225 = _Cell(value_224)
        value_226 = local_t2p_l1035_96afe2a29e_24
        value_227 = _Cell(value_226)
        def value_228(capture0, capture1, capture2, capture3, capture4):
            def invoke(argument5, argument6, argument7, argument8):
                return unit_b7330de0a65b.fn_chunk_react_virtual_mjs_t2p_call_4545____b6fa57e79a(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5), _Cell(argument6), _Cell(argument7), _Cell(argument8))
            def clone():
                value_229 = capture0._value if not capture0._state else capture0.get()
                value_230 = _Cell(value_229)
                value_231 = capture1._value if not capture1._state else capture1.get()
                value_232 = _Cell(value_231)
                value_233 = capture2._value if not capture2._state else capture2.get()
                value_234 = _Cell(value_233)
                value_235 = capture3._value if not capture3._state else capture3.get()
                value_236 = _Cell(value_235)
                value_237 = capture4._value if not capture4._state else capture4.get()
                value_238 = _Cell(value_237)
                return value_228(value_230, value_232, value_234, value_236, value_238)
            return _Function(unit_b7330de0a65b.fn_chunk_react_virtual_mjs_t2p_call_4545____b6fa57e79a, invoke, clone, state._function_code(unit_b7330de0a65b.fn_chunk_react_virtual_mjs_t2p_call_4545____b6fa57e79a), (state, capture0, capture1, capture2, capture3, capture4,))
        value_239 = value_228(value_219, value_221, value_223, value_225, value_227)
        value_240 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 0.0, "()=>{element.removeEventListener(`scroll`,handler);if(registerScrollendEvent)element.removeEventListener(`scrollend`,endHandler);fallback?.cancel()}", False, True, value_239, True)
        return value_240
        value_241 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_241
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_call_4897____f1d4c0624f = False
def fn_chunk_react_virtual_mjs_t2p_call_4897____f1d4c0624f(state, local_t2p_l1099_8ad209721c_0, local_t2p_l1100_f951e1fb31_1, local_t2p_l1101_34f40f1705_2, local_t2p_l1102_f3c56e2d52_3, local_t2p_l1103_a74c1398dc_4, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_4897____f1d4c0624f"
    if not _by_value:
        local_t2p_l1099_8ad209721c_0 = local_t2p_l1099_8ad209721c_0._value if not local_t2p_l1099_8ad209721c_0._state else local_t2p_l1099_8ad209721c_0.get()
        local_t2p_l1100_f951e1fb31_1 = local_t2p_l1100_f951e1fb31_1._value if not local_t2p_l1100_f951e1fb31_1._state else local_t2p_l1100_f951e1fb31_1.get()
        local_t2p_l1101_34f40f1705_2 = local_t2p_l1101_34f40f1705_2._value if not local_t2p_l1101_34f40f1705_2._state else local_t2p_l1101_34f40f1705_2.get()
        local_t2p_l1103_a74c1398dc_4 = local_t2p_l1103_a74c1398dc_4._value if not local_t2p_l1103_a74c1398dc_4._state else local_t2p_l1103_a74c1398dc_4.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_4897____f1d4c0624f, unit_51fda80c043a, unit_b7330de0a65b
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_4897____f1d4c0624f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_c as unit_b7330de0a65b
        _linked_fn_chunk_react_virtual_mjs_t2p_call_4897____f1d4c0624f = True
    try:
        value_6 = local_t2p_l1099_8ad209721c_0
        value_7 = local_t2p_l1103_a74c1398dc_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1100_f951e1fb31_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1101_34f40f1705_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l1103_a74c1398dc_4
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
        value_15 = local_t2p_l1103_a74c1398dc_4
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 1.0, True)
        value_17 = unit_b7330de0a65b.fn_chunk_react_virtual_mjs_t2p_fn_4897____ff7e4b6ea1(state, value_6, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_fn_7042____80647bd464 = False
def fn_chunk_react_virtual_mjs_t2p_fn_7042____80647bd464(state, local_t2p_l1474_7692a397d6_0, local_t2p_l1475_3ec11760ae_1, local_t2p_l1476_18da7eec56_2, local_t2p_l1477_e6f7eae089_3, local_t2p_l1478_9de4f182bf_4, local_t2p_l1479_a540d97b25_5, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_7042____80647bd464"
    if not _by_value:
        local_t2p_l1474_7692a397d6_0 = local_t2p_l1474_7692a397d6_0._value if not local_t2p_l1474_7692a397d6_0._state else local_t2p_l1474_7692a397d6_0.get()
        local_t2p_l1475_3ec11760ae_1 = local_t2p_l1475_3ec11760ae_1._value if not local_t2p_l1475_3ec11760ae_1._state else local_t2p_l1475_3ec11760ae_1.get()
        local_t2p_l1479_a540d97b25_5 = local_t2p_l1479_a540d97b25_5._value if not local_t2p_l1479_a540d97b25_5._state else local_t2p_l1479_a540d97b25_5.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_7042____80647bd464, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_e42c445a551a, unit_fa6768f26563
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_7042____80647bd464:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_b as unit_e42c445a551a
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_7042____80647bd464 = True
    try:
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "run", False, True)
        local_t2p_l1480_981f205935_7 = value_7
        value_9 = local_t2p_l1480_981f205935_7
        value_10 = local_t2p_l1474_7692a397d6_0
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l1475_3ec11760ae_1
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l1479_a540d97b25_5
        value_15 = _Cell(value_14)
        def value_16(capture0, capture1, capture2):
            def invoke(argument3, argument4, argument5, argument6):
                return unit_e42c445a551a.fn_chunk_react_virtual_mjs_t2p_call_7060____fa99d41909(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
            def clone():
                value_17 = capture0._value if not capture0._state else capture0.get()
                value_18 = _Cell(value_17)
                value_19 = capture1._value if not capture1._state else capture1.get()
                value_20 = _storage._copy_e18b50ad06c684(value_19, True)
                value_21 = _Cell(value_20)
                value_22 = capture2._value if not capture2._state else capture2.get()
                value_23 = _storage._copy_e18b50ad06c684(value_22, True)
                value_24 = _Cell(value_23)
                return value_16(value_18, value_21, value_24)
            return _Function(unit_e42c445a551a.fn_chunk_react_virtual_mjs_t2p_call_7060____fa99d41909, invoke, clone, state._function_code(unit_e42c445a551a.fn_chunk_react_virtual_mjs_t2p_call_7060____fa99d41909), (state, capture0, capture1, capture2,))
        value_25 = value_16(value_11, value_13, value_15)
        value_26 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "run", 0.0, "()=>{const node=entry.target;const index=this.indexFromElement(node);if(!node.isConnected){this.observer.unobserve(node);for(const[cacheKey,cachedNode]of this.elementsCache)if(cachedNode===node){this.elementsCache.delete(cacheKey);break}return}if(!this.isIndexInRange(index))return;if(this.shouldMeasureDuringScroll(index))this.resizeItem(index,this.options.measureElement(node,entry,this))}", False, True, value_25, True)
        value_27 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_9, value_26, True)
        value_28 = local_t2p_l1475_3ec11760ae_1
        value_29 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_28, "options", True)
        value_30 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_29, "useAnimationFrameWithResizeObserver", True)
        value_31 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_30, True)
        if value_31:
            value_33 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "requestAnimationFrame", True, True)
            value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_35 = local_t2p_l1480_981f205935_7
            value_36 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_35, True)
            value_37 = _Cell(value_36)
            value_38 = _Vector([value_37], 1)
            local_t2p_l1481_4fb054f1df_38 = _Cell(value_38)
            value_40 = local_t2p_l1481_4fb054f1df_38
            value_41 = value_40
            value_42 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_33, value_34, value_41, "requestAnimationFrame", True, True)
            value_32 = value_42
        else:
            value_43 = local_t2p_l1480_981f205935_7
            value_44 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_43, True)
            value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_46 = _Vector([], 0)
            local_t2p_l1482_aa6db7a8dd_46 = _Cell(value_46)
            value_48 = local_t2p_l1482_aa6db7a8dd_46
            value_49 = value_48
            value_50 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_44, value_45, value_49, "run", True, True)
            value_32 = value_50
        value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_51
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_fn_27482____796a364929 = False
def fn_chunk_react_virtual_mjs_t2p_fn_27482____796a364929(state, local_t2p_l3508_14f6fda606_0, local_t2p_l3509_788933d7f7_1, local_t2p_l3510_586e24daff_2, local_t2p_l3511_9738c226ab_3, local_t2p_l3512_a2e7c0e192_4, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_27482____796a364929"
    if not _by_value:
        local_t2p_l3512_a2e7c0e192_4 = local_t2p_l3512_a2e7c0e192_4._value if not local_t2p_l3512_a2e7c0e192_4._state else local_t2p_l3512_a2e7c0e192_4.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_27482____796a364929, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_27482____796a364929:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_27482____796a364929 = True
    try:
        value_6 = local_t2p_l3512_a2e7c0e192_4
        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        value_8 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_6, value_7, True)
        value_9 = not (value_8)
        value_10 = value_9
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_10,))
        return value_11
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_fn_27592____8d0eaae69f = False
def fn_chunk_react_virtual_mjs_t2p_fn_27592____8d0eaae69f(state, local_t2p_l3574_14e620f517_0, local_t2p_l3575_3c3b1571fb_1, local_t2p_l3576_49738b6733_2, local_t2p_l3577_d234fabb1c_3, local_t2p_l3578_65c3bac1b9_4, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_27592____8d0eaae69f"
    if not _by_value:
        local_t2p_l3575_3c3b1571fb_1 = local_t2p_l3575_3c3b1571fb_1._value if not local_t2p_l3575_3c3b1571fb_1._state else local_t2p_l3575_3c3b1571fb_1.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_27592____8d0eaae69f, unit_232313f05355, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_27592____8d0eaae69f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_27592____8d0eaae69f = True
    try:
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "snapshot", False, True)
        local_t2p_l3579_bbf169cd2e_6 = value_6
        value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "m", False, True)
        local_t2p_l3580_bc63e2169a_8 = value_8
        value_10 = local_t2p_l3579_bbf169cd2e_6
        value_11 = _Vector([], 0)
        local_t2p_l3581_711811e5e0_11 = _Cell(value_11)
        value_13 = local_t2p_l3581_711811e5e0_11
        value_14 = value_13
        value_15 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_14, True)
        value_16 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_10, value_15, True)
        value_17 = local_t2p_l3575_3c3b1571fb_1
        value_18 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_17, "itemSizeCache", True)
        value_19 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_18, "size", True)
        value_20 = 0.0
        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_20,))
        value_22 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_19, value_21, True)
        value_23 = value_22
        value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_23,))
        value_25 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_24, True)
        if value_25:
            value_26 = local_t2p_l3579_bbf169cd2e_6
            value_27 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_26, True)
            raise _Return(value_27)
        else:
            pass
        value_28 = local_t2p_l3580_bc63e2169a_8
        value_29 = local_t2p_l3575_3c3b1571fb_1
        local_t2p_l3582_87688dc10b_29 = value_29
        value_31 = local_t2p_l3582_87688dc10b_29
        value_32 = "getMeasurements"
        value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_32,))
        value_34 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_31, value_33, True)
        local_t2p_l3583_f4c84553e2_34 = value_34
        value_36 = local_t2p_l3582_87688dc10b_29
        value_37 = local_t2p_l3583_f4c84553e2_34
        value_38 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_36, value_37, True)
        local_t2p_l3584_2ca8b0ef2b_38 = value_38
        value_40 = local_t2p_l3584_2ca8b0ef2b_38
        value_41 = local_t2p_l3582_87688dc10b_29
        value_42 = local_t2p_l3583_f4c84553e2_34
        value_43 = _Vector([], 0)
        local_t2p_l3585_0b5c79c602_43 = _Cell(value_43)
        value_45 = local_t2p_l3585_0b5c79c602_43
        value_46 = value_45
        value_47 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_40, value_41, value_42, value_46, True)
        value_48 = value_47
        value_49 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_28, value_48, True)
        value_50 = local_t2p_l3580_bc63e2169a_8
        value_51 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_50, True)
        value_52 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_284206____aeeee07127(state, value_51, True)
        local_t2p_l3586_cedf7f0c83_52 = value_52
        value_54 = local_t2p_l3586_cedf7f0c83_52
        value_55 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_54, 0.0, True)
        local_t2p_l3587_3558b08da3_55 = value_55
        value_57 = None
        try:
            try:
                while True:
                    value_59 = local_t2p_l3587_3558b08da3_55
                    value_60 = value_59 >= 0.0
                    value_61 = value_60
                    if not value_61:
                        break
                    try:
                        def value_62():
                            nonlocal local_t2p_l3575_3c3b1571fb_1, local_t2p_l3587_3558b08da3_55
                            value_63 = local_t2p_l3586_cedf7f0c83_52
                            value_64 = local_t2p_l3587_3558b08da3_55
                            value_65 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da(state, value_63, value_64, True)
                            local_t2p_l3588_342bdf429a_65 = value_65
                            value_67 = local_t2p_l3588_342bdf429a_65
                            local_t2p_l3589_705636df02_67 = value_67
                            value_69 = local_t2p_l3589_705636df02_67
                            value_70 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_69, True)
                            if value_70:
                                value_72 = local_t2p_l3575_3c3b1571fb_1
                                value_73 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_72, "itemSizeCache", True)
                                local_t2p_l3590_a41735fff0_73 = value_73
                                value_75 = local_t2p_l3590_a41735fff0_73
                                value_76 = "has"
                                value_77 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_76,))
                                value_78 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_75, value_77, True)
                                local_t2p_l3591_6edc6adfc7_78 = value_78
                                value_80 = local_t2p_l3590_a41735fff0_73
                                value_81 = local_t2p_l3591_6edc6adfc7_78
                                value_82 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_80, value_81, True)
                                local_t2p_l3592_c1b0930991_82 = value_82
                                value_84 = local_t2p_l3592_c1b0930991_82
                                value_85 = local_t2p_l3590_a41735fff0_73
                                value_86 = local_t2p_l3591_6edc6adfc7_78
                                value_87 = local_t2p_l3588_342bdf429a_65
                                value_88 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_87, "key", True)
                                value_89 = _Cell(value_88)
                                value_90 = _Vector([value_89], 1)
                                local_t2p_l3593_4711776dfb_90 = _Cell(value_90)
                                value_92 = local_t2p_l3593_4711776dfb_90
                                value_93 = value_92
                                value_94 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_84, value_85, value_86, value_93, True)
                                value_95 = value_94
                                value_71 = value_95
                            else:
                                value_96 = local_t2p_l3589_705636df02_67
                                value_71 = value_96
                            value_97 = value_71
                            value_98 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_97, True)
                            if value_98:
                                value_99 = local_t2p_l3579_bbf169cd2e_6
                                value_100 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_99, True)
                                local_t2p_l3594_412c319140_100 = value_100
                                value_102 = local_t2p_l3594_412c319140_100
                                value_103 = "push"
                                value_104 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_103,))
                                value_105 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_102, value_104, True)
                                local_t2p_l3595_342de6727a_105 = value_105
                                value_107 = local_t2p_l3594_412c319140_100
                                value_108 = local_t2p_l3595_342de6727a_105
                                value_109 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_107, value_108, True)
                                local_t2p_l3596_87c73fa29a_109 = value_109
                                value_111 = local_t2p_l3596_87c73fa29a_109
                                value_112 = local_t2p_l3594_412c319140_100
                                value_113 = local_t2p_l3595_342de6727a_105
                                value_114 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                                local_t2p_l3597_e50f116729_114 = value_114
                                value_116 = local_t2p_l3597_e50f116729_114
                                value_117 = local_t2p_l3588_342bdf429a_65
                                value_118 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_117, "index", True)
                                value_119 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_116, "index", value_118, True)
                                value_120 = local_t2p_l3597_e50f116729_114
                                value_121 = local_t2p_l3588_342bdf429a_65
                                value_122 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_121, "key", True)
                                value_123 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_120, "key", value_122, True)
                                value_124 = local_t2p_l3597_e50f116729_114
                                value_125 = local_t2p_l3588_342bdf429a_65
                                value_126 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_125, "start", True)
                                value_127 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_124, "start", value_126, True)
                                value_128 = local_t2p_l3597_e50f116729_114
                                value_129 = local_t2p_l3588_342bdf429a_65
                                value_130 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_129, "size", True)
                                value_131 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_128, "size", value_130, True)
                                value_132 = local_t2p_l3597_e50f116729_114
                                value_133 = local_t2p_l3588_342bdf429a_65
                                value_134 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_133, "end", True)
                                value_135 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_132, "end", value_134, True)
                                value_136 = local_t2p_l3597_e50f116729_114
                                value_137 = local_t2p_l3588_342bdf429a_65
                                value_138 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_137, "lane", True)
                                value_139 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_136, "lane", value_138, True)
                                value_140 = local_t2p_l3597_e50f116729_114
                                value_141 = value_140
                                value_142 = _Cell(value_141)
                                value_143 = _Vector([value_142], 1)
                                local_t2p_l3598_14812506e4_143 = _Cell(value_143)
                                value_145 = local_t2p_l3598_14812506e4_143
                                value_146 = value_145
                                value_147 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_111, value_112, value_113, value_146, True)
                                value_148 = value_147
                            else:
                                pass
                        value_62()
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        def value_149():
                            nonlocal local_t2p_l3575_3c3b1571fb_1, local_t2p_l3587_3558b08da3_55
                            value_150 = local_t2p_l3586_cedf7f0c83_52
                            value_151 = local_t2p_l3587_3558b08da3_55
                            value_152 = value_151 + 1.0
                            value_153 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_150, value_152, True)
                            local_t2p_l3587_3558b08da3_55 = value_153
                        value_149()
                    except _Continue:
                        continue
                    except _Break:
                        break
            except _Thrown as value_58:
                if value_58.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l3599_59742fc62b_153 = _Cell(value_58.value)
                    value_155 = None
                    try:
                        try:
                            def value_157():
                                nonlocal local_t2p_l3575_3c3b1571fb_1, local_t2p_l3587_3558b08da3_55
                                value_158 = local_t2p_l3586_cedf7f0c83_52
                                value_159 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_158, True)
                            value_157()
                        except _Thrown as value_156:
                            if value_156.type_key == "_exception_e18b50ad06c684":
                                local_t2p_l3600_79c229dcbd_159 = _Cell(value_156.value)
                            else:
                                raise
                    except BaseException as value_156:
                        value_155 = value_156
                    if not isinstance(value_155, (_Exit, _Abort)):
                        try:
                            with _Unwinding(state, value_155):
                                pass
                        except BaseException as value_156:
                            value_155 = value_156
                    if value_155 is not None:
                        raise value_155
                    value_161 = local_t2p_l3599_59742fc62b_153._value if not local_t2p_l3599_59742fc62b_153._state else local_t2p_l3599_59742fc62b_153.get()
                    raise _Thrown("_exception_e18b50ad06c684", value_161, True)
                else:
                    raise
        except BaseException as value_58:
            value_57 = value_58
        if not isinstance(value_57, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_57):
                    value_162 = local_t2p_l3586_cedf7f0c83_52
                    value_163 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_162, True)
            except BaseException as value_58:
                value_57 = value_58
        if value_57 is not None:
            raise value_57
        value_164 = local_t2p_l3579_bbf169cd2e_6
        value_165 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_164, True)
        raise _Return(value_165)
        value_166 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_166)
        return None
    except _Return as returned:
        return returned.value
