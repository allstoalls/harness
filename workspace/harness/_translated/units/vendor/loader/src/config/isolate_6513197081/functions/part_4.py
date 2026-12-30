# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_loader_src_config_isolate_ts_t2p__48904a90e4 = False
def fn_vendor_loader_src_config_isolate_ts_t2p__48904a90e4(state, local_t2p_l140_e536a2cffc_0, local_t2p_l141_870182163f_1, local_t2p_l142_7614050236_2, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__48904a90e4"
    if not _by_value:
        local_t2p_l140_e536a2cffc_0 = local_t2p_l140_e536a2cffc_0._value if not local_t2p_l140_e536a2cffc_0._state else local_t2p_l140_e536a2cffc_0.get()
        local_t2p_l141_870182163f_1 = local_t2p_l141_870182163f_1._value if not local_t2p_l141_870182163f_1._state else local_t2p_l141_870182163f_1.get()
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__48904a90e4, unit_ea9546d6fc02
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__48904a90e4:
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_0 as unit_ea9546d6fc02
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__48904a90e4 = True
    try:
        value_4 = local_t2p_l140_e536a2cffc_0
        value_5 = _Cell(value_4)
        value_6 = local_t2p_l141_870182163f_1
        value_7 = unit_ea9546d6fc02.fn_vendor_loader_src_config_isolate_ts_t2p__098044e553(state, value_5, value_6, True)
        return value_7
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__6df5114a7c = False
def fn_vendor_loader_src_config_isolate_ts_t2p__6df5114a7c(state, local_t2p_l289_4cb4af9464_0, local_t2p_l290_3751000242_1, local_t2p_l291_5809a249c8_2, local_t2p_l292_88a9b18506_3, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__6df5114a7c"
    if not _by_value:
        local_t2p_l289_4cb4af9464_0 = local_t2p_l289_4cb4af9464_0._value if not local_t2p_l289_4cb4af9464_0._state else local_t2p_l289_4cb4af9464_0.get()
        local_t2p_l290_3751000242_1 = local_t2p_l290_3751000242_1._value if not local_t2p_l290_3751000242_1._state else local_t2p_l290_3751000242_1.get()
        local_t2p_l291_5809a249c8_2 = local_t2p_l291_5809a249c8_2._value if not local_t2p_l291_5809a249c8_2._state else local_t2p_l291_5809a249c8_2.get()
        local_t2p_l292_88a9b18506_3 = local_t2p_l292_88a9b18506_3._value if not local_t2p_l292_88a9b18506_3._state else local_t2p_l292_88a9b18506_3.get()
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__6df5114a7c, unit_93487fe26816, unit_a28d0c353178, unit_c5fed1039dd5
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__6df5114a7c:
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_5 as unit_93487fe26816
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__6df5114a7c = True
    try:
        value_5 = local_t2p_l292_88a9b18506_3
        value_6 = local_t2p_l292_88a9b18506_3
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_6, "@t2:async:5225:5359:forIn", True)
        value_8 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForInValue_319996____3dbe6c9bc2(state, value_7, True)
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_5, value_8, True)
        value_10 = local_t2p_l292_88a9b18506_3
        value_11 = local_t2p_l289_4cb4af9464_0
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l290_3751000242_1
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l291_5809a249c8_2
        value_16 = _Cell(value_15)
        def value_17(capture0, capture1, capture2):
            def invoke(argument3):
                return unit_93487fe26816.fn_vendor_loader_src_config_isolate_ts_t2p__50eb50cecf(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_18 = capture0._value if not capture0._state else capture0.get()
                value_19 = _storage._copy_e18b50ad06c684(value_18, True)
                value_20 = _Cell(value_19)
                value_21 = capture1._value if not capture1._state else capture1.get()
                value_22 = _Cell(value_21)
                value_23 = capture2._value if not capture2._state else capture2.get()
                value_24 = _Cell(value_23)
                return value_17(value_20, value_22, value_24)
            return _Function(unit_93487fe26816.fn_vendor_loader_src_config_isolate_ts_t2p__50eb50cecf, invoke, clone, state._function_code(unit_93487fe26816.fn_vendor_loader_src_config_isolate_ts_t2p__50eb50cecf), (state, capture0, capture1, capture2,))
        value_25 = value_17(value_12, value_14, value_16)
        value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_10, value_25, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__8ebbc0dcf6 = False
def fn_vendor_loader_src_config_isolate_ts_t2p__8ebbc0dcf6(state, local_t2p_l301_ffbfeb1fe0_0, local_t2p_l302_10e8864d93_1, local_t2p_l303_3e82642130_2, local_t2p_l304_f7bf752b09_3, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__8ebbc0dcf6"
    if not _by_value:
        local_t2p_l301_ffbfeb1fe0_0 = local_t2p_l301_ffbfeb1fe0_0._value if not local_t2p_l301_ffbfeb1fe0_0._state else local_t2p_l301_ffbfeb1fe0_0.get()
        local_t2p_l302_10e8864d93_1 = local_t2p_l302_10e8864d93_1._value if not local_t2p_l302_10e8864d93_1._state else local_t2p_l302_10e8864d93_1.get()
        local_t2p_l303_3e82642130_2 = local_t2p_l303_3e82642130_2._value if not local_t2p_l303_3e82642130_2._state else local_t2p_l303_3e82642130_2.get()
        local_t2p_l304_f7bf752b09_3 = local_t2p_l304_f7bf752b09_3._value if not local_t2p_l304_f7bf752b09_3._state else local_t2p_l304_f7bf752b09_3.get()
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__8ebbc0dcf6, unit_1ff4e8910549, unit_51fda80c043a, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__8ebbc0dcf6:
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_8 as unit_1ff4e8910549
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__8ebbc0dcf6 = True
    try:
        value_5 = local_t2p_l304_f7bf752b09_3
        value_6 = local_t2p_l304_f7bf752b09_3
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_6, True)
        value_8 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsForInStart_315618____9b34f5d60d(state, value_7, True)
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, value_5, "@t2:async:5225:5359:forIn", value_8, True)
        value_10 = local_t2p_l304_f7bf752b09_3
        value_11 = local_t2p_l301_ffbfeb1fe0_0
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l302_10e8864d93_1
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l303_3e82642130_2
        value_16 = _Cell(value_15)
        def value_17(capture0, capture1, capture2):
            def invoke(argument3):
                return unit_1ff4e8910549.fn_vendor_loader_src_config_isolate_ts_t2p__68b49eef45(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_18 = capture0._value if not capture0._state else capture0.get()
                value_19 = _storage._copy_e18b50ad06c684(value_18, True)
                value_20 = _Cell(value_19)
                value_21 = capture1._value if not capture1._state else capture1.get()
                value_22 = _Cell(value_21)
                value_23 = capture2._value if not capture2._state else capture2.get()
                value_24 = _Cell(value_23)
                return value_17(value_20, value_22, value_24)
            return _Function(unit_1ff4e8910549.fn_vendor_loader_src_config_isolate_ts_t2p__68b49eef45, invoke, clone, state._function_code(unit_1ff4e8910549.fn_vendor_loader_src_config_isolate_ts_t2p__68b49eef45), (state, capture0, capture1, capture2,))
        value_25 = value_17(value_12, value_14, value_16)
        value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_10, value_25, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__8c509cac03 = False
def fn_vendor_loader_src_config_isolate_ts_t2p__8c509cac03(state, local_t2p_l309_1a90556cb8_0, local_t2p_l310_3975a271aa_1, local_t2p_l311_53ad2dc0e0_2, local_t2p_l312_ab6f8b126c_3, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__8c509cac03"
    if not _by_value:
        local_t2p_l309_1a90556cb8_0 = local_t2p_l309_1a90556cb8_0._value if not local_t2p_l309_1a90556cb8_0._state else local_t2p_l309_1a90556cb8_0.get()
        local_t2p_l310_3975a271aa_1 = local_t2p_l310_3975a271aa_1._value if not local_t2p_l310_3975a271aa_1._state else local_t2p_l310_3975a271aa_1.get()
        local_t2p_l311_53ad2dc0e0_2 = local_t2p_l311_53ad2dc0e0_2._value if not local_t2p_l311_53ad2dc0e0_2._state else local_t2p_l311_53ad2dc0e0_2.get()
        local_t2p_l312_ab6f8b126c_3 = local_t2p_l312_ab6f8b126c_3._value if not local_t2p_l312_ab6f8b126c_3._state else local_t2p_l312_ab6f8b126c_3.get()
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__8c509cac03, unit_a28d0c353178, unit_ea9546d6fc02
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__8c509cac03:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_0 as unit_ea9546d6fc02
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__8c509cac03 = True
    try:
        value_5 = local_t2p_l312_ab6f8b126c_3
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_5, "name_5236", "name", False, True)
        value_7 = local_t2p_l312_ab6f8b126c_3
        value_8 = local_t2p_l309_1a90556cb8_0
        value_9 = _Cell(value_8)
        value_10 = local_t2p_l310_3975a271aa_1
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l311_53ad2dc0e0_2
        value_13 = _Cell(value_12)
        def value_14(capture0, capture1, capture2):
            def invoke(argument3):
                return unit_ea9546d6fc02.fn_vendor_loader_src_config_isolate_ts_t2p__f244abf571(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_15 = capture0._value if not capture0._state else capture0.get()
                value_16 = _storage._copy_e18b50ad06c684(value_15, True)
                value_17 = _Cell(value_16)
                value_18 = capture1._value if not capture1._state else capture1.get()
                value_19 = _Cell(value_18)
                value_20 = capture2._value if not capture2._state else capture2.get()
                value_21 = _Cell(value_20)
                return value_14(value_17, value_19, value_21)
            return _Function(unit_ea9546d6fc02.fn_vendor_loader_src_config_isolate_ts_t2p__f244abf571, invoke, clone, state._function_code(unit_ea9546d6fc02.fn_vendor_loader_src_config_isolate_ts_t2p__f244abf571), (state, capture0, capture1, capture2,))
        value_22 = value_14(value_9, value_11, value_13)
        value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_22, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__a50cd56549 = False
def fn_vendor_loader_src_config_isolate_ts_t2p__a50cd56549(state, local_t2p_l385_56d5c46ce1_0, local_t2p_l386_24bcf44e94_1, local_t2p_l387_4172b1a838_2, local_t2p_l388_6f31287587_3, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__a50cd56549"
    if not _by_value:
        local_t2p_l385_56d5c46ce1_0 = local_t2p_l385_56d5c46ce1_0._value if not local_t2p_l385_56d5c46ce1_0._state else local_t2p_l385_56d5c46ce1_0.get()
        local_t2p_l386_24bcf44e94_1 = local_t2p_l386_24bcf44e94_1._value if not local_t2p_l386_24bcf44e94_1._state else local_t2p_l386_24bcf44e94_1.get()
        local_t2p_l387_4172b1a838_2 = local_t2p_l387_4172b1a838_2._value if not local_t2p_l387_4172b1a838_2._state else local_t2p_l387_4172b1a838_2.get()
        local_t2p_l388_6f31287587_3 = local_t2p_l388_6f31287587_3._value if not local_t2p_l388_6f31287587_3._state else local_t2p_l388_6f31287587_3.get()
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__a50cd56549, unit_85a185a4b744, unit_a28d0c353178, unit_a3f5c78ce292, unit_ea9546d6fc02
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__a50cd56549:
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_a as unit_85a185a4b744
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_0 as unit_ea9546d6fc02
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__a50cd56549 = True
    try:
        value_5 = local_t2p_l388_6f31287587_3
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_5, True)
        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_6, True)
        if value_7:
            value_8 = local_t2p_l388_6f31287587_3
            value_9 = local_t2p_l385_56d5c46ce1_0
            value_10 = _Cell(value_9)
            value_11 = local_t2p_l386_24bcf44e94_1
            value_12 = _Cell(value_11)
            value_13 = local_t2p_l387_4172b1a838_2
            value_14 = _Cell(value_13)
            def value_15(capture0, capture1, capture2):
                def invoke(argument3):
                    return unit_85a185a4b744.fn_vendor_loader_src_config_isolate_ts_t2p__1f1ec2d13e(state, capture0, capture1, capture2, _Cell(argument3))
                def clone():
                    value_16 = capture0._value if not capture0._state else capture0.get()
                    value_17 = _storage._copy_e18b50ad06c684(value_16, True)
                    value_18 = _Cell(value_17)
                    value_19 = capture1._value if not capture1._state else capture1.get()
                    value_20 = _Cell(value_19)
                    value_21 = capture2._value if not capture2._state else capture2.get()
                    value_22 = _Cell(value_21)
                    return value_15(value_18, value_20, value_22)
                return _Function(unit_85a185a4b744.fn_vendor_loader_src_config_isolate_ts_t2p__1f1ec2d13e, invoke, clone, state._function_code(unit_85a185a4b744.fn_vendor_loader_src_config_isolate_ts_t2p__1f1ec2d13e), (state, capture0, capture1, capture2,))
            value_23 = value_15(value_10, value_12, value_14)
            value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_8, value_23, True)
        else:
            value_25 = local_t2p_l388_6f31287587_3
            value_26 = local_t2p_l385_56d5c46ce1_0
            value_27 = _Cell(value_26)
            value_28 = local_t2p_l386_24bcf44e94_1
            value_29 = _Cell(value_28)
            value_30 = local_t2p_l387_4172b1a838_2
            value_31 = _Cell(value_30)
            def value_32(capture0, capture1, capture2):
                def invoke(argument3):
                    return unit_ea9546d6fc02.fn_vendor_loader_src_config_isolate_ts_t2p__28028b4b36(state, capture0, capture1, capture2, _Cell(argument3))
                def clone():
                    value_33 = capture0._value if not capture0._state else capture0.get()
                    value_34 = _storage._copy_e18b50ad06c684(value_33, True)
                    value_35 = _Cell(value_34)
                    value_36 = capture1._value if not capture1._state else capture1.get()
                    value_37 = _Cell(value_36)
                    value_38 = capture2._value if not capture2._state else capture2.get()
                    value_39 = _Cell(value_38)
                    return value_32(value_35, value_37, value_39)
                return _Function(unit_ea9546d6fc02.fn_vendor_loader_src_config_isolate_ts_t2p__28028b4b36, invoke, clone, state._function_code(unit_ea9546d6fc02.fn_vendor_loader_src_config_isolate_ts_t2p__28028b4b36), (state, capture0, capture1, capture2,))
            value_40 = value_32(value_27, value_29, value_31)
            value_41 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_25, value_40, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__9fa13e2f14 = False
