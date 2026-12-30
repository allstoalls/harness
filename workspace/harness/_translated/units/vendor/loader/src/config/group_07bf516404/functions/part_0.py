# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_loader_src_config_group_ts_t2p_as_08da5fdebf = False
def fn_vendor_loader_src_config_group_ts_t2p_as_08da5fdebf(state, local_t2p_l47_e24738c294_0, local_t2p_l48_6e13c3f6c3_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_group_ts_t2p_as_08da5fdebf"
    if not _by_value:
        local_t2p_l47_e24738c294_0 = local_t2p_l47_e24738c294_0._value if not local_t2p_l47_e24738c294_0._state else local_t2p_l47_e24738c294_0.get()
        local_t2p_l48_6e13c3f6c3_1 = local_t2p_l48_6e13c3f6c3_1._value if not local_t2p_l48_6e13c3f6c3_1._state else local_t2p_l48_6e13c3f6c3_1.get()
    global _linked_fn_vendor_loader_src_config_group_ts_t2p_as_08da5fdebf, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_5f1acd6a945c, unit_73e301235121, unit_74c57addc6ff, unit_a28d0c353178, unit_a3f5c78ce292, unit_af0c78dd9a56
    if not _linked_fn_vendor_loader_src_config_group_ts_t2p_as_08da5fdebf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from harness._translated.units.vendor.loader.src.config import entry_b2658ad0dc as unit_74c57addc6ff
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from harness._translated.units.vendor.loader.src.config.group_07bf516404.functions import part_e as unit_af0c78dd9a56
        _linked_fn_vendor_loader_src_config_group_ts_t2p_as_08da5fdebf = True
    try:
        value_3 = local_t2p_l48_6e13c3f6c3_1
        value_4 = local_t2p_l48_6e13c3f6c3_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_4, True)
        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_5, "tree", True)
        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_6, "store", True)
        local_t2p_l49_dfa465f779_7 = value_7
        value_9 = local_t2p_l48_6e13c3f6c3_1
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_9, "id_1075", True)
        local_t2p_l50_a93244f920_10 = value_10
        value_12 = local_t2p_l49_dfa465f779_7
        value_13 = local_t2p_l50_a93244f920_10
        value_14 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_12, value_13, True)
        local_t2p_l51_495981ac44_14 = value_14
        value_16 = local_t2p_l51_495981ac44_14
        value_17 = value_16.tag
        value_18 = value_17 == 0
        value_19 = value_18
        if not value_18:
            value_20 = local_t2p_l51_495981ac44_14
            value_21 = value_20.tag
            value_22 = value_21 == 1
            value_19 = value_22
        if value_19:
            value_24 = state.global_vendor_loader_src_config_entry_ts_t2p_mo_d3ca4d3e8b
            value_24 = value_24._value if not value_24._state else value_24.get()
            value_25 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_24, "Entry", "Entry", True)
            value_26 = local_t2p_l48_6e13c3f6c3_1
            value_27 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_26, True)
            value_28 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_27, "ctx", True)
            value_29 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_28, "loader", True)
            value_30 = _Cell(value_29)
            value_31 = _Vector([value_30], 1)
            local_t2p_l52_4223434bf1_31 = _Cell(value_31)
            value_33 = local_t2p_l52_4223434bf1_31
            value_34 = value_33
            value_35 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_25, value_34, True)
            local_t2p_l53_5fc9cb59f5_35 = value_35
            value_37 = local_t2p_l49_dfa465f779_7
            value_38 = local_t2p_l50_a93244f920_10
            value_39 = local_t2p_l53_5fc9cb59f5_35
            value_40 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_37, value_38, value_39, True, True)
            value_41 = local_t2p_l53_5fc9cb59f5_35
            value_42 = value_41
            value_23 = value_42
        else:
            value_43 = local_t2p_l51_495981ac44_14
            value_23 = value_43
        value_44 = value_23
        value_45 = value_44
        value_46 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_45, True)
        value_47 = local_t2p_l48_6e13c3f6c3_1
        value_48 = local_t2p_l47_e24738c294_0
        value_49 = _Cell(value_48)
        def value_50(capture0):
            def invoke(argument1):
                return unit_af0c78dd9a56.fn_vendor_loader_src_config_group_ts_t2p_as_a2fc7ac8bf(state, capture0, _Cell(argument1))
            def clone():
                value_51 = capture0._value if not capture0._state else capture0.get()
                value_52 = _Cell(value_51)
                return value_50(value_52)
            return _Function(unit_af0c78dd9a56.fn_vendor_loader_src_config_group_ts_t2p_as_a2fc7ac8bf, invoke, clone, state._function_code(unit_af0c78dd9a56.fn_vendor_loader_src_config_group_ts_t2p_as_a2fc7ac8bf), (state, capture0,))
        value_53 = value_50(value_49)
        value_54 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_47, value_53, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_group_ts_t2p_ca_551b669dad = False
