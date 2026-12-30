# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_loader_src_config_isolate_ts_t2p__098044e553 = False
def fn_vendor_loader_src_config_isolate_ts_t2p__098044e553(state, local_t2p_l134_a802cd0be7_0, local_t2p_l135_096085a258_1, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__098044e553"
    if not _by_value:
        local_t2p_l135_096085a258_1 = local_t2p_l135_096085a258_1._value if not local_t2p_l135_096085a258_1._state else local_t2p_l135_096085a258_1.get()
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__098044e553, unit_51fda80c043a, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__098044e553:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__098044e553 = True
    try:
        value_3 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        local_t2p_l136_ae846fa7aa_3 = value_3
        value_5 = local_t2p_l136_ae846fa7aa_3
        value_6 = "keys"
        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_6,))
        value_8 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_5, value_7, True)
        local_t2p_l137_81d478ef98_8 = value_8
        value_10 = local_t2p_l136_ae846fa7aa_3
        value_11 = local_t2p_l137_81d478ef98_8
        value_12 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_10, value_11, True)
        local_t2p_l138_ca7e7b6362_12 = value_12
        value_14 = local_t2p_l138_ca7e7b6362_12
        value_15 = local_t2p_l136_ae846fa7aa_3
        value_16 = local_t2p_l137_81d478ef98_8
        value_17 = local_t2p_l135_096085a258_1
        value_18 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_17, "store", True)
        value_19 = _Cell(value_18)
        value_20 = _Vector([value_19], 1)
        local_t2p_l139_5521bc3a57_20 = _Cell(value_20)
        value_22 = local_t2p_l139_5521bc3a57_20
        value_23 = value_22
        value_24 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_14, value_15, value_16, value_23, True)
        value_25 = value_24
        value_26 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_25, "length", True)
        return value_26
        value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_27
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__c76590cd4e = False
def fn_vendor_loader_src_config_isolate_ts_t2p__c76590cd4e(state, local_t2p_l157_50fb04dc1b_0, local_t2p_l158_d72a5b5a82_1, local_t2p_l159_6525af1b89_2, local_t2p_l160_dba3228c45_3, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__c76590cd4e"
    if not _by_value:
        local_t2p_l157_50fb04dc1b_0 = local_t2p_l157_50fb04dc1b_0._value if not local_t2p_l157_50fb04dc1b_0._state else local_t2p_l157_50fb04dc1b_0.get()
        local_t2p_l158_d72a5b5a82_1 = local_t2p_l158_d72a5b5a82_1._value if not local_t2p_l158_d72a5b5a82_1._state else local_t2p_l158_d72a5b5a82_1.get()
        local_t2p_l159_6525af1b89_2 = local_t2p_l159_6525af1b89_2._value if not local_t2p_l159_6525af1b89_2._state else local_t2p_l159_6525af1b89_2.get()
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__c76590cd4e, unit_b9779561961f
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__c76590cd4e:
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_d as unit_b9779561961f
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__c76590cd4e = True
    try:
        value_5 = local_t2p_l157_50fb04dc1b_0
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l159_6525af1b89_2
        value_8 = local_t2p_l158_d72a5b5a82_1
        value_9 = _Cell(value_8)
        value_10 = unit_b9779561961f.fn_vendor_loader_src_config_isolate_ts_t2p__0a033fbe7d(state, value_6, value_7, value_9, True)
        return value_10
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__33f43f03a2 = False
def fn_vendor_loader_src_config_isolate_ts_t2p__33f43f03a2(state, local_t2p_l226_6c9e9c148d_0, local_t2p_l227_2d4d13c241_1, local_t2p_l228_6a7fb1bc94_2, local_t2p_l229_5aaa784563_3, local_t2p_l230_8e22a7c75d_4, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__33f43f03a2"
    if not _by_value:
        local_t2p_l226_6c9e9c148d_0 = local_t2p_l226_6c9e9c148d_0._value if not local_t2p_l226_6c9e9c148d_0._state else local_t2p_l226_6c9e9c148d_0.get()
        local_t2p_l227_2d4d13c241_1 = local_t2p_l227_2d4d13c241_1._value if not local_t2p_l227_2d4d13c241_1._state else local_t2p_l227_2d4d13c241_1.get()
        local_t2p_l228_6a7fb1bc94_2 = local_t2p_l228_6a7fb1bc94_2._value if not local_t2p_l228_6a7fb1bc94_2._state else local_t2p_l228_6a7fb1bc94_2.get()
        local_t2p_l229_5aaa784563_3 = local_t2p_l229_5aaa784563_3._value if not local_t2p_l229_5aaa784563_3._state else local_t2p_l229_5aaa784563_3.get()
        local_t2p_l230_8e22a7c75d_4 = local_t2p_l230_8e22a7c75d_4._value if not local_t2p_l230_8e22a7c75d_4._state else local_t2p_l230_8e22a7c75d_4.get()
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__33f43f03a2, unit_51fda80c043a, unit_d991cce2623a
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__33f43f03a2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_1 as unit_d991cce2623a
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__33f43f03a2 = True
    try:
        value_6 = local_t2p_l226_6c9e9c148d_0
        value_7 = local_t2p_l230_8e22a7c75d_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l227_2d4d13c241_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l228_6a7fb1bc94_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l229_5aaa784563_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l230_8e22a7c75d_4
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 0.0, True)
        value_17 = local_t2p_l230_8e22a7c75d_4
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 1.0, True)
        value_19 = local_t2p_l230_8e22a7c75d_4
        value_20 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_19, 2.0, True)
        value_21 = unit_d991cce2623a.fn_vendor_loader_src_config_isolate_ts_t2p__32800b449e(state, value_6, value_8, value_10, value_12, value_14, value_16, value_18, value_20, True)
        return value_21
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__97693b8ea6 = False
def fn_vendor_loader_src_config_isolate_ts_t2p__97693b8ea6(state, local_t2p_l257_5f50f1db47_0, local_t2p_l258_e93f55970c_1, local_t2p_l259_a965fa378c_2, local_t2p_l260_14554628c3_3, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__97693b8ea6"
    if not _by_value:
        local_t2p_l257_5f50f1db47_0 = local_t2p_l257_5f50f1db47_0._value if not local_t2p_l257_5f50f1db47_0._state else local_t2p_l257_5f50f1db47_0.get()
        local_t2p_l258_e93f55970c_1 = local_t2p_l258_e93f55970c_1._value if not local_t2p_l258_e93f55970c_1._state else local_t2p_l258_e93f55970c_1.get()
        local_t2p_l259_a965fa378c_2 = local_t2p_l259_a965fa378c_2._value if not local_t2p_l259_a965fa378c_2._state else local_t2p_l259_a965fa378c_2.get()
        local_t2p_l260_14554628c3_3 = local_t2p_l260_14554628c3_3._value if not local_t2p_l260_14554628c3_3._state else local_t2p_l260_14554628c3_3.get()
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__97693b8ea6, unit_1ff4e8910549, unit_3d0c4d3b503e, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__97693b8ea6:
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_8 as unit_1ff4e8910549
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__97693b8ea6 = True
    try:
        value_5 = local_t2p_l260_14554628c3_3
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_5, "entry_2917", True)
        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_6, "ctx", True)
        value_8 = local_t2p_l258_e93f55970c_1
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_8, True)
        value_10 = local_t2p_l260_14554628c3_3
        value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCell_4869____fdabf40607(state, value_10, "name_5236", True)
        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_11, True)
        value_13 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_9, value_12, True)
        value_14 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsDeleteKeyMode_354965____481a7d089b(state, value_7, value_13, True, True)
        value_15 = value_14
        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_15,))
        value_17 = local_t2p_l260_14554628c3_3
        value_18 = local_t2p_l257_5f50f1db47_0
        value_19 = _Cell(value_18)
        value_20 = local_t2p_l258_e93f55970c_1
        value_21 = _Cell(value_20)
        value_22 = local_t2p_l259_a965fa378c_2
        value_23 = _Cell(value_22)
        def value_24(capture0, capture1, capture2):
            def invoke(argument3):
                return unit_1ff4e8910549.fn_vendor_loader_src_config_isolate_ts_t2p__68b49eef45(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_25 = capture0._value if not capture0._state else capture0.get()
                value_26 = _storage._copy_e18b50ad06c684(value_25, True)
                value_27 = _Cell(value_26)
                value_28 = capture1._value if not capture1._state else capture1.get()
                value_29 = _Cell(value_28)
                value_30 = capture2._value if not capture2._state else capture2.get()
                value_31 = _Cell(value_30)
                return value_24(value_27, value_29, value_31)
            return _Function(unit_1ff4e8910549.fn_vendor_loader_src_config_isolate_ts_t2p__68b49eef45, invoke, clone, state._function_code(unit_1ff4e8910549.fn_vendor_loader_src_config_isolate_ts_t2p__68b49eef45), (state, capture0, capture1, capture2,))
        value_32 = value_24(value_19, value_21, value_23)
        value_33 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_17, value_32, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__65e25d84f0 = False
def fn_vendor_loader_src_config_isolate_ts_t2p__65e25d84f0(state, local_t2p_l261_2cf8e99793_0, local_t2p_l262_1a84a42345_1, local_t2p_l263_8a9df07565_2, local_t2p_l264_f5e4a8caf5_3, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__65e25d84f0"
    if not _by_value:
        local_t2p_l261_2cf8e99793_0 = local_t2p_l261_2cf8e99793_0._value if not local_t2p_l261_2cf8e99793_0._state else local_t2p_l261_2cf8e99793_0.get()
        local_t2p_l262_1a84a42345_1 = local_t2p_l262_1a84a42345_1._value if not local_t2p_l262_1a84a42345_1._state else local_t2p_l262_1a84a42345_1.get()
        local_t2p_l263_8a9df07565_2 = local_t2p_l263_8a9df07565_2._value if not local_t2p_l263_8a9df07565_2._state else local_t2p_l263_8a9df07565_2.get()
        local_t2p_l264_f5e4a8caf5_3 = local_t2p_l264_f5e4a8caf5_3._value if not local_t2p_l264_f5e4a8caf5_3._state else local_t2p_l264_f5e4a8caf5_3.get()
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__65e25d84f0, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__65e25d84f0:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__65e25d84f0 = True
    try:
        value_5 = local_t2p_l264_f5e4a8caf5_3
        value_6 = local_t2p_l261_2cf8e99793_0
        value_7 = _Cell(value_6)
        value_8 = local_t2p_l262_1a84a42345_1
        value_9 = _Cell(value_8)
        value_10 = local_t2p_l263_8a9df07565_2
        value_11 = _Cell(value_10)
        def value_12(capture0, capture1, capture2):
            def invoke(argument3):
                return fn_vendor_loader_src_config_isolate_ts_t2p__97693b8ea6(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_13 = capture0._value if not capture0._state else capture0.get()
                value_14 = _storage._copy_e18b50ad06c684(value_13, True)
                value_15 = _Cell(value_14)
                value_16 = capture1._value if not capture1._state else capture1.get()
                value_17 = _Cell(value_16)
                value_18 = capture2._value if not capture2._state else capture2.get()
                value_19 = _Cell(value_18)
                return value_12(value_15, value_17, value_19)
            return _Function(fn_vendor_loader_src_config_isolate_ts_t2p__97693b8ea6, invoke, clone, state._function_code(fn_vendor_loader_src_config_isolate_ts_t2p__97693b8ea6), (state, capture0, capture1, capture2,))
        value_20 = value_12(value_7, value_9, value_11)
        value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_5, value_20, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__f244abf571 = False
def fn_vendor_loader_src_config_isolate_ts_t2p__f244abf571(state, local_t2p_l305_b60955803d_0, local_t2p_l306_e215249c92_1, local_t2p_l307_165bfd6498_2, local_t2p_l308_3e54626ab3_3, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__f244abf571"
    if not _by_value:
        local_t2p_l305_b60955803d_0 = local_t2p_l305_b60955803d_0._value if not local_t2p_l305_b60955803d_0._state else local_t2p_l305_b60955803d_0.get()
        local_t2p_l306_e215249c92_1 = local_t2p_l306_e215249c92_1._value if not local_t2p_l306_e215249c92_1._state else local_t2p_l306_e215249c92_1.get()
        local_t2p_l307_165bfd6498_2 = local_t2p_l307_165bfd6498_2._value if not local_t2p_l307_165bfd6498_2._state else local_t2p_l307_165bfd6498_2.get()
        local_t2p_l308_3e54626ab3_3 = local_t2p_l308_3e54626ab3_3._value if not local_t2p_l308_3e54626ab3_3._state else local_t2p_l308_3e54626ab3_3.get()
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__f244abf571, unit_4e9905632483, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__f244abf571:
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_4 as unit_4e9905632483
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__f244abf571 = True
    try:
        value_5 = local_t2p_l308_3e54626ab3_3
        value_6 = local_t2p_l306_e215249c92_1
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_6, True)
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_5, value_7, True)
        value_9 = local_t2p_l308_3e54626ab3_3
        value_10 = local_t2p_l305_b60955803d_0
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l306_e215249c92_1
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l307_165bfd6498_2
        value_15 = _Cell(value_14)
        def value_16(capture0, capture1, capture2):
            def invoke(argument3):
                return unit_4e9905632483.fn_vendor_loader_src_config_isolate_ts_t2p__8ebbc0dcf6(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_17 = capture0._value if not capture0._state else capture0.get()
                value_18 = _storage._copy_e18b50ad06c684(value_17, True)
                value_19 = _Cell(value_18)
                value_20 = capture1._value if not capture1._state else capture1.get()
                value_21 = _Cell(value_20)
                value_22 = capture2._value if not capture2._state else capture2.get()
                value_23 = _Cell(value_22)
                return value_16(value_19, value_21, value_23)
            return _Function(unit_4e9905632483.fn_vendor_loader_src_config_isolate_ts_t2p__8ebbc0dcf6, invoke, clone, state._function_code(unit_4e9905632483.fn_vendor_loader_src_config_isolate_ts_t2p__8ebbc0dcf6), (state, capture0, capture1, capture2,))
        value_24 = value_16(value_11, value_13, value_15)
        value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_9, value_24, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__b5bdaa8545 = False
def fn_vendor_loader_src_config_isolate_ts_t2p__b5bdaa8545(state, local_t2p_l351_b2d5fd1391_0, local_t2p_l352_a99d0414e6_1, local_t2p_l353_e7ab0aad91_2, local_t2p_l354_3cc7795cc5_3, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__b5bdaa8545"
    if not _by_value:
        local_t2p_l351_b2d5fd1391_0 = local_t2p_l351_b2d5fd1391_0._value if not local_t2p_l351_b2d5fd1391_0._state else local_t2p_l351_b2d5fd1391_0.get()
        local_t2p_l352_a99d0414e6_1 = local_t2p_l352_a99d0414e6_1._value if not local_t2p_l352_a99d0414e6_1._state else local_t2p_l352_a99d0414e6_1.get()
        local_t2p_l353_e7ab0aad91_2 = local_t2p_l353_e7ab0aad91_2._value if not local_t2p_l353_e7ab0aad91_2._state else local_t2p_l353_e7ab0aad91_2.get()
        local_t2p_l354_3cc7795cc5_3 = local_t2p_l354_3cc7795cc5_3._value if not local_t2p_l354_3cc7795cc5_3._state else local_t2p_l354_3cc7795cc5_3.get()
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__b5bdaa8545, unit_4e9905632483, unit_51fda80c043a, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d7066306e858, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__b5bdaa8545:
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_4 as unit_4e9905632483
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_6 as unit_d7066306e858
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__b5bdaa8545 = True
    try:
        value_5 = local_t2p_l351_b2d5fd1391_0
        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_5, "reflect", True)
        local_t2p_l355_f589554cb5_6 = value_6
        value_8 = local_t2p_l355_f589554cb5_6
        value_9 = "notify"
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
        value_11 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_8, value_10, True)
        local_t2p_l356_bd67c8ae33_11 = value_11
        value_13 = local_t2p_l355_f589554cb5_6
        value_14 = local_t2p_l356_bd67c8ae33_11
        value_15 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_13, value_14, True)
        local_t2p_l357_942e417ea2_15 = value_15
        value_17 = local_t2p_l357_942e417ea2_15
        value_18 = local_t2p_l355_f589554cb5_6
        value_19 = local_t2p_l356_bd67c8ae33_11
        value_20 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        local_t2p_l358_0a0b7adb78_20 = value_20
        value_22 = local_t2p_l358_0a0b7adb78_20
        value_23 = "keys"
        value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_23,))
        value_25 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_22, value_24, True)
        local_t2p_l359_4d42653e51_25 = value_25
        value_27 = local_t2p_l358_0a0b7adb78_20
        value_28 = local_t2p_l359_4d42653e51_25
        value_29 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_27, value_28, True)
        local_t2p_l360_0fb3d2e78f_29 = value_29
        value_31 = local_t2p_l360_0fb3d2e78f_29
        value_32 = local_t2p_l358_0a0b7adb78_20
        value_33 = local_t2p_l359_4d42653e51_25
        value_34 = local_t2p_l354_3cc7795cc5_3
        value_35 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_34, "diff_3242", True)
        value_36 = _Cell(value_35)
        value_37 = _Vector([value_36], 1)
        local_t2p_l361_5f6d7b4964_37 = _Cell(value_37)
        value_39 = local_t2p_l361_5f6d7b4964_37
        value_40 = value_39
        value_41 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_31, value_32, value_33, value_40, True)
        value_42 = value_41
        value_43 = _Cell(value_42)
        value_44 = local_t2p_l352_a99d0414e6_1
        value_45 = _Cell(value_44)
        value_46 = local_t2p_l354_3cc7795cc5_3
        value_47 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCell_4869____fdabf40607(state, value_46, "diff_3242", True)
        value_48 = _Cell(value_47)
        def value_49(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return unit_d7066306e858.fn_vendor_loader_src_config_isolate_ts_t2p__816fc4e6de(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_50 = capture0._value if not capture0._state else capture0.get()
                value_51 = _Cell(value_50)
                value_52 = capture1._value if not capture1._state else capture1.get()
                value_53 = _Cell(value_52)
                return value_49(value_51, value_53)
            return _Function(unit_d7066306e858.fn_vendor_loader_src_config_isolate_ts_t2p__816fc4e6de, invoke, clone, state._function_code(unit_d7066306e858.fn_vendor_loader_src_config_isolate_ts_t2p__816fc4e6de), (state, capture0, capture1,))
        value_54 = value_49(value_45, value_48)
        value_55 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 2.0, "", False, True, value_54, True)
        value_56 = _Cell(value_55)
        value_57 = _Vector([value_43, value_56], 2)
        local_t2p_l362_879b73cb89_57 = _Cell(value_57)
        value_59 = local_t2p_l362_879b73cb89_57
        value_60 = value_59
        value_61 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_17, value_18, value_19, value_60, True)
        value_62 = value_61
        value_63 = local_t2p_l354_3cc7795cc5_3
        value_64 = local_t2p_l351_b2d5fd1391_0
        value_65 = _Cell(value_64)
        value_66 = local_t2p_l352_a99d0414e6_1
        value_67 = _Cell(value_66)
        value_68 = local_t2p_l353_e7ab0aad91_2
        value_69 = _Cell(value_68)
        def value_70(capture0, capture1, capture2):
            def invoke(argument3):
                return unit_4e9905632483.fn_vendor_loader_src_config_isolate_ts_t2p__8c509cac03(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_71 = capture0._value if not capture0._state else capture0.get()
                value_72 = _storage._copy_e18b50ad06c684(value_71, True)
                value_73 = _Cell(value_72)
                value_74 = capture1._value if not capture1._state else capture1.get()
                value_75 = _Cell(value_74)
                value_76 = capture2._value if not capture2._state else capture2.get()
                value_77 = _Cell(value_76)
                return value_70(value_73, value_75, value_77)
            return _Function(unit_4e9905632483.fn_vendor_loader_src_config_isolate_ts_t2p__8c509cac03, invoke, clone, state._function_code(unit_4e9905632483.fn_vendor_loader_src_config_isolate_ts_t2p__8c509cac03), (state, capture0, capture1, capture2,))
        value_78 = value_70(value_65, value_67, value_69)
        value_79 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_63, value_78, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__0dfdefb27f = False
def fn_vendor_loader_src_config_isolate_ts_t2p__0dfdefb27f(state, local_t2p_l389_3da7494dc8_0, local_t2p_l390_a7b6cdc305_1, local_t2p_l391_0a6d4143c5_2, local_t2p_l392_0156687b58_3, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__0dfdefb27f"
    if not _by_value:
        local_t2p_l389_3da7494dc8_0 = local_t2p_l389_3da7494dc8_0._value if not local_t2p_l389_3da7494dc8_0._state else local_t2p_l389_3da7494dc8_0.get()
        local_t2p_l390_a7b6cdc305_1 = local_t2p_l390_a7b6cdc305_1._value if not local_t2p_l390_a7b6cdc305_1._state else local_t2p_l390_a7b6cdc305_1.get()
        local_t2p_l391_0a6d4143c5_2 = local_t2p_l391_0a6d4143c5_2._value if not local_t2p_l391_0a6d4143c5_2._state else local_t2p_l391_0a6d4143c5_2.get()
        local_t2p_l392_0156687b58_3 = local_t2p_l392_0156687b58_3._value if not local_t2p_l392_0156687b58_3._state else local_t2p_l392_0156687b58_3.get()
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__0dfdefb27f, unit_3d0c4d3b503e, unit_4e9905632483, unit_a28d0c353178, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__0dfdefb27f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_4 as unit_4e9905632483
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__0dfdefb27f = True
    try:
        value_5 = local_t2p_l392_0156687b58_3
        value_6 = local_t2p_l392_0156687b58_3
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_6, "flag1_4535", True)
        value_8 = local_t2p_l392_0156687b58_3
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_8, "flag2_4542", True)
        value_10 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_7, value_9, True)
        value_11 = value_10
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_11,))
        local_t2p_l393_684f42a4bb_12 = _Cell(value_12)
        while True:
            value_14 = True
            if not value_14:
                break
            try:
                value_15 = local_t2p_l393_684f42a4bb_12._value if not local_t2p_l393_684f42a4bb_12._state else local_t2p_l393_684f42a4bb_12.get()
                value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_15, True)
                if value_16:
                    value_17 = local_t2p_l392_0156687b58_3
                    value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_17, "impl_4587", True)
                    local_t2p_l393_684f42a4bb_12._value = value_18
                    local_t2p_l393_684f42a4bb_12._state = 0
                else:
                    raise _Break()
                value_19 = local_t2p_l393_684f42a4bb_12._value if not local_t2p_l393_684f42a4bb_12._state else local_t2p_l393_684f42a4bb_12.get()
                value_20 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_19, True)
                if value_20:
                    value_21 = local_t2p_l392_0156687b58_3
                    value_22 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_21, "entry_2917", True)
                    value_23 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_22, "ctx", True)
                    value_24 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_23, "reflect", True)
                    value_25 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_24, "store", True)
                    value_26 = local_t2p_l392_0156687b58_3
                    value_27 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_26, "symbol2_4526", True)
                    value_28 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_25, value_27, True)
                    value_29 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_28, True)
                    value_30 = not (value_29)
                    value_31 = value_30
                    value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_31,))
                    local_t2p_l393_684f42a4bb_12._value = value_32
                    local_t2p_l393_684f42a4bb_12._state = 0
                else:
                    raise _Break()
                raise _Break()
            except _Continue:
                pass
            except _Break:
                break
            try:
                pass
            except _Continue:
                continue
            except _Break:
                break
        value_33 = local_t2p_l393_684f42a4bb_12._value if not local_t2p_l393_684f42a4bb_12._state else local_t2p_l393_684f42a4bb_12.get()
        value_34 = value_33
        value_35 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_5, value_34, True)
        value_36 = local_t2p_l392_0156687b58_3
        value_37 = local_t2p_l389_3da7494dc8_0
        value_38 = _Cell(value_37)
        value_39 = local_t2p_l390_a7b6cdc305_1
        value_40 = _Cell(value_39)
        value_41 = local_t2p_l391_0a6d4143c5_2
        value_42 = _Cell(value_41)
        def value_43(capture0, capture1, capture2):
            def invoke(argument3):
                return unit_4e9905632483.fn_vendor_loader_src_config_isolate_ts_t2p__a50cd56549(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_44 = capture0._value if not capture0._state else capture0.get()
                value_45 = _storage._copy_e18b50ad06c684(value_44, True)
                value_46 = _Cell(value_45)
                value_47 = capture1._value if not capture1._state else capture1.get()
                value_48 = _Cell(value_47)
                value_49 = capture2._value if not capture2._state else capture2.get()
                value_50 = _Cell(value_49)
                return value_43(value_46, value_48, value_50)
            return _Function(unit_4e9905632483.fn_vendor_loader_src_config_isolate_ts_t2p__a50cd56549, invoke, clone, state._function_code(unit_4e9905632483.fn_vendor_loader_src_config_isolate_ts_t2p__a50cd56549), (state, capture0, capture1, capture2,))
        value_51 = value_43(value_38, value_40, value_42)
        value_52 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_36, value_51, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__f5df8a4760 = False
def fn_vendor_loader_src_config_isolate_ts_t2p__f5df8a4760(state, local_t2p_l410_988862de5b_0, local_t2p_l411_d1da75cbbd_1, local_t2p_l412_d6f2a82f83_2, local_t2p_l413_db0194291d_3, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__f5df8a4760"
    if not _by_value:
        local_t2p_l410_988862de5b_0 = local_t2p_l410_988862de5b_0._value if not local_t2p_l410_988862de5b_0._state else local_t2p_l410_988862de5b_0.get()
        local_t2p_l411_d1da75cbbd_1 = local_t2p_l411_d1da75cbbd_1._value if not local_t2p_l411_d1da75cbbd_1._state else local_t2p_l411_d1da75cbbd_1.get()
        local_t2p_l412_d6f2a82f83_2 = local_t2p_l412_d6f2a82f83_2._value if not local_t2p_l412_d6f2a82f83_2._state else local_t2p_l412_d6f2a82f83_2.get()
        local_t2p_l413_db0194291d_3 = local_t2p_l413_db0194291d_3._value if not local_t2p_l413_db0194291d_3._state else local_t2p_l413_db0194291d_3.get()
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__f5df8a4760, unit_a28d0c353178, unit_acda9812ac6f, unit_f27a6b9cd6f7
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__f5df8a4760:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_e as unit_acda9812ac6f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__f5df8a4760 = True
    try:
        value_5 = local_t2p_l413_db0194291d_3
        value_6 = local_t2p_l413_db0194291d_3
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_6, "@t2:async:4516:4548:arrayPattern", True)
        value_8 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDestructureGet_401980___579aabc087(state, value_7, 3.0, True)
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_5, value_8, True)
        value_10 = local_t2p_l413_db0194291d_3
        value_11 = local_t2p_l410_988862de5b_0
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l411_d1da75cbbd_1
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l412_d6f2a82f83_2
        value_16 = _Cell(value_15)
        def value_17(capture0, capture1, capture2):
            def invoke(argument3):
                return unit_acda9812ac6f.fn_vendor_loader_src_config_isolate_ts_t2p__c3fe2c12ce(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_18 = capture0._value if not capture0._state else capture0.get()
                value_19 = _storage._copy_e18b50ad06c684(value_18, True)
                value_20 = _Cell(value_19)
                value_21 = capture1._value if not capture1._state else capture1.get()
                value_22 = _Cell(value_21)
                value_23 = capture2._value if not capture2._state else capture2.get()
                value_24 = _Cell(value_23)
                return value_17(value_20, value_22, value_24)
            return _Function(unit_acda9812ac6f.fn_vendor_loader_src_config_isolate_ts_t2p__c3fe2c12ce, invoke, clone, state._function_code(unit_acda9812ac6f.fn_vendor_loader_src_config_isolate_ts_t2p__c3fe2c12ce), (state, capture0, capture1, capture2,))
        value_25 = value_17(value_12, value_14, value_16)
        value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_10, value_25, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__28028b4b36 = False
def fn_vendor_loader_src_config_isolate_ts_t2p__28028b4b36(state, local_t2p_l454_5c168e2a85_0, local_t2p_l455_0676711305_1, local_t2p_l456_b9221b7e47_2, local_t2p_l457_5c93c63624_3, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__28028b4b36"
    if not _by_value:
        local_t2p_l454_5c168e2a85_0 = local_t2p_l454_5c168e2a85_0._value if not local_t2p_l454_5c168e2a85_0._state else local_t2p_l454_5c168e2a85_0.get()
        local_t2p_l455_0676711305_1 = local_t2p_l455_0676711305_1._value if not local_t2p_l455_0676711305_1._state else local_t2p_l455_0676711305_1.get()
        local_t2p_l456_b9221b7e47_2 = local_t2p_l456_b9221b7e47_2._value if not local_t2p_l456_b9221b7e47_2._state else local_t2p_l456_b9221b7e47_2.get()
        local_t2p_l457_5c93c63624_3 = local_t2p_l457_5c93c63624_3._value if not local_t2p_l457_5c93c63624_3._state else local_t2p_l457_5c93c63624_3.get()
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__28028b4b36, unit_a28d0c353178, unit_dbe011b8fed4
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__28028b4b36:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_b as unit_dbe011b8fed4
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__28028b4b36 = True
    try:
        value_5 = local_t2p_l457_5c93c63624_3
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNextForOf_17823___6432ac7f3d(state, value_5, True)
        if value_6:
            value_7 = local_t2p_l457_5c93c63624_3
            value_8 = local_t2p_l454_5c168e2a85_0
            value_9 = _Cell(value_8)
            value_10 = local_t2p_l455_0676711305_1
            value_11 = _Cell(value_10)
            value_12 = local_t2p_l456_b9221b7e47_2
            value_13 = _Cell(value_12)
            def value_14(capture0, capture1, capture2):
                def invoke(argument3):
                    return unit_dbe011b8fed4.fn_vendor_loader_src_config_isolate_ts_t2p__ad0b95bca7(state, capture0, capture1, capture2, _Cell(argument3))
                def clone():
                    value_15 = capture0._value if not capture0._state else capture0.get()
                    value_16 = _storage._copy_e18b50ad06c684(value_15, True)
                    value_17 = _Cell(value_16)
                    value_18 = capture1._value if not capture1._state else capture1.get()
                    value_19 = _Cell(value_18)
                    value_20 = capture2._value if not capture2._state else capture2.get()
                    value_21 = _Cell(value_20)
                    return value_14(value_17, value_19, value_21)
                return _Function(unit_dbe011b8fed4.fn_vendor_loader_src_config_isolate_ts_t2p__ad0b95bca7, invoke, clone, state._function_code(unit_dbe011b8fed4.fn_vendor_loader_src_config_isolate_ts_t2p__ad0b95bca7), (state, capture0, capture1, capture2,))
            value_22 = value_14(value_9, value_11, value_13)
            value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_22, True)
        else:
            value_24 = local_t2p_l457_5c93c63624_3
            value_25 = local_t2p_l454_5c168e2a85_0
            value_26 = _Cell(value_25)
            value_27 = local_t2p_l455_0676711305_1
            value_28 = _Cell(value_27)
            value_29 = local_t2p_l456_b9221b7e47_2
            value_30 = _Cell(value_29)
            def value_31(capture0, capture1, capture2):
                def invoke(argument3):
                    return fn_vendor_loader_src_config_isolate_ts_t2p__b5bdaa8545(state, capture0, capture1, capture2, _Cell(argument3))
                def clone():
                    value_32 = capture0._value if not capture0._state else capture0.get()
                    value_33 = _storage._copy_e18b50ad06c684(value_32, True)
                    value_34 = _Cell(value_33)
                    value_35 = capture1._value if not capture1._state else capture1.get()
                    value_36 = _Cell(value_35)
                    value_37 = capture2._value if not capture2._state else capture2.get()
                    value_38 = _Cell(value_37)
                    return value_31(value_34, value_36, value_38)
                return _Function(fn_vendor_loader_src_config_isolate_ts_t2p__b5bdaa8545, invoke, clone, state._function_code(fn_vendor_loader_src_config_isolate_ts_t2p__b5bdaa8545), (state, capture0, capture1, capture2,))
            value_39 = value_31(value_26, value_28, value_30)
            value_40 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_24, value_39, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__be27c10de6 = False
def fn_vendor_loader_src_config_isolate_ts_t2p__be27c10de6(state, local_t2p_l458_738c2d6f83_0, local_t2p_l459_f025a8fe43_1, local_t2p_l460_9b507ad7c4_2, local_t2p_l461_2459c399db_3, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__be27c10de6"
    if not _by_value:
        local_t2p_l458_738c2d6f83_0 = local_t2p_l458_738c2d6f83_0._value if not local_t2p_l458_738c2d6f83_0._state else local_t2p_l458_738c2d6f83_0.get()
        local_t2p_l459_f025a8fe43_1 = local_t2p_l459_f025a8fe43_1._value if not local_t2p_l459_f025a8fe43_1._state else local_t2p_l459_f025a8fe43_1.get()
        local_t2p_l460_9b507ad7c4_2 = local_t2p_l460_9b507ad7c4_2._value if not local_t2p_l460_9b507ad7c4_2._state else local_t2p_l460_9b507ad7c4_2.get()
        local_t2p_l461_2459c399db_3 = local_t2p_l461_2459c399db_3._value if not local_t2p_l461_2459c399db_3._state else local_t2p_l461_2459c399db_3.get()
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__be27c10de6, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__be27c10de6:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__be27c10de6 = True
    try:
        value_5 = local_t2p_l461_2459c399db_3
        value_6 = local_t2p_l461_2459c399db_3
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_6, True)
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncBeginForOf_17608__7ca99ba829(state, value_5, value_7, "", True)
        value_9 = local_t2p_l461_2459c399db_3
        value_10 = local_t2p_l458_738c2d6f83_0
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l459_f025a8fe43_1
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l460_9b507ad7c4_2
        value_15 = _Cell(value_14)
        def value_16(capture0, capture1, capture2):
            def invoke(argument3):
                return fn_vendor_loader_src_config_isolate_ts_t2p__28028b4b36(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_17 = capture0._value if not capture0._state else capture0.get()
                value_18 = _storage._copy_e18b50ad06c684(value_17, True)
                value_19 = _Cell(value_18)
                value_20 = capture1._value if not capture1._state else capture1.get()
                value_21 = _Cell(value_20)
                value_22 = capture2._value if not capture2._state else capture2.get()
                value_23 = _Cell(value_22)
                return value_16(value_19, value_21, value_23)
            return _Function(fn_vendor_loader_src_config_isolate_ts_t2p__28028b4b36, invoke, clone, state._function_code(fn_vendor_loader_src_config_isolate_ts_t2p__28028b4b36), (state, capture0, capture1, capture2,))
        value_24 = value_16(value_11, value_13, value_15)
        value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_9, value_24, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__7193a5bdd5 = False
def fn_vendor_loader_src_config_isolate_ts_t2p__7193a5bdd5(state, local_t2p_l493_fa8f39ed4f_0, local_t2p_l494_ab787e6efb_1, local_t2p_l495_67f356c5ec_2, local_t2p_l496_5b2a6fdfe1_3, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__7193a5bdd5"
    if not _by_value:
        local_t2p_l493_fa8f39ed4f_0 = local_t2p_l493_fa8f39ed4f_0._value if not local_t2p_l493_fa8f39ed4f_0._state else local_t2p_l493_fa8f39ed4f_0.get()
        local_t2p_l494_ab787e6efb_1 = local_t2p_l494_ab787e6efb_1._value if not local_t2p_l494_ab787e6efb_1._state else local_t2p_l494_ab787e6efb_1.get()
        local_t2p_l495_67f356c5ec_2 = local_t2p_l495_67f356c5ec_2._value if not local_t2p_l495_67f356c5ec_2._state else local_t2p_l495_67f356c5ec_2.get()
        local_t2p_l496_5b2a6fdfe1_3 = local_t2p_l496_5b2a6fdfe1_3._value if not local_t2p_l496_5b2a6fdfe1_3._state else local_t2p_l496_5b2a6fdfe1_3.get()
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__7193a5bdd5, unit_3d0c4d3b503e, unit_5f1acd6a945c, unit_73e301235121, unit_85a185a4b744, unit_8708833b1cd3, unit_93487fe26816, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__7193a5bdd5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_a as unit_85a185a4b744
        from harness._translated.units.vendor.cordis.src import index_f603e153a4 as unit_8708833b1cd3
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_5 as unit_93487fe26816
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__7193a5bdd5 = True
    try:
        def value_5():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_85a185a4b744.fn_vendor_loader_src_config_isolate_ts_t2p__c1f2ac2b0c(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_5()
            return _Function(unit_85a185a4b744.fn_vendor_loader_src_config_isolate_ts_t2p__c1f2ac2b0c, invoke, clone, state._function_code(unit_85a185a4b744.fn_vendor_loader_src_config_isolate_ts_t2p__c1f2ac2b0c), (state, ))
        value_6 = value_5()
        value_7 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "vendor_loader_src_config_isolate_ts:621", "swap", 2.0, "", True, True, value_6, True)
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_9 = local_t2p_l496_5b2a6fdfe1_3
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_9, "entry_2917", True)
        value_11 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_10, "ctx", True)
        value_12 = state.global_vendor_cordis_src_index_ts_t2p_module_re_27b59e2664
        value_12 = value_12._value if not value_12._state else value_12.get()
        value_13 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_12, "Context", "Context", True)
        value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_13, "isolate", True)
        value_15 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_11, value_14, True)
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l496_5b2a6fdfe1_3
        value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_17, "newMap_2985", True)
        value_19 = _Cell(value_18)
        value_20 = _Vector([value_16, value_19], 2)
        local_t2p_l497_ae6655a79d_20 = _Cell(value_20)
        value_22 = local_t2p_l497_ae6655a79d_20
        value_23 = value_22
        value_24 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_7, value_8, value_23, "swap", True, True)
        value_25 = local_t2p_l496_5b2a6fdfe1_3
        value_26 = local_t2p_l493_fa8f39ed4f_0
        value_27 = _Cell(value_26)
        value_28 = local_t2p_l494_ab787e6efb_1
        value_29 = _Cell(value_28)
        value_30 = local_t2p_l495_67f356c5ec_2
        value_31 = _Cell(value_30)
        def value_32(capture0, capture1, capture2):
            def invoke(argument3):
                return unit_93487fe26816.fn_vendor_loader_src_config_isolate_ts_t2p__8270f40c39(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_33 = capture0._value if not capture0._state else capture0.get()
                value_34 = _storage._copy_e18b50ad06c684(value_33, True)
                value_35 = _Cell(value_34)
                value_36 = capture1._value if not capture1._state else capture1.get()
                value_37 = _Cell(value_36)
                value_38 = capture2._value if not capture2._state else capture2.get()
                value_39 = _Cell(value_38)
                return value_32(value_35, value_37, value_39)
            return _Function(unit_93487fe26816.fn_vendor_loader_src_config_isolate_ts_t2p__8270f40c39, invoke, clone, state._function_code(unit_93487fe26816.fn_vendor_loader_src_config_isolate_ts_t2p__8270f40c39), (state, capture0, capture1, capture2,))
        value_40 = value_32(value_27, value_29, value_31)
        value_41 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_25, value_40, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__19a8ea99db = False
def fn_vendor_loader_src_config_isolate_ts_t2p__19a8ea99db(state, local_t2p_l514_a1b60fd3d9_0, local_t2p_l515_5a7553e71f_1, local_t2p_l516_ae30b01bc5_2, local_t2p_l517_0d317d136f_3, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__19a8ea99db"
    if not _by_value:
        local_t2p_l514_a1b60fd3d9_0 = local_t2p_l514_a1b60fd3d9_0._value if not local_t2p_l514_a1b60fd3d9_0._state else local_t2p_l514_a1b60fd3d9_0.get()
        local_t2p_l515_5a7553e71f_1 = local_t2p_l515_5a7553e71f_1._value if not local_t2p_l515_5a7553e71f_1._state else local_t2p_l515_5a7553e71f_1.get()
        local_t2p_l516_ae30b01bc5_2 = local_t2p_l516_ae30b01bc5_2._value if not local_t2p_l516_ae30b01bc5_2._state else local_t2p_l516_ae30b01bc5_2.get()
        local_t2p_l517_0d317d136f_3 = local_t2p_l517_0d317d136f_3._value if not local_t2p_l517_0d317d136f_3._state else local_t2p_l517_0d317d136f_3.get()
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__19a8ea99db, unit_1fbbf905b949, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__19a8ea99db:
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_7 as unit_1fbbf905b949
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__19a8ea99db = True
    try:
        value_5 = local_t2p_l517_0d317d136f_3
        value_6 = local_t2p_l514_a1b60fd3d9_0
        value_7 = _Cell(value_6)
        value_8 = local_t2p_l515_5a7553e71f_1
        value_9 = _Cell(value_8)
        value_10 = local_t2p_l516_ae30b01bc5_2
        value_11 = _Cell(value_10)
        def value_12(capture0, capture1, capture2):
            def invoke(argument3):
                return unit_1fbbf905b949.fn_vendor_loader_src_config_isolate_ts_t2p__16e2eed0d8(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_13 = capture0._value if not capture0._state else capture0.get()
                value_14 = _storage._copy_e18b50ad06c684(value_13, True)
                value_15 = _Cell(value_14)
                value_16 = capture1._value if not capture1._state else capture1.get()
                value_17 = _Cell(value_16)
                value_18 = capture2._value if not capture2._state else capture2.get()
                value_19 = _Cell(value_18)
                return value_12(value_15, value_17, value_19)
            return _Function(unit_1fbbf905b949.fn_vendor_loader_src_config_isolate_ts_t2p__16e2eed0d8, invoke, clone, state._function_code(unit_1fbbf905b949.fn_vendor_loader_src_config_isolate_ts_t2p__16e2eed0d8), (state, capture0, capture1, capture2,))
        value_20 = value_12(value_7, value_9, value_11)
        value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncLeave_14039____2c311d4235(state, value_5, value_20, 0.0, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__2f9e516673 = False
def fn_vendor_loader_src_config_isolate_ts_t2p__2f9e516673(state, local_t2p_l526_573d1a5220_0, local_t2p_l527_e0c5459c24_1, local_t2p_l528_c499f3437c_2, local_t2p_l529_e1ecbfe862_3, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__2f9e516673"
    if not _by_value:
        local_t2p_l526_573d1a5220_0 = local_t2p_l526_573d1a5220_0._value if not local_t2p_l526_573d1a5220_0._state else local_t2p_l526_573d1a5220_0.get()
        local_t2p_l527_e0c5459c24_1 = local_t2p_l527_e0c5459c24_1._value if not local_t2p_l527_e0c5459c24_1._state else local_t2p_l527_e0c5459c24_1.get()
        local_t2p_l528_c499f3437c_2 = local_t2p_l528_c499f3437c_2._value if not local_t2p_l528_c499f3437c_2._state else local_t2p_l528_c499f3437c_2.get()
        local_t2p_l529_e1ecbfe862_3 = local_t2p_l529_e1ecbfe862_3._value if not local_t2p_l529_e1ecbfe862_3._state else local_t2p_l529_e1ecbfe862_3.get()
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__2f9e516673, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_a28d0c353178, unit_a3f5c78ce292, unit_dbe011b8fed4
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__2f9e516673:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_b as unit_dbe011b8fed4
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__2f9e516673 = True
    try:
        value_5 = local_t2p_l529_e1ecbfe862_3
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_5, "diff_3242", True)
        local_t2p_l530_ba9203539e_6 = value_6
        value_8 = local_t2p_l529_e1ecbfe862_3
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCell_4869____fdabf40607(state, value_8, "name_3370", True)
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_9, True)
        local_t2p_l531_fc838e851f_10 = value_10
        value_12 = local_t2p_l529_e1ecbfe862_3
        value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_12, "oldMap_3319", True)
        value_14 = local_t2p_l529_e1ecbfe862_3
        value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCell_4869____fdabf40607(state, value_14, "name_3370", True)
        value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_15, True)
        value_17 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_13, value_16, True)
        value_18 = _Cell(value_17)
        value_19 = local_t2p_l529_e1ecbfe862_3
        value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_19, "newMap_2985", True)
        value_21 = local_t2p_l529_e1ecbfe862_3
        value_22 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCell_4869____fdabf40607(state, value_21, "name_3370", True)
        value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_22, True)
        value_24 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_20, value_23, True)
        value_25 = _Cell(value_24)
        value_26 = local_t2p_l529_e1ecbfe862_3
        value_27 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_26, "entry_2917", True)
        value_28 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_27, "ctx", True)
        value_29 = local_t2p_l529_e1ecbfe862_3
        value_30 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_29, "delim_3468", True)
        value_31 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_28, value_30, True)
        value_32 = _Cell(value_31)
        value_33 = local_t2p_l529_e1ecbfe862_3
        value_34 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_33, "fiber_3736", True)
        value_35 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_34, "ctx", True)
        value_36 = local_t2p_l529_e1ecbfe862_3
        value_37 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_36, "delim_3468", True)
        value_38 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_35, value_37, True)
        value_39 = _Cell(value_38)
        value_40 = _Vector([value_18, value_25, value_32, value_39], 4)
        local_t2p_l532_691e756ac2_40 = _Cell(value_40)
        value_42 = local_t2p_l532_691e756ac2_40
        value_43 = value_42
        value_44 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_43, True)
        local_t2p_l533_ecda6dd5e5_44 = value_44
        value_46 = local_t2p_l530_ba9203539e_6
        value_47 = local_t2p_l531_fc838e851f_10
        value_48 = local_t2p_l533_ecda6dd5e5_44
        value_49 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_46, value_47, value_48, True, True)
        value_50 = local_t2p_l533_ecda6dd5e5_44
        value_51 = value_50
        value_52 = value_51
        value_53 = local_t2p_l529_e1ecbfe862_3
        value_54 = local_t2p_l526_573d1a5220_0
        value_55 = _Cell(value_54)
        value_56 = local_t2p_l527_e0c5459c24_1
        value_57 = _Cell(value_56)
        value_58 = local_t2p_l528_c499f3437c_2
        value_59 = _Cell(value_58)
        def value_60(capture0, capture1, capture2):
            def invoke(argument3):
                return unit_dbe011b8fed4.fn_vendor_loader_src_config_isolate_ts_t2p__37ae1a95b6(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_61 = capture0._value if not capture0._state else capture0.get()
                value_62 = _storage._copy_e18b50ad06c684(value_61, True)
                value_63 = _Cell(value_62)
                value_64 = capture1._value if not capture1._state else capture1.get()
                value_65 = _Cell(value_64)
                value_66 = capture2._value if not capture2._state else capture2.get()
                value_67 = _Cell(value_66)
                return value_60(value_63, value_65, value_67)
            return _Function(unit_dbe011b8fed4.fn_vendor_loader_src_config_isolate_ts_t2p__37ae1a95b6, invoke, clone, state._function_code(unit_dbe011b8fed4.fn_vendor_loader_src_config_isolate_ts_t2p__37ae1a95b6), (state, capture0, capture1, capture2,))
        value_68 = value_60(value_55, value_57, value_59)
        value_69 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_53, value_68, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__7f36caf5f8 = False
def fn_vendor_loader_src_config_isolate_ts_t2p__7f36caf5f8(state, local_t2p_l646_9f9576e58c_0, local_t2p_l647_f7fab69391_1, local_t2p_l648_ad779565a6_2, local_t2p_l649_05842a0753_3, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__7f36caf5f8"
    if not _by_value:
        local_t2p_l646_9f9576e58c_0 = local_t2p_l646_9f9576e58c_0._value if not local_t2p_l646_9f9576e58c_0._state else local_t2p_l646_9f9576e58c_0.get()
        local_t2p_l647_f7fab69391_1 = local_t2p_l647_f7fab69391_1._value if not local_t2p_l647_f7fab69391_1._state else local_t2p_l647_f7fab69391_1.get()
        local_t2p_l648_ad779565a6_2 = local_t2p_l648_ad779565a6_2._value if not local_t2p_l648_ad779565a6_2._state else local_t2p_l648_ad779565a6_2.get()
        local_t2p_l649_05842a0753_3 = local_t2p_l649_05842a0753_3._value if not local_t2p_l649_05842a0753_3._state else local_t2p_l649_05842a0753_3.get()
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__7f36caf5f8, unit_3d0c4d3b503e, unit_4e9905632483, unit_a28d0c353178, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__7f36caf5f8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_4 as unit_4e9905632483
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__7f36caf5f8 = True
    try:
        value_5 = local_t2p_l649_05842a0753_3
        value_6 = local_t2p_l649_05842a0753_3
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_6, "newMap_2985", True)
        value_8 = local_t2p_l649_05842a0753_3
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCell_4869____fdabf40607(state, value_8, "name_3370", True)
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_9, True)
        value_11 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_7, value_10, True)
        value_12 = local_t2p_l649_05842a0753_3
        value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_12, "oldMap_3319", True)
        value_14 = local_t2p_l649_05842a0753_3
        value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCell_4869____fdabf40607(state, value_14, "name_3370", True)
        value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_15, True)
        value_17 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_13, value_16, True)
        value_18 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_11, value_17, True)
        value_19 = value_18
        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_19,))
        value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_5, value_20, True)
        value_22 = local_t2p_l649_05842a0753_3
        value_23 = local_t2p_l646_9f9576e58c_0
        value_24 = _Cell(value_23)
        value_25 = local_t2p_l647_f7fab69391_1
        value_26 = _Cell(value_25)
        value_27 = local_t2p_l648_ad779565a6_2
        value_28 = _Cell(value_27)
        def value_29(capture0, capture1, capture2):
            def invoke(argument3):
                return unit_4e9905632483.fn_vendor_loader_src_config_isolate_ts_t2p__8a1d3e070a(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_30 = capture0._value if not capture0._state else capture0.get()
                value_31 = _storage._copy_e18b50ad06c684(value_30, True)
                value_32 = _Cell(value_31)
                value_33 = capture1._value if not capture1._state else capture1.get()
                value_34 = _Cell(value_33)
                value_35 = capture2._value if not capture2._state else capture2.get()
                value_36 = _Cell(value_35)
                return value_29(value_32, value_34, value_36)
            return _Function(unit_4e9905632483.fn_vendor_loader_src_config_isolate_ts_t2p__8a1d3e070a, invoke, clone, state._function_code(unit_4e9905632483.fn_vendor_loader_src_config_isolate_ts_t2p__8a1d3e070a), (state, capture0, capture1, capture2,))
        value_37 = value_29(value_24, value_26, value_28)
        value_38 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_22, value_37, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__021f89ac51 = False
def fn_vendor_loader_src_config_isolate_ts_t2p__021f89ac51(state, local_t2p_l670_82db0306ec_0, local_t2p_l671_de96e09137_1, local_t2p_l672_cebd02ed0f_2, local_t2p_l673_c96414d41c_3, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__021f89ac51"
    if not _by_value:
        local_t2p_l670_82db0306ec_0 = local_t2p_l670_82db0306ec_0._value if not local_t2p_l670_82db0306ec_0._state else local_t2p_l670_82db0306ec_0.get()
        local_t2p_l671_de96e09137_1 = local_t2p_l671_de96e09137_1._value if not local_t2p_l671_de96e09137_1._state else local_t2p_l671_de96e09137_1.get()
        local_t2p_l672_cebd02ed0f_2 = local_t2p_l672_cebd02ed0f_2._value if not local_t2p_l672_cebd02ed0f_2._state else local_t2p_l672_cebd02ed0f_2.get()
        local_t2p_l673_c96414d41c_3 = local_t2p_l673_c96414d41c_3._value if not local_t2p_l673_c96414d41c_3._state else local_t2p_l673_c96414d41c_3.get()
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__021f89ac51, unit_1fbbf905b949, unit_51fda80c043a, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__021f89ac51:
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_7 as unit_1fbbf905b949
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__021f89ac51 = True
    try:
        value_5 = local_t2p_l673_c96414d41c_3
        value_6 = local_t2p_l673_c96414d41c_3
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_6, True)
        value_8 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsForInStart_315618____9b34f5d60d(state, value_7, True)
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, value_5, "@t2:async:3359:4055:forIn", value_8, True)
        value_10 = local_t2p_l673_c96414d41c_3
        value_11 = local_t2p_l670_82db0306ec_0
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l671_de96e09137_1
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l672_cebd02ed0f_2
        value_16 = _Cell(value_15)
        def value_17(capture0, capture1, capture2):
            def invoke(argument3):
                return unit_1fbbf905b949.fn_vendor_loader_src_config_isolate_ts_t2p__16e2eed0d8(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_18 = capture0._value if not capture0._state else capture0.get()
                value_19 = _storage._copy_e18b50ad06c684(value_18, True)
                value_20 = _Cell(value_19)
                value_21 = capture1._value if not capture1._state else capture1.get()
                value_22 = _Cell(value_21)
                value_23 = capture2._value if not capture2._state else capture2.get()
                value_24 = _Cell(value_23)
                return value_17(value_20, value_22, value_24)
            return _Function(unit_1fbbf905b949.fn_vendor_loader_src_config_isolate_ts_t2p__16e2eed0d8, invoke, clone, state._function_code(unit_1fbbf905b949.fn_vendor_loader_src_config_isolate_ts_t2p__16e2eed0d8), (state, capture0, capture1, capture2,))
        value_25 = value_17(value_12, value_14, value_16)
        value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_10, value_25, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__97f6fc5a52 = False
def fn_vendor_loader_src_config_isolate_ts_t2p__97f6fc5a52(state, local_t2p_l758_dbb6fcd482_0, local_t2p_l759_cb36c8a1f3_1, local_t2p_l760_affd952862_2, local_t2p_l761_f1fa3d661f_3, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__97f6fc5a52"
    if not _by_value:
        local_t2p_l758_dbb6fcd482_0 = local_t2p_l758_dbb6fcd482_0._value if not local_t2p_l758_dbb6fcd482_0._state else local_t2p_l758_dbb6fcd482_0.get()
        local_t2p_l759_cb36c8a1f3_1 = local_t2p_l759_cb36c8a1f3_1._value if not local_t2p_l759_cb36c8a1f3_1._state else local_t2p_l759_cb36c8a1f3_1.get()
        local_t2p_l760_affd952862_2 = local_t2p_l760_affd952862_2._value if not local_t2p_l760_affd952862_2._state else local_t2p_l760_affd952862_2.get()
        local_t2p_l761_f1fa3d661f_3 = local_t2p_l761_f1fa3d661f_3._value if not local_t2p_l761_f1fa3d661f_3._state else local_t2p_l761_f1fa3d661f_3.get()
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__97f6fc5a52, unit_a28d0c353178, unit_d7066306e858
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__97f6fc5a52:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_6 as unit_d7066306e858
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__97f6fc5a52 = True
    try:
        value_5 = local_t2p_l761_f1fa3d661f_3
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_5, "newMap_2985", "newMap", False, True)
        value_7 = local_t2p_l761_f1fa3d661f_3
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_7, "diff_3242", "diff", False, True)
        value_9 = local_t2p_l761_f1fa3d661f_3
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_9, "oldMap_3319", "oldMap", False, True)
        value_11 = local_t2p_l761_f1fa3d661f_3
        value_12 = local_t2p_l758_dbb6fcd482_0
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l759_cb36c8a1f3_1
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l760_affd952862_2
        value_17 = _Cell(value_16)
        def value_18(capture0, capture1, capture2):
            def invoke(argument3):
                return unit_d7066306e858.fn_vendor_loader_src_config_isolate_ts_t2p__e83bc60057(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_19 = capture0._value if not capture0._state else capture0.get()
                value_20 = _storage._copy_e18b50ad06c684(value_19, True)
                value_21 = _Cell(value_20)
                value_22 = capture1._value if not capture1._state else capture1.get()
                value_23 = _Cell(value_22)
                value_24 = capture2._value if not capture2._state else capture2.get()
                value_25 = _Cell(value_24)
                return value_18(value_21, value_23, value_25)
            return _Function(unit_d7066306e858.fn_vendor_loader_src_config_isolate_ts_t2p__e83bc60057, invoke, clone, state._function_code(unit_d7066306e858.fn_vendor_loader_src_config_isolate_ts_t2p__e83bc60057), (state, capture0, capture1, capture2,))
        value_26 = value_18(value_13, value_15, value_17)
        value_27 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_11, value_26, True)
        return None
    except _Return as returned:
        return returned.value