def fn_vendor_loader_src_config_isolate_ts_t2p__9fa13e2f14(state, local_t2p_l418_86f5d81ddc_0, local_t2p_l419_2e543eb58d_1, local_t2p_l420_2323411c5e_2, local_t2p_l421_8683cd7679_3, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__9fa13e2f14"
    if not _by_value:
        local_t2p_l418_86f5d81ddc_0 = local_t2p_l418_86f5d81ddc_0._value if not local_t2p_l418_86f5d81ddc_0._state else local_t2p_l418_86f5d81ddc_0.get()
        local_t2p_l419_2e543eb58d_1 = local_t2p_l419_2e543eb58d_1._value if not local_t2p_l419_2e543eb58d_1._state else local_t2p_l419_2e543eb58d_1.get()
        local_t2p_l420_2323411c5e_2 = local_t2p_l420_2323411c5e_2._value if not local_t2p_l420_2323411c5e_2._state else local_t2p_l420_2323411c5e_2.get()
        local_t2p_l421_8683cd7679_3 = local_t2p_l421_8683cd7679_3._value if not local_t2p_l421_8683cd7679_3._state else local_t2p_l421_8683cd7679_3.get()
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__9fa13e2f14, unit_85a185a4b744, unit_a28d0c353178, unit_f27a6b9cd6f7
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__9fa13e2f14:
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_a as unit_85a185a4b744
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__9fa13e2f14 = True
    try:
        value_5 = local_t2p_l421_8683cd7679_3
        value_6 = local_t2p_l421_8683cd7679_3
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_6, "@t2:async:4516:4548:arrayPattern", True)
        value_8 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDestructureGet_401980___579aabc087(state, value_7, 2.0, True)
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_5, value_8, True)
        value_10 = local_t2p_l421_8683cd7679_3
        value_11 = local_t2p_l418_86f5d81ddc_0
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l419_2e543eb58d_1
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l420_2323411c5e_2
        value_16 = _Cell(value_15)
        def value_17(capture0, capture1, capture2):
            def invoke(argument3):
                return unit_85a185a4b744.fn_vendor_loader_src_config_isolate_ts_t2p__6405d255ba(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_18 = capture0._value if not capture0._state else capture0.get()
                value_19 = _storage._copy_e18b50ad06c684(value_18, True)
                value_20 = _Cell(value_19)
                value_21 = capture1._value if not capture1._state else capture1.get()
                value_22 = _Cell(value_21)
                value_23 = capture2._value if not capture2._state else capture2.get()
                value_24 = _Cell(value_23)
                return value_17(value_20, value_22, value_24)
            return _Function(unit_85a185a4b744.fn_vendor_loader_src_config_isolate_ts_t2p__6405d255ba, invoke, clone, state._function_code(unit_85a185a4b744.fn_vendor_loader_src_config_isolate_ts_t2p__6405d255ba), (state, capture0, capture1, capture2,))
        value_25 = value_17(value_12, value_14, value_16)
        value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_10, value_25, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__b8b291e058 = False
def fn_vendor_loader_src_config_isolate_ts_t2p__b8b291e058(state, local_t2p_l430_688a88d892_0, local_t2p_l431_a3c7a6ae7b_1, local_t2p_l432_a407c87dff_2, local_t2p_l433_9754cc4ce1_3, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__b8b291e058"
    if not _by_value:
        local_t2p_l430_688a88d892_0 = local_t2p_l430_688a88d892_0._value if not local_t2p_l430_688a88d892_0._state else local_t2p_l430_688a88d892_0.get()
        local_t2p_l431_a3c7a6ae7b_1 = local_t2p_l431_a3c7a6ae7b_1._value if not local_t2p_l431_a3c7a6ae7b_1._state else local_t2p_l431_a3c7a6ae7b_1.get()
        local_t2p_l432_a407c87dff_2 = local_t2p_l432_a407c87dff_2._value if not local_t2p_l432_a407c87dff_2._state else local_t2p_l432_a407c87dff_2.get()
        local_t2p_l433_9754cc4ce1_3 = local_t2p_l433_9754cc4ce1_3._value if not local_t2p_l433_9754cc4ce1_3._state else local_t2p_l433_9754cc4ce1_3.get()
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__b8b291e058, unit_a28d0c353178, unit_d991cce2623a
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__b8b291e058:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_1 as unit_d991cce2623a
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__b8b291e058 = True
    try:
        value_5 = local_t2p_l433_9754cc4ce1_3
        value_6 = local_t2p_l433_9754cc4ce1_3
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_6, True)
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_5, "symbol1_4517", value_7, True)
        value_9 = local_t2p_l433_9754cc4ce1_3
        value_10 = local_t2p_l430_688a88d892_0
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l431_a3c7a6ae7b_1
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l432_a407c87dff_2
        value_15 = _Cell(value_14)
        def value_16(capture0, capture1, capture2):
            def invoke(argument3):
                return unit_d991cce2623a.fn_vendor_loader_src_config_isolate_ts_t2p__a9153cc187(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_17 = capture0._value if not capture0._state else capture0.get()
                value_18 = _storage._copy_e18b50ad06c684(value_17, True)
                value_19 = _Cell(value_18)
                value_20 = capture1._value if not capture1._state else capture1.get()
                value_21 = _Cell(value_20)
                value_22 = capture2._value if not capture2._state else capture2.get()
                value_23 = _Cell(value_22)
                return value_16(value_19, value_21, value_23)
            return _Function(unit_d991cce2623a.fn_vendor_loader_src_config_isolate_ts_t2p__a9153cc187, invoke, clone, state._function_code(unit_d991cce2623a.fn_vendor_loader_src_config_isolate_ts_t2p__a9153cc187), (state, capture0, capture1, capture2,))
        value_24 = value_16(value_11, value_13, value_15)
        value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_9, value_24, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__94fb678e7e = False
def fn_vendor_loader_src_config_isolate_ts_t2p__94fb678e7e(state, local_t2p_l567_87123bd059_0, local_t2p_l568_4d938ee070_1, local_t2p_l569_e4066fede4_2, local_t2p_l570_031a6232cd_3, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__94fb678e7e"
    if not _by_value:
        local_t2p_l567_87123bd059_0 = local_t2p_l567_87123bd059_0._value if not local_t2p_l567_87123bd059_0._state else local_t2p_l567_87123bd059_0.get()
        local_t2p_l568_4d938ee070_1 = local_t2p_l568_4d938ee070_1._value if not local_t2p_l568_4d938ee070_1._state else local_t2p_l568_4d938ee070_1.get()
        local_t2p_l569_e4066fede4_2 = local_t2p_l569_e4066fede4_2._value if not local_t2p_l569_e4066fede4_2._state else local_t2p_l569_e4066fede4_2.get()
        local_t2p_l570_031a6232cd_3 = local_t2p_l570_031a6232cd_3._value if not local_t2p_l570_031a6232cd_3._state else local_t2p_l570_031a6232cd_3.get()
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__94fb678e7e, unit_a28d0c353178, unit_dbe011b8fed4
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__94fb678e7e:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_b as unit_dbe011b8fed4
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__94fb678e7e = True
    try:
        value_5 = local_t2p_l570_031a6232cd_3
        value_6 = local_t2p_l567_87123bd059_0
        value_7 = _Cell(value_6)
        value_8 = local_t2p_l568_4d938ee070_1
        value_9 = _Cell(value_8)
        value_10 = local_t2p_l569_e4066fede4_2
        value_11 = _Cell(value_10)
        def value_12(capture0, capture1, capture2):
            def invoke(argument3):
                return unit_dbe011b8fed4.fn_vendor_loader_src_config_isolate_ts_t2p__7fd39d7633(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_13 = capture0._value if not capture0._state else capture0.get()
                value_14 = _storage._copy_e18b50ad06c684(value_13, True)
                value_15 = _Cell(value_14)
                value_16 = capture1._value if not capture1._state else capture1.get()
                value_17 = _Cell(value_16)
                value_18 = capture2._value if not capture2._state else capture2.get()
                value_19 = _Cell(value_18)
                return value_12(value_15, value_17, value_19)
            return _Function(unit_dbe011b8fed4.fn_vendor_loader_src_config_isolate_ts_t2p__7fd39d7633, invoke, clone, state._function_code(unit_dbe011b8fed4.fn_vendor_loader_src_config_isolate_ts_t2p__7fd39d7633), (state, capture0, capture1, capture2,))
        value_20 = value_12(value_7, value_9, value_11)
        value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncLeave_14039____2c311d4235(state, value_5, value_20, 1.0, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__84bb5db70e = False
def fn_vendor_loader_src_config_isolate_ts_t2p__84bb5db70e(state, local_t2p_l608_0813a5c274_0, local_t2p_l609_8eb6f84026_1, local_t2p_l610_8fcb7e5587_2, local_t2p_l611_023b6f0a0f_3, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__84bb5db70e"
    if not _by_value:
        local_t2p_l608_0813a5c274_0 = local_t2p_l608_0813a5c274_0._value if not local_t2p_l608_0813a5c274_0._state else local_t2p_l608_0813a5c274_0.get()
        local_t2p_l609_8eb6f84026_1 = local_t2p_l609_8eb6f84026_1._value if not local_t2p_l609_8eb6f84026_1._state else local_t2p_l609_8eb6f84026_1.get()
        local_t2p_l610_8fcb7e5587_2 = local_t2p_l610_8fcb7e5587_2._value if not local_t2p_l610_8fcb7e5587_2._state else local_t2p_l610_8fcb7e5587_2.get()
        local_t2p_l611_023b6f0a0f_3 = local_t2p_l611_023b6f0a0f_3._value if not local_t2p_l611_023b6f0a0f_3._state else local_t2p_l611_023b6f0a0f_3.get()
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__84bb5db70e, unit_3d0c4d3b503e, unit_51fda80c043a, unit_a28d0c353178, unit_dbe011b8fed4
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__84bb5db70e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_b as unit_dbe011b8fed4
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__84bb5db70e = True
    try:
        value_5 = local_t2p_l611_023b6f0a0f_3
        value_6 = local_t2p_l611_023b6f0a0f_3
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_6, "oldMap_3319", True)
        value_8 = local_t2p_l611_023b6f0a0f_3
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCell_4869____fdabf40607(state, value_8, "name_3370", True)
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_9, True)
        value_11 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_7, value_10, True)
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l611_023b6f0a0f_3
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_13, "newMap_2985", True)
        value_15 = local_t2p_l611_023b6f0a0f_3
        value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCell_4869____fdabf40607(state, value_15, "name_3370", True)
        value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_16, True)
        value_18 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_14, value_17, True)
        value_19 = _Cell(value_18)
        value_20 = _Vector([value_12, value_19], 2)
        local_t2p_l612_762577214f_20 = _Cell(value_20)
        value_22 = local_t2p_l612_762577214f_20
        value_23 = value_22
        value_24 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_23, True)
        value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_5, value_24, True)
        value_26 = local_t2p_l611_023b6f0a0f_3
        value_27 = local_t2p_l608_0813a5c274_0
        value_28 = _Cell(value_27)
        value_29 = local_t2p_l609_8eb6f84026_1
        value_30 = _Cell(value_29)
        value_31 = local_t2p_l610_8fcb7e5587_2
        value_32 = _Cell(value_31)
        def value_33(capture0, capture1, capture2):
            def invoke(argument3):
                return unit_dbe011b8fed4.fn_vendor_loader_src_config_isolate_ts_t2p__476e5fe291(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_34 = capture0._value if not capture0._state else capture0.get()
                value_35 = _storage._copy_e18b50ad06c684(value_34, True)
                value_36 = _Cell(value_35)
                value_37 = capture1._value if not capture1._state else capture1.get()
                value_38 = _Cell(value_37)
                value_39 = capture2._value if not capture2._state else capture2.get()
                value_40 = _Cell(value_39)
                return value_33(value_36, value_38, value_40)
            return _Function(unit_dbe011b8fed4.fn_vendor_loader_src_config_isolate_ts_t2p__476e5fe291, invoke, clone, state._function_code(unit_dbe011b8fed4.fn_vendor_loader_src_config_isolate_ts_t2p__476e5fe291), (state, capture0, capture1, capture2,))
        value_41 = value_33(value_28, value_30, value_32)
        value_42 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_26, value_41, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__dc155cb04a = False
def fn_vendor_loader_src_config_isolate_ts_t2p__dc155cb04a(state, local_t2p_l638_6444e06f1d_0, local_t2p_l639_d53044111a_1, local_t2p_l640_85f8367caa_2, local_t2p_l641_85da2fe7a1_3, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__dc155cb04a"
    if not _by_value:
        local_t2p_l638_6444e06f1d_0 = local_t2p_l638_6444e06f1d_0._value if not local_t2p_l638_6444e06f1d_0._state else local_t2p_l638_6444e06f1d_0.get()
        local_t2p_l639_d53044111a_1 = local_t2p_l639_d53044111a_1._value if not local_t2p_l639_d53044111a_1._state else local_t2p_l639_d53044111a_1.get()
        local_t2p_l640_85f8367caa_2 = local_t2p_l640_85f8367caa_2._value if not local_t2p_l640_85f8367caa_2._state else local_t2p_l640_85f8367caa_2.get()
        local_t2p_l641_85da2fe7a1_3 = local_t2p_l641_85da2fe7a1_3._value if not local_t2p_l641_85da2fe7a1_3._state else local_t2p_l641_85da2fe7a1_3.get()
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__dc155cb04a, unit_1fbbf905b949, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__dc155cb04a:
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_7 as unit_1fbbf905b949
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__dc155cb04a = True
    try:
        value_5 = local_t2p_l641_85da2fe7a1_3
        value_6 = local_t2p_l638_6444e06f1d_0
        value_7 = _Cell(value_6)
        value_8 = local_t2p_l639_d53044111a_1
        value_9 = _Cell(value_8)
        value_10 = local_t2p_l640_85f8367caa_2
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

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__8a1d3e070a = False
def fn_vendor_loader_src_config_isolate_ts_t2p__8a1d3e070a(state, local_t2p_l642_998f1173c8_0, local_t2p_l643_9b82357b6d_1, local_t2p_l644_1fb6468999_2, local_t2p_l645_e74e9d1d11_3, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__8a1d3e070a"
    if not _by_value:
        local_t2p_l642_998f1173c8_0 = local_t2p_l642_998f1173c8_0._value if not local_t2p_l642_998f1173c8_0._state else local_t2p_l642_998f1173c8_0.get()
        local_t2p_l643_9b82357b6d_1 = local_t2p_l643_9b82357b6d_1._value if not local_t2p_l643_9b82357b6d_1._state else local_t2p_l643_9b82357b6d_1.get()
        local_t2p_l644_1fb6468999_2 = local_t2p_l644_1fb6468999_2._value if not local_t2p_l644_1fb6468999_2._state else local_t2p_l644_1fb6468999_2.get()
        local_t2p_l645_e74e9d1d11_3 = local_t2p_l645_e74e9d1d11_3._value if not local_t2p_l645_e74e9d1d11_3._state else local_t2p_l645_e74e9d1d11_3.get()
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__8a1d3e070a, unit_a28d0c353178, unit_a3f5c78ce292, unit_b9779561961f
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__8a1d3e070a:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_d as unit_b9779561961f
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__8a1d3e070a = True
    try:
        value_5 = local_t2p_l645_e74e9d1d11_3
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_5, True)
        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_6, True)
        if value_7:
            value_8 = local_t2p_l645_e74e9d1d11_3
            value_9 = local_t2p_l642_998f1173c8_0
            value_10 = _Cell(value_9)
            value_11 = local_t2p_l643_9b82357b6d_1
            value_12 = _Cell(value_11)
            value_13 = local_t2p_l644_1fb6468999_2
            value_14 = _Cell(value_13)
            def value_15(capture0, capture1, capture2):
                def invoke(argument3):
                    return fn_vendor_loader_src_config_isolate_ts_t2p__dc155cb04a(state, capture0, capture1, capture2, _Cell(argument3))
                def clone():
                    value_16 = capture0._value if not capture0._state else capture0.get()
                    value_17 = _storage._copy_e18b50ad06c684(value_16, True)
                    value_18 = _Cell(value_17)
                    value_19 = capture1._value if not capture1._state else capture1.get()
                    value_20 = _Cell(value_19)
                    value_21 = capture2._value if not capture2._state else capture2.get()
                    value_22 = _Cell(value_21)
                    return value_15(value_18, value_20, value_22)
                return _Function(fn_vendor_loader_src_config_isolate_ts_t2p__dc155cb04a, invoke, clone, state._function_code(fn_vendor_loader_src_config_isolate_ts_t2p__dc155cb04a), (state, capture0, capture1, capture2,))
            value_23 = value_15(value_10, value_12, value_14)
            value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_8, value_23, True)
        else:
            value_25 = local_t2p_l645_e74e9d1d11_3
            value_26 = local_t2p_l642_998f1173c8_0
            value_27 = _Cell(value_26)
            value_28 = local_t2p_l643_9b82357b6d_1
            value_29 = _Cell(value_28)
            value_30 = local_t2p_l644_1fb6468999_2
            value_31 = _Cell(value_30)
            def value_32(capture0, capture1, capture2):
                def invoke(argument3):
                    return unit_b9779561961f.fn_vendor_loader_src_config_isolate_ts_t2p__af24c7fdef(state, capture0, capture1, capture2, _Cell(argument3))
                def clone():
                    value_33 = capture0._value if not capture0._state else capture0.get()
                    value_34 = _storage._copy_e18b50ad06c684(value_33, True)
                    value_35 = _Cell(value_34)
                    value_36 = capture1._value if not capture1._state else capture1.get()
                    value_37 = _Cell(value_36)
                    value_38 = capture2._value if not capture2._state else capture2.get()
                    value_39 = _Cell(value_38)
                    return value_32(value_35, value_37, value_39)
                return _Function(unit_b9779561961f.fn_vendor_loader_src_config_isolate_ts_t2p__af24c7fdef, invoke, clone, state._function_code(unit_b9779561961f.fn_vendor_loader_src_config_isolate_ts_t2p__af24c7fdef), (state, capture0, capture1, capture2,))
            value_40 = value_32(value_27, value_29, value_31)
            value_41 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_25, value_40, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__0a3fb0045f = False