def fn_vendor_loader_src_config_group_ts_t2p_ca_551b669dad(state, local_t2p_l111_90fcc95819_0, local_t2p_l112_d2555c70f0_1, local_t2p_l113_2af19f2002_2, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_group_ts_t2p_ca_551b669dad"
    if not _by_value:
        local_t2p_l111_90fcc95819_0 = local_t2p_l111_90fcc95819_0._value if not local_t2p_l111_90fcc95819_0._state else local_t2p_l111_90fcc95819_0.get()
        local_t2p_l112_d2555c70f0_1 = local_t2p_l112_d2555c70f0_1._value if not local_t2p_l112_d2555c70f0_1._state else local_t2p_l112_d2555c70f0_1.get()
        local_t2p_l113_2af19f2002_2 = local_t2p_l113_2af19f2002_2._value if not local_t2p_l113_2af19f2002_2._state else local_t2p_l113_2af19f2002_2.get()
    global _linked_fn_vendor_loader_src_config_group_ts_t2p_ca_551b669dad, unit_51fda80c043a, unit_a08a743a62ea
    if not _linked_fn_vendor_loader_src_config_group_ts_t2p_ca_551b669dad:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.loader.src.config.group_07bf516404.functions import part_7 as unit_a08a743a62ea
        _linked_fn_vendor_loader_src_config_group_ts_t2p_ca_551b669dad = True
    try:
        value_4 = local_t2p_l111_90fcc95819_0
        value_5 = _Cell(value_4)
        value_6 = local_t2p_l112_d2555c70f0_1
        value_7 = local_t2p_l113_2af19f2002_2
        value_8 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_7, 0.0, True)
        value_9 = unit_a08a743a62ea.fn_vendor_loader_src_config_group_ts_t2p_me_353ca4c8d5(state, value_5, value_6, value_8, True)
        return value_9
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_group_ts_t2p_ca_22960ce32d = False
def fn_vendor_loader_src_config_group_ts_t2p_ca_22960ce32d(state, local_t2p_l339_697156627f_0, local_t2p_l340_8671252379_1, local_t2p_l341_e05c5baa67_2, local_t2p_l342_b343c6b969_3, local_t2p_l343_a5205c3b57_4, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_group_ts_t2p_ca_22960ce32d"
    if not _by_value:
        local_t2p_l339_697156627f_0 = local_t2p_l339_697156627f_0._value if not local_t2p_l339_697156627f_0._state else local_t2p_l339_697156627f_0.get()
        local_t2p_l340_8671252379_1 = local_t2p_l340_8671252379_1._value if not local_t2p_l340_8671252379_1._state else local_t2p_l340_8671252379_1.get()
        local_t2p_l341_e05c5baa67_2 = local_t2p_l341_e05c5baa67_2._value if not local_t2p_l341_e05c5baa67_2._state else local_t2p_l341_e05c5baa67_2.get()
        local_t2p_l343_a5205c3b57_4 = local_t2p_l343_a5205c3b57_4._value if not local_t2p_l343_a5205c3b57_4._state else local_t2p_l343_a5205c3b57_4.get()
    global _linked_fn_vendor_loader_src_config_group_ts_t2p_ca_22960ce32d, unit_51fda80c043a, unit_939499ec50a1
    if not _linked_fn_vendor_loader_src_config_group_ts_t2p_ca_22960ce32d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.loader.src.config.group_07bf516404.functions import part_6 as unit_939499ec50a1
        _linked_fn_vendor_loader_src_config_group_ts_t2p_ca_22960ce32d = True
    try:
        value_6 = local_t2p_l339_697156627f_0
        value_7 = _Cell(value_6)
        value_8 = local_t2p_l343_a5205c3b57_4
        value_9 = _Cell(value_8)
        value_10 = local_t2p_l340_8671252379_1
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l341_e05c5baa67_2
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l343_a5205c3b57_4
        value_15 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_14, 0.0, True)
        value_16 = unit_939499ec50a1.fn_vendor_loader_src_config_group_ts_t2p_fn_c5b36ee84c(state, value_7, value_9, value_11, value_13, value_15, True)
        return value_16
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_group_ts_t2p_as_8c04ee3bd0 = False
def fn_vendor_loader_src_config_group_ts_t2p_as_8c04ee3bd0(state, local_t2p_l354_3cc7795cc5_0, local_t2p_l355_f589554cb5_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_group_ts_t2p_as_8c04ee3bd0"
    if not _by_value:
        local_t2p_l354_3cc7795cc5_0 = local_t2p_l354_3cc7795cc5_0._value if not local_t2p_l354_3cc7795cc5_0._state else local_t2p_l354_3cc7795cc5_0.get()
        local_t2p_l355_f589554cb5_1 = local_t2p_l355_f589554cb5_1._value if not local_t2p_l355_f589554cb5_1._state else local_t2p_l355_f589554cb5_1.get()
    global _linked_fn_vendor_loader_src_config_group_ts_t2p_as_8c04ee3bd0, unit_259fa5880ff7, unit_4d89f1d7a209, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_group_ts_t2p_as_8c04ee3bd0:
        from harness._translated.units.vendor.loader.src.config.group_07bf516404.functions import part_1 as unit_259fa5880ff7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_group_ts_t2p_as_8c04ee3bd0 = True
    try:
        value_3 = local_t2p_l355_f589554cb5_1
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_3, True)
        local_t2p_l356_bd67c8ae33_4 = value_4
        value_6 = "data"
        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_6,))
        local_t2p_l357_942e417ea2_7 = value_7
        value_9 = local_t2p_l355_f589554cb5_1
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_9, "config_3184", True)
        local_t2p_l358_0a0b7adb78_10 = value_10
        value_12 = local_t2p_l356_bd67c8ae33_4
        value_13 = local_t2p_l357_942e417ea2_7
        value_14 = local_t2p_l358_0a0b7adb78_10
        value_15 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_12, value_13, value_14, True, True)
        value_16 = local_t2p_l358_0a0b7adb78_10
        value_17 = value_16
        value_18 = value_17
        value_19 = local_t2p_l355_f589554cb5_1
        value_20 = local_t2p_l354_3cc7795cc5_0
        value_21 = _Cell(value_20)
        def value_22(capture0):
            def invoke(argument1):
                return unit_259fa5880ff7.fn_vendor_loader_src_config_group_ts_t2p_as_f5453ebb61(state, capture0, _Cell(argument1))
            def clone():
                value_23 = capture0._value if not capture0._state else capture0.get()
                value_24 = _Cell(value_23)
                return value_22(value_24)
            return _Function(unit_259fa5880ff7.fn_vendor_loader_src_config_group_ts_t2p_as_f5453ebb61, invoke, clone, state._function_code(unit_259fa5880ff7.fn_vendor_loader_src_config_group_ts_t2p_as_f5453ebb61), (state, capture0,))
        value_25 = value_22(value_21)
        value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_19, value_25, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_group_ts_t2p_ct_092d3004af = False