def fn_vendor_loader_src_config_isolate_ts_t2p__0a3fb0045f(state, local_t2p_l774_f1bfee5ad1_0, local_t2p_l775_706758f197_1, local_t2p_l776_8a3d472d54_2, local_t2p_l777_73013fae5a_3, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__0a3fb0045f"
    if not _by_value:
        local_t2p_l774_f1bfee5ad1_0 = local_t2p_l774_f1bfee5ad1_0._value if not local_t2p_l774_f1bfee5ad1_0._state else local_t2p_l774_f1bfee5ad1_0.get()
        local_t2p_l775_706758f197_1 = local_t2p_l775_706758f197_1._value if not local_t2p_l775_706758f197_1._state else local_t2p_l775_706758f197_1.get()
        local_t2p_l776_8a3d472d54_2 = local_t2p_l776_8a3d472d54_2._value if not local_t2p_l776_8a3d472d54_2._state else local_t2p_l776_8a3d472d54_2.get()
        local_t2p_l777_73013fae5a_3 = local_t2p_l777_73013fae5a_3._value if not local_t2p_l777_73013fae5a_3._state else local_t2p_l777_73013fae5a_3.get()
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__0a3fb0045f, unit_a28d0c353178, unit_dbe011b8fed4
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__0a3fb0045f:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_b as unit_dbe011b8fed4
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__0a3fb0045f = True
    try:
        value_5 = local_t2p_l777_73013fae5a_3
        value_6 = local_t2p_l777_73013fae5a_3
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_6, "@t2:async:2917:2922:parameterInput", True)
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_5, value_7, True)
        value_9 = local_t2p_l777_73013fae5a_3
        value_10 = local_t2p_l774_f1bfee5ad1_0
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l775_706758f197_1
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l776_8a3d472d54_2
        value_15 = _Cell(value_14)
        def value_16(capture0, capture1, capture2):
            def invoke(argument3):
                return unit_dbe011b8fed4.fn_vendor_loader_src_config_isolate_ts_t2p__9c65a5b756(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_17 = capture0._value if not capture0._state else capture0.get()
                value_18 = _storage._copy_e18b50ad06c684(value_17, True)
                value_19 = _Cell(value_18)
                value_20 = capture1._value if not capture1._state else capture1.get()
                value_21 = _Cell(value_20)
                value_22 = capture2._value if not capture2._state else capture2.get()
                value_23 = _Cell(value_22)
                return value_16(value_19, value_21, value_23)
            return _Function(unit_dbe011b8fed4.fn_vendor_loader_src_config_isolate_ts_t2p__9c65a5b756, invoke, clone, state._function_code(unit_dbe011b8fed4.fn_vendor_loader_src_config_isolate_ts_t2p__9c65a5b756), (state, capture0, capture1, capture2,))
        value_24 = value_16(value_11, value_13, value_15)
        value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_9, value_24, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__96373e743e = False
def fn_vendor_loader_src_config_isolate_ts_t2p__96373e743e(state):
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__96373e743e"
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__96373e743e, unit_6cd9b1975144
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__96373e743e:
        from harness._translated.units.vendor.loader.src.config import isolate_6513197081 as unit_6cd9b1975144
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__96373e743e = True
    _leaf_result = None
    value_1 = state.global_vendor_loader_src_config_isolate_ts_t2p__31e2430248
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__c208dfeafb = False
def fn_vendor_loader_src_config_isolate_ts_t2p__c208dfeafb(state):
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__c208dfeafb"
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__c208dfeafb, unit_6cd9b1975144
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__c208dfeafb:
        from harness._translated.units.vendor.loader.src.config import isolate_6513197081 as unit_6cd9b1975144
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__c208dfeafb = True
    _leaf_result = None
    value_1 = state.global_vendor_loader_src_config_isolate_ts_Loca_8b43938347
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__95f5ae21eb = False
def fn_vendor_loader_src_config_isolate_ts_t2p__95f5ae21eb(state):
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__95f5ae21eb"
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__95f5ae21eb, unit_1fbbf905b949, unit_73e301235121
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__95f5ae21eb:
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_7 as unit_1fbbf905b949
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__95f5ae21eb = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_1fbbf905b949.fn_vendor_loader_src_config_isolate_ts_t2p__3a6bc947b3(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_1fbbf905b949.fn_vendor_loader_src_config_isolate_ts_t2p__3a6bc947b3, invoke, clone, state._function_code(unit_1fbbf905b949.fn_vendor_loader_src_config_isolate_ts_t2p__3a6bc947b3), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "vendor_loader_src_config_isolate_ts:1956", "isolate", 1.0, "", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value