def fn_vendor_loader_src_config_group_ts_t2p_ct_092d3004af(state, local_t2p_l388_6f31287587_0, local_t2p_l389_3da7494dc8_1, local_t2p_l390_a7b6cdc305_2, local_t2p_l391_0a6d4143c5_3, local_t2p_l392_0156687b58_4, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_group_ts_t2p_ct_092d3004af"
    if not _by_value:
        local_t2p_l389_3da7494dc8_1 = local_t2p_l389_3da7494dc8_1._value if not local_t2p_l389_3da7494dc8_1._state else local_t2p_l389_3da7494dc8_1.get()
        local_t2p_l390_a7b6cdc305_2 = local_t2p_l390_a7b6cdc305_2._value if not local_t2p_l390_a7b6cdc305_2._state else local_t2p_l390_a7b6cdc305_2.get()
        local_t2p_l391_0a6d4143c5_3 = local_t2p_l391_0a6d4143c5_3._value if not local_t2p_l391_0a6d4143c5_3._state else local_t2p_l391_0a6d4143c5_3.get()
    global _linked_fn_vendor_loader_src_config_group_ts_t2p_ct_092d3004af, unit_4d89f1d7a209, unit_51fda80c043a, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_config_group_ts_t2p_ct_092d3004af:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_config_group_ts_t2p_ct_092d3004af = True
    try:
        value_6 = local_t2p_l389_3da7494dc8_1
        value_7 = local_t2p_l390_a7b6cdc305_2
        value_8 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSet_44749____416c63e2ff(state, value_6, "ctx", value_7, True)
        value_9 = local_t2p_l389_3da7494dc8_1
        value_10 = local_t2p_l391_0a6d4143c5_3
        value_11 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSet_44749____416c63e2ff(state, value_9, "tree", value_10, True)
        value_12 = local_t2p_l389_3da7494dc8_1
        value_13 = _Vector([], 0)
        local_t2p_l393_684f42a4bb_13 = _Cell(value_13)
        value_15 = local_t2p_l393_684f42a4bb_13
        value_16 = value_15
        value_17 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_16, True)
        value_18 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsDefineClassField_36923__14090ffac0(state, value_12, "data", value_17, True)
        value_19 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "entry", False, True)
        local_t2p_l394_ee865972b1_19 = value_19
        value_21 = local_t2p_l394_ee865972b1_19
        value_22 = local_t2p_l390_a7b6cdc305_2
        value_23 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_22, "fiber", True)
        value_24 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_23, "entry", True)
        value_25 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_21, value_24, True)
        value_26 = local_t2p_l394_ee865972b1_19
        value_27 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_26, True)
        value_28 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_27, True)
        if value_28:
            value_29 = local_t2p_l394_ee865972b1_19
            value_30 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_29, True)
            local_t2p_l395_a63f6b0a08_30 = value_30
            value_32 = "subgroup"
            value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_32,))
            local_t2p_l396_9ca710b6bd_33 = value_33
            value_35 = local_t2p_l389_3da7494dc8_1
            local_t2p_l397_42544d1d8d_35 = value_35
            value_37 = local_t2p_l395_a63f6b0a08_30
            value_38 = local_t2p_l396_9ca710b6bd_33
            value_39 = local_t2p_l397_42544d1d8d_35
            value_40 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_37, value_38, value_39, True, True)
            value_41 = local_t2p_l397_42544d1d8d_35
            value_42 = value_41
            value_43 = value_42
        else:
            pass
        value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_44
        return None
    except _Return as returned:
        return returned.value
