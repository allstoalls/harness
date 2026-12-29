# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_loader_src_config_entry_ts_t2p_mo_189d8f10f0 = False
def fn_vendor_loader_src_config_entry_ts_t2p_mo_189d8f10f0(state) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_mo_189d8f10f0"
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_mo_189d8f10f0, unit_4510969f2f81, unit_5050791fda55, unit_51fda80c043a, unit_5286cd2fb179, unit_61a42b034eaa, unit_73fb79184e9a, unit_74c57addc6ff, unit_7b3fe7ddb961, unit_8f2114b967b5, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de9cf03b56cf, unit_eb829ee37b31, unit_f2de9e85d636, unit_f3e69b8f1871, unit_fa6768f26563, unit_fab99a42d54c
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_mo_189d8f10f0:
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_6 as unit_4510969f2f81
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_4 as unit_5050791fda55
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_a as unit_5286cd2fb179
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_b as unit_61a42b034eaa
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_9 as unit_73fb79184e9a
        from harness._translated.units.vendor.loader.src.config import entry_b2658ad0dc as unit_74c57addc6ff
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_3 as unit_8f2114b967b5
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_d as unit_de9cf03b56cf
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_c as unit_f2de9e85d636
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_7 as unit_fab99a42d54c
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_mo_189d8f10f0 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_vendor_loader_src_config_entry_ts_Entry__e5ad9c4023.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_3 = _Cell("Entry")
                        _stmt_stack[-1].append(value_3)
                        value_4 = _Cell(False)
                        _stmt_stack[-1].append(value_4)
                        value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_3, value_4)
                        _stmt_stack[-1].append(value_5)
                        local_t2p_l53_5fc9cb59f5_5 = value_5
                        _roots.scopes[-1].append(local_t2p_l53_5fc9cb59f5_5)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        local_t2p_l54_0591951947_7 = value_7
                        _roots.scopes[-1].append(local_t2p_l54_0591951947_7)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_9 = _Cell("Entry")
                        _stmt_stack[-1].append(value_9)
                        value_10 = local_t2p_l53_5fc9cb59f5_5
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        def value_12(capture0):
                            def invoke(argument1, argument2, argument3):
                                return unit_5050791fda55.fn_vendor_loader_src_config_entry_ts_t2p_co_df1f5fb629(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                value_13 = capture0.get()
                                value_14 = _Cell(value_13)
                                return value_12(value_14)
                            return _Function(unit_5050791fda55.fn_vendor_loader_src_config_entry_ts_t2p_co_df1f5fb629, invoke, clone, state._function_code(unit_5050791fda55.fn_vendor_loader_src_config_entry_ts_t2p_co_df1f5fb629), (state, capture0,))
                        value_15 = _roots.keep(value_12(value_11))
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = local_t2p_l54_0591951947_7
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsSourceClassNew_85572____df59c64811(state, value_9, value_16, value_18)
                        _stmt_stack[-1].append(value_19)
                        local_t2p_l55_88de113ff7_19 = value_19
                        _roots.scopes[-1].append(local_t2p_l55_88de113ff7_19)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_21 = local_t2p_l55_88de113ff7_19
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell("prototype")
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_22, value_23)
                        _stmt_stack[-1].append(value_24)
                        local_t2p_l56_3eec12e389_24 = value_24
                        _roots.scopes[-1].append(local_t2p_l56_3eec12e389_24)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_26 = local_t2p_l55_88de113ff7_19
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell("merge")
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell("merge")
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell(2.0)
                        _stmt_stack[-1].append(value_30)
                        value_31 = local_t2p_l53_5fc9cb59f5_5
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        def value_33(capture0):
                            def invoke(argument1, argument2):
                                return unit_61a42b034eaa.fn_vendor_loader_src_config_entry_ts_t2p_ca_5004de69a5(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_34 = capture0.get()
                                value_35 = _Cell(value_34)
                                return value_33(value_35)
                            return _Function(unit_61a42b034eaa.fn_vendor_loader_src_config_entry_ts_t2p_ca_5004de69a5, invoke, clone, state._function_code(unit_61a42b034eaa.fn_vendor_loader_src_config_entry_ts_t2p_ca_5004de69a5), (state, capture0,))
                        value_36 = _roots.keep(value_33(value_32))
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSourceFunction_68759____8ca61ef335(state, value_29, value_30, value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = _Cell(value_38)
                        _stmt_stack[-1].append(value_39)
                        value_40 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDefineMethod_36903____1b90d9c41b(state, value_27, value_28, value_39)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_41 = local_t2p_l56_3eec12e389_24
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = _Cell("context")
                        _stmt_stack[-1].append(value_43)
                        value_44 = _Cell("")
                        _stmt_stack[-1].append(value_44)
                        value_45 = local_t2p_l53_5fc9cb59f5_5
                        value_46 = _Cell(value_45)
                        _stmt_stack[-1].append(value_46)
                        def value_47(capture0):
                            def invoke(argument1, argument2):
                                return unit_f2de9e85d636.fn_vendor_loader_src_config_entry_ts_t2p_ca_70a890e9d7(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_48 = capture0.get()
                                value_49 = _Cell(value_48)
                                return value_47(value_49)
                            return _Function(unit_f2de9e85d636.fn_vendor_loader_src_config_entry_ts_t2p_ca_70a890e9d7, invoke, clone, state._function_code(unit_f2de9e85d636.fn_vendor_loader_src_config_entry_ts_t2p_ca_70a890e9d7), (state, capture0,))
                        value_50 = _roots.keep(value_47(value_46))
                        value_51 = _Cell(value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFunctionNew_68380____cd0d5062a4(state, value_44, value_51)
                        _stmt_stack[-1].append(value_52)
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_54)
                        value_55 = _Cell(value_54)
                        _stmt_stack[-1].append(value_55)
                        value_56 = _Cell(False)
                        _stmt_stack[-1].append(value_56)
                        value_57 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefineAccessor_37147____d595bd9f95(state, value_42, value_43, value_53, value_55, value_56)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_58 = local_t2p_l56_3eec12e389_24
                        value_59 = _Cell(value_58)
                        _stmt_stack[-1].append(value_59)
                        value_60 = _Cell("id")
                        _stmt_stack[-1].append(value_60)
                        value_61 = _Cell("")
                        _stmt_stack[-1].append(value_61)
                        value_62 = local_t2p_l53_5fc9cb59f5_5
                        value_63 = _Cell(value_62)
                        _stmt_stack[-1].append(value_63)
                        def value_64(capture0):
                            def invoke(argument1, argument2):
                                return unit_5286cd2fb179.fn_vendor_loader_src_config_entry_ts_t2p_ca_9e02abe332(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_65 = capture0.get()
                                value_66 = _Cell(value_65)
                                return value_64(value_66)
                            return _Function(unit_5286cd2fb179.fn_vendor_loader_src_config_entry_ts_t2p_ca_9e02abe332, invoke, clone, state._function_code(unit_5286cd2fb179.fn_vendor_loader_src_config_entry_ts_t2p_ca_9e02abe332), (state, capture0,))
                        value_67 = _roots.keep(value_64(value_63))
                        value_68 = _Cell(value_67)
                        _stmt_stack[-1].append(value_68)
                        value_69 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFunctionNew_68380____cd0d5062a4(state, value_61, value_68)
                        _stmt_stack[-1].append(value_69)
                        value_70 = _Cell(value_69)
                        _stmt_stack[-1].append(value_70)
                        value_71 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_71)
                        value_72 = _Cell(value_71)
                        _stmt_stack[-1].append(value_72)
                        value_73 = _Cell(False)
                        _stmt_stack[-1].append(value_73)
                        value_74 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefineAccessor_37147____d595bd9f95(state, value_59, value_60, value_70, value_72, value_73)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_75 = local_t2p_l56_3eec12e389_24
                        value_76 = _Cell(value_75)
                        _stmt_stack[-1].append(value_76)
                        value_77 = _Cell("disabled")
                        _stmt_stack[-1].append(value_77)
                        value_78 = _Cell("")
                        _stmt_stack[-1].append(value_78)
                        value_79 = local_t2p_l53_5fc9cb59f5_5
                        value_80 = _Cell(value_79)
                        _stmt_stack[-1].append(value_80)
                        def value_81(capture0):
                            def invoke(argument1, argument2):
                                return unit_61a42b034eaa.fn_vendor_loader_src_config_entry_ts_t2p_ca_e45008487b(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_82 = capture0.get()
                                value_83 = _Cell(value_82)
                                return value_81(value_83)
                            return _Function(unit_61a42b034eaa.fn_vendor_loader_src_config_entry_ts_t2p_ca_e45008487b, invoke, clone, state._function_code(unit_61a42b034eaa.fn_vendor_loader_src_config_entry_ts_t2p_ca_e45008487b), (state, capture0,))
                        value_84 = _roots.keep(value_81(value_80))
                        value_85 = _Cell(value_84)
                        _stmt_stack[-1].append(value_85)
                        value_86 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFunctionNew_68380____cd0d5062a4(state, value_78, value_85)
                        _stmt_stack[-1].append(value_86)
                        value_87 = _Cell(value_86)
                        _stmt_stack[-1].append(value_87)
                        value_88 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_88)
                        value_89 = _Cell(value_88)
                        _stmt_stack[-1].append(value_89)
                        value_90 = _Cell(False)
                        _stmt_stack[-1].append(value_90)
                        value_91 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefineAccessor_37147____d595bd9f95(state, value_76, value_77, value_87, value_89, value_90)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_92 = local_t2p_l56_3eec12e389_24
                        value_93 = _Cell(value_92)
                        _stmt_stack[-1].append(value_93)
                        value_94 = _Cell("_resolveDisabled")
                        _stmt_stack[-1].append(value_94)
                        value_95 = _Cell("_resolveDisabled")
                        _stmt_stack[-1].append(value_95)
                        value_96 = _Cell(1.0)
                        _stmt_stack[-1].append(value_96)
                        value_97 = local_t2p_l53_5fc9cb59f5_5
                        value_98 = _Cell(value_97)
                        _stmt_stack[-1].append(value_98)
                        def value_99(capture0):
                            def invoke(argument1, argument2):
                                return unit_de9cf03b56cf.fn_vendor_loader_src_config_entry_ts_t2p_ca_da62a0e08b(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_100 = capture0.get()
                                value_101 = _Cell(value_100)
                                return value_99(value_101)
                            return _Function(unit_de9cf03b56cf.fn_vendor_loader_src_config_entry_ts_t2p_ca_da62a0e08b, invoke, clone, state._function_code(unit_de9cf03b56cf.fn_vendor_loader_src_config_entry_ts_t2p_ca_da62a0e08b), (state, capture0,))
                        value_102 = _roots.keep(value_99(value_98))
                        value_103 = _Cell(value_102)
                        _stmt_stack[-1].append(value_103)
                        value_104 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSourceFunction_68759____8ca61ef335(state, value_95, value_96, value_103)
                        _stmt_stack[-1].append(value_104)
                        value_105 = _Cell(value_104)
                        _stmt_stack[-1].append(value_105)
                        value_106 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDefineMethod_36903____1b90d9c41b(state, value_93, value_94, value_105)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_107 = local_t2p_l56_3eec12e389_24
                        value_108 = _Cell(value_107)
                        _stmt_stack[-1].append(value_108)
                        value_109 = _Cell("evaluate")
                        _stmt_stack[-1].append(value_109)
                        value_110 = _Cell("evaluate")
                        _stmt_stack[-1].append(value_110)
                        value_111 = _Cell(1.0)
                        _stmt_stack[-1].append(value_111)
                        value_112 = local_t2p_l53_5fc9cb59f5_5
                        value_113 = _Cell(value_112)
                        _stmt_stack[-1].append(value_113)
                        def value_114(capture0):
                            def invoke(argument1, argument2):
                                return unit_61a42b034eaa.fn_vendor_loader_src_config_entry_ts_t2p_ca_6d38336a18(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_115 = capture0.get()
                                value_116 = _Cell(value_115)
                                return value_114(value_116)
                            return _Function(unit_61a42b034eaa.fn_vendor_loader_src_config_entry_ts_t2p_ca_6d38336a18, invoke, clone, state._function_code(unit_61a42b034eaa.fn_vendor_loader_src_config_entry_ts_t2p_ca_6d38336a18), (state, capture0,))
                        value_117 = _roots.keep(value_114(value_113))
                        value_118 = _Cell(value_117)
                        _stmt_stack[-1].append(value_118)
                        value_119 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSourceFunction_68759____8ca61ef335(state, value_110, value_111, value_118)
                        _stmt_stack[-1].append(value_119)
                        value_120 = _Cell(value_119)
                        _stmt_stack[-1].append(value_120)
                        value_121 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDefineMethod_36903____1b90d9c41b(state, value_108, value_109, value_120)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_122 = local_t2p_l56_3eec12e389_24
                        value_123 = _Cell(value_122)
                        _stmt_stack[-1].append(value_123)
                        value_124 = _Cell("_patchContext")
                        _stmt_stack[-1].append(value_124)
                        value_125 = _Cell("_patchContext")
                        _stmt_stack[-1].append(value_125)
                        value_126 = _Cell(1.0)
                        _stmt_stack[-1].append(value_126)
                        value_127 = local_t2p_l53_5fc9cb59f5_5
                        value_128 = _Cell(value_127)
                        _stmt_stack[-1].append(value_128)
                        def value_129(capture0):
                            def invoke(argument1, argument2):
                                return unit_61a42b034eaa.fn_vendor_loader_src_config_entry_ts_t2p_as_ae4a41598e(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_130 = capture0.get()
                                value_131 = _Cell(value_130)
                                return value_129(value_131)
                            return _Function(unit_61a42b034eaa.fn_vendor_loader_src_config_entry_ts_t2p_as_ae4a41598e, invoke, clone, state._function_code(unit_61a42b034eaa.fn_vendor_loader_src_config_entry_ts_t2p_as_ae4a41598e), (state, capture0,))
                        value_132 = _roots.keep(value_129(value_128))
                        value_133 = _Cell(value_132)
                        _stmt_stack[-1].append(value_133)
                        value_134 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsAsyncFunction_72640____8b2df62c30(state, value_125, value_126, value_133)
                        _stmt_stack[-1].append(value_134)
                        value_135 = _Cell(value_134)
                        _stmt_stack[-1].append(value_135)
                        value_136 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDefineMethod_36903____1b90d9c41b(state, value_123, value_124, value_135)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_137 = local_t2p_l56_3eec12e389_24
                        value_138 = _Cell(value_137)
                        _stmt_stack[-1].append(value_138)
                        value_139 = _Cell("refresh")
                        _stmt_stack[-1].append(value_139)
                        value_140 = _Cell("refresh")
                        _stmt_stack[-1].append(value_140)
                        value_141 = _Cell(0.0)
                        _stmt_stack[-1].append(value_141)
                        value_142 = local_t2p_l53_5fc9cb59f5_5
                        value_143 = _Cell(value_142)
                        _stmt_stack[-1].append(value_143)
                        def value_144(capture0):
                            def invoke(argument1, argument2):
                                return unit_73fb79184e9a.fn_vendor_loader_src_config_entry_ts_t2p_as_5225403eae(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_145 = capture0.get()
                                value_146 = _Cell(value_145)
                                return value_144(value_146)
                            return _Function(unit_73fb79184e9a.fn_vendor_loader_src_config_entry_ts_t2p_as_5225403eae, invoke, clone, state._function_code(unit_73fb79184e9a.fn_vendor_loader_src_config_entry_ts_t2p_as_5225403eae), (state, capture0,))
                        value_147 = _roots.keep(value_144(value_143))
                        value_148 = _Cell(value_147)
                        _stmt_stack[-1].append(value_148)
                        value_149 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsAsyncFunction_72640____8b2df62c30(state, value_140, value_141, value_148)
                        _stmt_stack[-1].append(value_149)
                        value_150 = _Cell(value_149)
                        _stmt_stack[-1].append(value_150)
                        value_151 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDefineMethod_36903____1b90d9c41b(state, value_138, value_139, value_150)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_152 = local_t2p_l56_3eec12e389_24
                        value_153 = _Cell(value_152)
                        _stmt_stack[-1].append(value_153)
                        value_154 = _Cell("update")
                        _stmt_stack[-1].append(value_154)
                        value_155 = _Cell("update")
                        _stmt_stack[-1].append(value_155)
                        value_156 = _Cell(1.0)
                        _stmt_stack[-1].append(value_156)
                        value_157 = local_t2p_l53_5fc9cb59f5_5
                        value_158 = _Cell(value_157)
                        _stmt_stack[-1].append(value_158)
                        def value_159(capture0):
                            def invoke(argument1, argument2):
                                return unit_fab99a42d54c.fn_vendor_loader_src_config_entry_ts_t2p_as_3c8c14bd19(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_160 = capture0.get()
                                value_161 = _Cell(value_160)
                                return value_159(value_161)
                            return _Function(unit_fab99a42d54c.fn_vendor_loader_src_config_entry_ts_t2p_as_3c8c14bd19, invoke, clone, state._function_code(unit_fab99a42d54c.fn_vendor_loader_src_config_entry_ts_t2p_as_3c8c14bd19), (state, capture0,))
                        value_162 = _roots.keep(value_159(value_158))
                        value_163 = _Cell(value_162)
                        _stmt_stack[-1].append(value_163)
                        value_164 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsAsyncFunction_72640____8b2df62c30(state, value_155, value_156, value_163)
                        _stmt_stack[-1].append(value_164)
                        value_165 = _Cell(value_164)
                        _stmt_stack[-1].append(value_165)
                        value_166 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDefineMethod_36903____1b90d9c41b(state, value_153, value_154, value_165)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_167 = local_t2p_l56_3eec12e389_24
                        value_168 = _Cell(value_167)
                        _stmt_stack[-1].append(value_168)
                        value_169 = _Cell("_commitVolatile")
                        _stmt_stack[-1].append(value_169)
                        value_170 = _Cell("_commitVolatile")
                        _stmt_stack[-1].append(value_170)
                        value_171 = _Cell(0.0)
                        _stmt_stack[-1].append(value_171)
                        value_172 = local_t2p_l53_5fc9cb59f5_5
                        value_173 = _Cell(value_172)
                        _stmt_stack[-1].append(value_173)
                        def value_174(capture0):
                            def invoke(argument1, argument2):
                                return unit_8f2114b967b5.fn_vendor_loader_src_config_entry_ts_t2p_ca_0aec28be9c(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_175 = capture0.get()
                                value_176 = _Cell(value_175)
                                return value_174(value_176)
                            return _Function(unit_8f2114b967b5.fn_vendor_loader_src_config_entry_ts_t2p_ca_0aec28be9c, invoke, clone, state._function_code(unit_8f2114b967b5.fn_vendor_loader_src_config_entry_ts_t2p_ca_0aec28be9c), (state, capture0,))
                        value_177 = _roots.keep(value_174(value_173))
                        value_178 = _Cell(value_177)
                        _stmt_stack[-1].append(value_178)
                        value_179 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSourceFunction_68759____8ca61ef335(state, value_170, value_171, value_178)
                        _stmt_stack[-1].append(value_179)
                        value_180 = _Cell(value_179)
                        _stmt_stack[-1].append(value_180)
                        value_181 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDefineMethod_36903____1b90d9c41b(state, value_168, value_169, value_180)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_182 = local_t2p_l56_3eec12e389_24
                        value_183 = _Cell(value_182)
                        _stmt_stack[-1].append(value_183)
                        value_184 = _Cell("getLocation")
                        _stmt_stack[-1].append(value_184)
                        value_185 = _Cell("getLocation")
                        _stmt_stack[-1].append(value_185)
                        value_186 = _Cell(0.0)
                        _stmt_stack[-1].append(value_186)
                        value_187 = local_t2p_l53_5fc9cb59f5_5
                        value_188 = _Cell(value_187)
                        _stmt_stack[-1].append(value_188)
                        def value_189(capture0):
                            def invoke(argument1, argument2):
                                return unit_4510969f2f81.fn_vendor_loader_src_config_entry_ts_t2p_ca_a533069862(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_190 = capture0.get()
                                value_191 = _Cell(value_190)
                                return value_189(value_191)
                            return _Function(unit_4510969f2f81.fn_vendor_loader_src_config_entry_ts_t2p_ca_a533069862, invoke, clone, state._function_code(unit_4510969f2f81.fn_vendor_loader_src_config_entry_ts_t2p_ca_a533069862), (state, capture0,))
                        value_192 = _roots.keep(value_189(value_188))
                        value_193 = _Cell(value_192)
                        _stmt_stack[-1].append(value_193)
                        value_194 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSourceFunction_68759____8ca61ef335(state, value_185, value_186, value_193)
                        _stmt_stack[-1].append(value_194)
                        value_195 = _Cell(value_194)
                        _stmt_stack[-1].append(value_195)
                        value_196 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDefineMethod_36903____1b90d9c41b(state, value_183, value_184, value_195)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_197 = local_t2p_l56_3eec12e389_24
                        value_198 = _Cell(value_197)
                        _stmt_stack[-1].append(value_198)
                        value_199 = _Cell("traceValidation")
                        _stmt_stack[-1].append(value_199)
                        value_200 = _Cell("traceValidation")
                        _stmt_stack[-1].append(value_200)
                        value_201 = _Cell(1.0)
                        _stmt_stack[-1].append(value_201)
                        value_202 = local_t2p_l53_5fc9cb59f5_5
                        value_203 = _Cell(value_202)
                        _stmt_stack[-1].append(value_203)
                        def value_204(capture0):
                            def invoke(argument1, argument2):
                                return unit_5050791fda55.fn_vendor_loader_src_config_entry_ts_t2p_ca_00362ca300(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_205 = capture0.get()
                                value_206 = _Cell(value_205)
                                return value_204(value_206)
                            return _Function(unit_5050791fda55.fn_vendor_loader_src_config_entry_ts_t2p_ca_00362ca300, invoke, clone, state._function_code(unit_5050791fda55.fn_vendor_loader_src_config_entry_ts_t2p_ca_00362ca300), (state, capture0,))
                        value_207 = _roots.keep(value_204(value_203))
                        value_208 = _Cell(value_207)
                        _stmt_stack[-1].append(value_208)
                        value_209 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSourceFunction_68759____8ca61ef335(state, value_200, value_201, value_208)
                        _stmt_stack[-1].append(value_209)
                        value_210 = _Cell(value_209)
                        _stmt_stack[-1].append(value_210)
                        value_211 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDefineMethod_36903____1b90d9c41b(state, value_198, value_199, value_210)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_212 = local_t2p_l56_3eec12e389_24
                        value_213 = _Cell(value_212)
                        _stmt_stack[-1].append(value_213)
                        value_214 = _Cell("_reportImport")
                        _stmt_stack[-1].append(value_214)
                        value_215 = _Cell("_reportImport")
                        _stmt_stack[-1].append(value_215)
                        value_216 = _Cell(1.0)
                        _stmt_stack[-1].append(value_216)
                        value_217 = local_t2p_l53_5fc9cb59f5_5
                        value_218 = _Cell(value_217)
                        _stmt_stack[-1].append(value_218)
                        def value_219(capture0):
                            def invoke(argument1, argument2):
                                return unit_4510969f2f81.fn_vendor_loader_src_config_entry_ts_t2p_ca_ce59539f1c(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_220 = capture0.get()
                                value_221 = _Cell(value_220)
                                return value_219(value_221)
                            return _Function(unit_4510969f2f81.fn_vendor_loader_src_config_entry_ts_t2p_ca_ce59539f1c, invoke, clone, state._function_code(unit_4510969f2f81.fn_vendor_loader_src_config_entry_ts_t2p_ca_ce59539f1c), (state, capture0,))
                        value_222 = _roots.keep(value_219(value_218))
                        value_223 = _Cell(value_222)
                        _stmt_stack[-1].append(value_223)
                        value_224 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSourceFunction_68759____8ca61ef335(state, value_215, value_216, value_223)
                        _stmt_stack[-1].append(value_224)
                        value_225 = _Cell(value_224)
                        _stmt_stack[-1].append(value_225)
                        value_226 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDefineMethod_36903____1b90d9c41b(state, value_213, value_214, value_225)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_227 = local_t2p_l56_3eec12e389_24
                        value_228 = _Cell(value_227)
                        _stmt_stack[-1].append(value_228)
                        value_229 = _Cell("init")
                        _stmt_stack[-1].append(value_229)
                        value_230 = _Cell("init")
                        _stmt_stack[-1].append(value_230)
                        value_231 = _Cell(0.0)
                        _stmt_stack[-1].append(value_231)
                        value_232 = local_t2p_l53_5fc9cb59f5_5
                        value_233 = _Cell(value_232)
                        _stmt_stack[-1].append(value_233)
                        def value_234(capture0):
                            def invoke(argument1, argument2):
                                return unit_8f2114b967b5.fn_vendor_loader_src_config_entry_ts_t2p_as_3a4b69674d(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_235 = capture0.get()
                                value_236 = _Cell(value_235)
                                return value_234(value_236)
                            return _Function(unit_8f2114b967b5.fn_vendor_loader_src_config_entry_ts_t2p_as_3a4b69674d, invoke, clone, state._function_code(unit_8f2114b967b5.fn_vendor_loader_src_config_entry_ts_t2p_as_3a4b69674d), (state, capture0,))
                        value_237 = _roots.keep(value_234(value_233))
                        value_238 = _Cell(value_237)
                        _stmt_stack[-1].append(value_238)
                        value_239 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsAsyncFunction_72640____8b2df62c30(state, value_230, value_231, value_238)
                        _stmt_stack[-1].append(value_239)
                        value_240 = _Cell(value_239)
                        _stmt_stack[-1].append(value_240)
                        value_241 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDefineMethod_36903____1b90d9c41b(state, value_228, value_229, value_240)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_242 = local_t2p_l56_3eec12e389_24
                        value_243 = _Cell(value_242)
                        _stmt_stack[-1].append(value_243)
                        value_244 = _Cell("_init")
                        _stmt_stack[-1].append(value_244)
                        value_245 = _Cell("_init")
                        _stmt_stack[-1].append(value_245)
                        value_246 = _Cell(0.0)
                        _stmt_stack[-1].append(value_246)
                        value_247 = local_t2p_l53_5fc9cb59f5_5
                        value_248 = _Cell(value_247)
                        _stmt_stack[-1].append(value_248)
                        def value_249(capture0):
                            def invoke(argument1, argument2):
                                return unit_de9cf03b56cf.fn_vendor_loader_src_config_entry_ts_t2p_as_9cb043fe25(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_250 = capture0.get()
                                value_251 = _Cell(value_250)
                                return value_249(value_251)
                            return _Function(unit_de9cf03b56cf.fn_vendor_loader_src_config_entry_ts_t2p_as_9cb043fe25, invoke, clone, state._function_code(unit_de9cf03b56cf.fn_vendor_loader_src_config_entry_ts_t2p_as_9cb043fe25), (state, capture0,))
                        value_252 = _roots.keep(value_249(value_248))
                        value_253 = _Cell(value_252)
                        _stmt_stack[-1].append(value_253)
                        value_254 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsAsyncFunction_72640____8b2df62c30(state, value_245, value_246, value_253)
                        _stmt_stack[-1].append(value_254)
                        value_255 = _Cell(value_254)
                        _stmt_stack[-1].append(value_255)
                        value_256 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDefineMethod_36903____1b90d9c41b(state, value_243, value_244, value_255)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_257 = local_t2p_l53_5fc9cb59f5_5
                        value_258 = _Cell(value_257)
                        _stmt_stack[-1].append(value_258)
                        value_259 = local_t2p_l55_88de113ff7_19
                        value_260 = _Cell(value_259)
                        _stmt_stack[-1].append(value_260)
                        value_261 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_258, value_260)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_262 = local_t2p_l55_88de113ff7_19
                        value_263 = _Cell(value_262)
                        _stmt_stack[-1].append(value_263)
                        value_264 = _Cell("key")
                        _stmt_stack[-1].append(value_264)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_265 = _Cell("Symbol")
                                _stmt_stack[-1].append(value_265)
                                value_266 = _Cell(True)
                                _stmt_stack[-1].append(value_266)
                                value_267 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_265, value_266)
                                _stmt_stack[-1].append(value_267)
                                local_t2p_l57_b6d032597d_267 = value_267
                                _roots.scopes[-1].append(local_t2p_l57_b6d032597d_267)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_269 = local_t2p_l57_b6d032597d_267
                                value_270 = _Cell(value_269)
                                _stmt_stack[-1].append(value_270)
                                value_271 = "for"
                                value_272 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_271,))
                                _stmt_stack[-1].append(value_272)
                                value_273 = _Cell(value_272)
                                _stmt_stack[-1].append(value_273)
                                value_274 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_270, value_273)
                                _stmt_stack[-1].append(value_274)
                                local_t2p_l58_6c79e4146d_274 = value_274
                                _roots.scopes[-1].append(local_t2p_l58_6c79e4146d_274)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_276 = local_t2p_l57_b6d032597d_267
                                value_277 = _Cell(value_276)
                                _stmt_stack[-1].append(value_277)
                                value_278 = local_t2p_l58_6c79e4146d_274
                                value_279 = _Cell(value_278)
                                _stmt_stack[-1].append(value_279)
                                value_280 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_277, value_279)
                                _stmt_stack[-1].append(value_280)
                                local_t2p_l59_1390630493_280 = value_280
                                _roots.scopes[-1].append(local_t2p_l59_1390630493_280)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_282 = local_t2p_l59_1390630493_280
                            value_283 = _Cell(value_282)
                            _stmt_stack[-1].append(value_283)
                            value_284 = local_t2p_l57_b6d032597d_267
                            value_285 = _Cell(value_284)
                            _stmt_stack[-1].append(value_285)
                            value_286 = local_t2p_l58_6c79e4146d_274
                            value_287 = _Cell(value_286)
                            _stmt_stack[-1].append(value_287)
                            with _roots.heap.scope_context:
                                try:
                                    value_288 = "cordis.entry"
                                    value_289 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_288,))
                                    value_290 = _Cell(value_289)
                                    value_291 = _Vector([value_290], 1)
                                    local_t2p_l60_9f8a8b22eb_291 = _roots.bind(_Cell(value_291))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_293 = _roots.keep(local_t2p_l60_9f8a8b22eb_291)
                                value_294 = value_293
                            value_295 = _Cell(value_294)
                            _stmt_stack[-1].append(value_295)
                            value_296 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_283, value_285, value_287, value_295)
                            _stmt_stack[-1].append(value_296)
                            value_297 = value_296
                        value_298 = _Cell(value_297)
                        _stmt_stack[-1].append(value_298)
                        value_299 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsDefineClassField_36711__b1f94213e7(state, value_263, value_264, value_298)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_300 = local_t2p_l55_88de113ff7_19
                    value_301 = value_300
                value_302 = _Cell(value_301)
                _stmt_stack[-1].append(value_302)
                value_303 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_2, value_302)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_7fb12f491c = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_7fb12f491c(state, local_t2p_l171_a234491217_0, local_t2p_l172_329f1406cf_1, local_t2p_l173_06567c6827_2, local_t2p_l174_40543aba3e_3) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_7fb12f491c"
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_7fb12f491c, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_7fb12f491c:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_7fb12f491c = True
    with state._heap.frame(state, (local_t2p_l171_a234491217_0, local_t2p_l172_329f1406cf_1, local_t2p_l173_06567c6827_2, local_t2p_l174_40543aba3e_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l174_40543aba3e_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_6, value_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_b93c368c0d = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_b93c368c0d(state, local_t2p_l187_a8ac76b31e_0, local_t2p_l188_42f5e9db0d_1, local_t2p_l189_8a5c294126_2, local_t2p_l190_f685e4f0ec_3) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_b93c368c0d"
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_b93c368c0d, unit_8f2114b967b5, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_b93c368c0d:
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_3 as unit_8f2114b967b5
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_b93c368c0d = True
    with state._heap.frame(state, (local_t2p_l187_a8ac76b31e_0, local_t2p_l188_42f5e9db0d_1, local_t2p_l189_8a5c294126_2, local_t2p_l190_f685e4f0ec_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_5 = local_t2p_l190_f685e4f0ec_3.get()
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell("fiber_4161")
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_6, value_7)
                        _stmt_stack[-1].append(value_8)
                        local_t2p_l191_cb775d94fb_8 = value_8
                        _roots.scopes[-1].append(local_t2p_l191_cb775d94fb_8)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_10 = local_t2p_l191_cb775d94fb_8
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = "_checkImpl"
                        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_11, value_14)
                        _stmt_stack[-1].append(value_15)
                        local_t2p_l192_b4c235048b_15 = value_15
                        _roots.scopes[-1].append(local_t2p_l192_b4c235048b_15)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_17 = local_t2p_l191_cb775d94fb_8
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = local_t2p_l192_b4c235048b_15
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_18, value_20)
                        _stmt_stack[-1].append(value_21)
                        local_t2p_l193_447a231ebb_21 = value_21
                        _roots.scopes[-1].append(local_t2p_l193_447a231ebb_21)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_23 = local_t2p_l193_447a231ebb_21
                    value_24 = _Cell(value_23)
                    _stmt_stack[-1].append(value_24)
                    value_25 = local_t2p_l191_cb775d94fb_8
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = local_t2p_l192_b4c235048b_15
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_29 = local_t2p_l190_f685e4f0ec_3.get()
                            _stmt_stack[-1].append(value_29)
                            value_30 = _Cell(value_29)
                            _stmt_stack[-1].append(value_30)
                            value_31 = _Cell("name_4209")
                            _stmt_stack[-1].append(value_31)
                            value_32 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_30, value_31)
                            _stmt_stack[-1].append(value_32)
                            value_33 = _Cell(value_32)
                            _stmt_stack[-1].append(value_33)
                            value_34 = _roots.keep(_Vector([value_33], 1))
                            local_t2p_l194_cfeac37c04_34 = _roots.bind(_Cell(value_34))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_36 = _roots.keep(local_t2p_l194_cfeac37c04_34)
                        value_37 = value_36
                    value_38 = _Cell(value_37)
                    _stmt_stack[-1].append(value_38)
                    value_39 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_24, value_26, value_28, value_38)
                    _stmt_stack[-1].append(value_39)
                    value_40 = value_39
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_41 = local_t2p_l190_f685e4f0ec_3.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l187_a8ac76b31e_0.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l188_42f5e9db0d_1.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l189_8a5c294126_2.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                def value_49(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_8f2114b967b5.fn_vendor_loader_src_config_entry_ts_t2p_as_85a44f7a05(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_50 = capture0.get()
                        value_51 = _storage._copy_e18b50ad06c684(value_50, True)
                        value_52 = _Cell(value_51)
                        value_53 = capture1.get()
                        value_54 = _Cell(value_53)
                        value_55 = capture2.get()
                        value_56 = _Cell(value_55)
                        return value_49(value_52, value_54, value_56)
                    return _Function(unit_8f2114b967b5.fn_vendor_loader_src_config_entry_ts_t2p_as_85a44f7a05, invoke, clone, state._function_code(unit_8f2114b967b5.fn_vendor_loader_src_config_entry_ts_t2p_as_85a44f7a05), (state, capture0, capture1, capture2,))
                value_57 = _roots.keep(value_49(value_44, value_46, value_48))
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_42, value_58)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_5c83bfb1fe = False
def fn_vendor_loader_src_config_entry_ts_t2p_ca_5c83bfb1fe(state, local_t2p_l430_688a88d892_0, local_t2p_l431_a3c7a6ae7b_1, local_t2p_l432_a407c87dff_2, local_t2p_l433_9754cc4ce1_3):
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_ca_5c83bfb1fe"
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_5c83bfb1fe, unit_c5fed1039dd5, unit_de9cf03b56cf
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_5c83bfb1fe:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_d as unit_de9cf03b56cf
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_5c83bfb1fe = True
    with state._heap.frame(state, (local_t2p_l430_688a88d892_0, local_t2p_l431_a3c7a6ae7b_1, local_t2p_l432_a407c87dff_2, local_t2p_l433_9754cc4ce1_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l431_a3c7a6ae7b_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l433_9754cc4ce1_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l430_688a88d892_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l433_9754cc4ce1_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l433_9754cc4ce1_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l433_9754cc4ce1_3.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(2.0)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_de9cf03b56cf.fn_vendor_loader_src_config_entry_ts_sortKe_bed81b9355(state, value_6, value_8, value_10, value_15, value_20, value_25)
                _stmt_stack[-1].append(value_26)
                _roots.operands[0].append(value_26)
                return value_26
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_f4a229440c = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_f4a229440c(state, local_t2p_l481_b96326ab50_0, local_t2p_l482_951451dd01_1) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_f4a229440c"
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_f4a229440c, unit_73fb79184e9a, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_f4a229440c:
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_9 as unit_73fb79184e9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_f4a229440c = True
    with state._heap.frame(state, (local_t2p_l481_b96326ab50_0, local_t2p_l482_951451dd01_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l482_951451dd01_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l482_951451dd01_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("@t2:async:4544:4574:parameterInput")
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_4, value_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l482_951451dd01_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l481_b96326ab50_0.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15(capture0):
                    def invoke(argument1):
                        return unit_73fb79184e9a.fn_vendor_loader_src_config_entry_ts_t2p_as_54e3a67fbe(state, capture0, _Cell(argument1))
                    def clone():
                        value_16 = capture0.get()
                        value_17 = _Cell(value_16)
                        return value_15(value_17)
                    return _Function(unit_73fb79184e9a.fn_vendor_loader_src_config_entry_ts_t2p_as_54e3a67fbe, invoke, clone, state._function_code(unit_73fb79184e9a.fn_vendor_loader_src_config_entry_ts_t2p_as_54e3a67fbe), (state, capture0,))
                value_18 = _roots.keep(value_15(value_14))
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_12, value_19)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_me_b0f5a31204 = False
def fn_vendor_loader_src_config_entry_ts_t2p_me_b0f5a31204(state, local_t2p_l680_60d4bff0cf_0, local_t2p_l681_68a5fc9c41_1, local_t2p_l682_ba80ab6d2f_2):
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_me_b0f5a31204"
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_me_b0f5a31204, unit_02e8c38ac988, unit_232313f05355, unit_3d0c4d3b503e, unit_51fda80c043a, unit_5f1acd6a945c, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f0ba9b9a908a, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_me_b0f5a31204:
        from harness._translated.units.vendor.loader.src.config import tree_3c01bcbe09 as unit_02e8c38ac988
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from harness._translated.units.vendor.loader.src.config import utils_f1a458bdbd as unit_f0ba9b9a908a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_me_b0f5a31204 = True
    with state._heap.frame(state, (local_t2p_l680_60d4bff0cf_0, local_t2p_l681_68a5fc9c41_1, local_t2p_l682_ba80ab6d2f_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l682_ba80ab6d2f_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = state.global_vendor_loader_src_config_tree_ts_t2p_mod_8c1547b360.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("ModuleNotFoundError")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("ModuleNotFoundError")
                _stmt_stack[-1].append(value_9)
                value_10 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_7, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstanceOf_100539____275a957317(state, value_5, value_11)
                value_13 = value_12
                value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_13,))
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_15)
                if value_16:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_17 = _Cell("location")
                            _stmt_stack[-1].append(value_17)
                            value_18 = _Cell(False)
                            _stmt_stack[-1].append(value_18)
                            value_19 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_17, value_18)
                            _stmt_stack[-1].append(value_19)
                            local_t2p_l683_80b808841d_19 = _roots.bind(_Cell(value_19))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_21 = local_t2p_l683_80b808841d_19.get()
                            _stmt_stack[-1].append(value_21)
                            value_22 = _Cell(value_21)
                            _stmt_stack[-1].append(value_22)
                            with _roots.heap.scope_context:
                                try:
                                    value_23 = local_t2p_l681_68a5fc9c41_1.get()
                                    local_t2p_l684_6b13b4dad6_23 = value_23
                                    _roots.scopes[-1].append(local_t2p_l684_6b13b4dad6_23)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_25 = local_t2p_l684_6b13b4dad6_23
                                    value_26 = _Cell(value_25)
                                    _stmt_stack[-1].append(value_26)
                                    value_27 = "getLocation"
                                    value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_27,))
                                    _stmt_stack[-1].append(value_28)
                                    value_29 = _Cell(value_28)
                                    _stmt_stack[-1].append(value_29)
                                    value_30 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_26, value_29)
                                    _stmt_stack[-1].append(value_30)
                                    local_t2p_l685_bed57af6b0_30 = value_30
                                    _roots.scopes[-1].append(local_t2p_l685_bed57af6b0_30)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_32 = local_t2p_l684_6b13b4dad6_23
                                    value_33 = _Cell(value_32)
                                    _stmt_stack[-1].append(value_33)
                                    value_34 = local_t2p_l685_bed57af6b0_30
                                    value_35 = _Cell(value_34)
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_33, value_35)
                                    _stmt_stack[-1].append(value_36)
                                    local_t2p_l686_92366ffb5a_36 = value_36
                                    _roots.scopes[-1].append(local_t2p_l686_92366ffb5a_36)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_38 = local_t2p_l686_92366ffb5a_36
                                value_39 = _Cell(value_38)
                                _stmt_stack[-1].append(value_39)
                                value_40 = local_t2p_l684_6b13b4dad6_23
                                value_41 = _Cell(value_40)
                                _stmt_stack[-1].append(value_41)
                                value_42 = local_t2p_l685_bed57af6b0_30
                                value_43 = _Cell(value_42)
                                _stmt_stack[-1].append(value_43)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        def value_44():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_45 = "name"
                                                    value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_45,))
                                                    value_47 = _Cell(value_46)
                                                    value_48 = _Vector([value_47], 1)
                                                    local_t2p_l687_bc56bf406b_48 = _roots.bind(_Cell(value_48))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_50 = _roots.keep(local_t2p_l687_bc56bf406b_48)
                                                value_51 = value_50
                                            return value_51
                                        value_52 = _roots.keep(value_44())
                                        value_53 = _Cell(value_52)
                                        _stmt_stack[-1].append(value_53)
                                        value_54 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_53)
                                        _stmt_stack[-1].append(value_54)
                                        value_55 = _Cell(value_54)
                                        _stmt_stack[-1].append(value_55)
                                        value_56 = _roots.keep(_Vector([value_55], 1))
                                        local_t2p_l688_493fa9e565_56 = _roots.bind(_Cell(value_56))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_58 = _roots.keep(local_t2p_l688_493fa9e565_56)
                                    value_59 = value_58
                                value_60 = _Cell(value_59)
                                _stmt_stack[-1].append(value_60)
                                value_61 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_39, value_41, value_43, value_60)
                                _stmt_stack[-1].append(value_61)
                                value_62 = value_61
                            value_63 = _Cell(value_62)
                            _stmt_stack[-1].append(value_63)
                            value_64 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_22, value_63)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        with _roots.heap.statement_context:
                            value_65 = local_t2p_l683_80b808841d_19.get()
                            _stmt_stack[-1].append(value_65)
                            value_66 = _Cell(value_65)
                            _stmt_stack[-1].append(value_66)
                            value_67 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_66)
                            _stmt_stack[-1].append(value_67)
                            value_68 = _Cell(value_67)
                            _stmt_stack[-1].append(value_68)
                            value_69 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_68)
                            if value_69:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_70 = _Cell("first")
                                        _stmt_stack[-1].append(value_70)
                                        value_71 = _Cell(False)
                                        _stmt_stack[-1].append(value_71)
                                        value_72 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_70, value_71)
                                        _stmt_stack[-1].append(value_72)
                                        local_t2p_l689_b1b645e8d3_72 = _roots.bind(_Cell(value_72))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_74 = _Cell("hints")
                                        _stmt_stack[-1].append(value_74)
                                        value_75 = _Cell(False)
                                        _stmt_stack[-1].append(value_75)
                                        value_76 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_74, value_75)
                                        _stmt_stack[-1].append(value_76)
                                        local_t2p_l690_e5fb00f723_76 = _roots.bind(_Cell(value_76))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        def value_78():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_79 = local_t2p_l682_ba80ab6d2f_2.get()
                                                    _stmt_stack[-1].append(value_79)
                                                    value_80 = _Cell(value_79)
                                                    _stmt_stack[-1].append(value_80)
                                                    value_81 = _Cell("message")
                                                    _stmt_stack[-1].append(value_81)
                                                    value_82 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_80, value_81)
                                                    _stmt_stack[-1].append(value_82)
                                                    local_t2p_l691_23161ab220_82 = value_82
                                                    _roots.scopes[-1].append(local_t2p_l691_23161ab220_82)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_84 = local_t2p_l691_23161ab220_82
                                                    value_85 = _Cell(value_84)
                                                    _stmt_stack[-1].append(value_85)
                                                    value_86 = "split"
                                                    value_87 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_86,))
                                                    _stmt_stack[-1].append(value_87)
                                                    value_88 = _Cell(value_87)
                                                    _stmt_stack[-1].append(value_88)
                                                    value_89 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_85, value_88)
                                                    _stmt_stack[-1].append(value_89)
                                                    local_t2p_l692_134db50d7d_89 = value_89
                                                    _roots.scopes[-1].append(local_t2p_l692_134db50d7d_89)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_91 = local_t2p_l691_23161ab220_82
                                                    value_92 = _Cell(value_91)
                                                    _stmt_stack[-1].append(value_92)
                                                    value_93 = local_t2p_l692_134db50d7d_89
                                                    value_94 = _Cell(value_93)
                                                    _stmt_stack[-1].append(value_94)
                                                    value_95 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_92, value_94)
                                                    _stmt_stack[-1].append(value_95)
                                                    local_t2p_l693_291882e2f9_95 = value_95
                                                    _roots.scopes[-1].append(local_t2p_l693_291882e2f9_95)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_97 = local_t2p_l693_291882e2f9_95
                                                value_98 = _Cell(value_97)
                                                _stmt_stack[-1].append(value_98)
                                                value_99 = local_t2p_l691_23161ab220_82
                                                value_100 = _Cell(value_99)
                                                _stmt_stack[-1].append(value_100)
                                                value_101 = local_t2p_l692_134db50d7d_89
                                                value_102 = _Cell(value_101)
                                                _stmt_stack[-1].append(value_102)
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_103 = "\n"
                                                        value_104 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_103,))
                                                        value_105 = _Cell(value_104)
                                                        value_106 = _Vector([value_105], 1)
                                                        local_t2p_l694_4663863b8a_106 = _roots.bind(_Cell(value_106))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_108 = _roots.keep(local_t2p_l694_4663863b8a_106)
                                                    value_109 = value_108
                                                value_110 = _Cell(value_109)
                                                _stmt_stack[-1].append(value_110)
                                                value_111 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_98, value_100, value_102, value_110)
                                                _stmt_stack[-1].append(value_111)
                                                value_112 = value_111
                                            return value_112
                                        value_113 = _roots.keep(value_78())
                                        value_114 = _Cell(value_113)
                                        _stmt_stack[-1].append(value_114)
                                        value_115 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsArrayOf_396999____4efb32e275(state, value_114)
                                        _stmt_stack[-1].append(value_115)
                                        local_t2p_l695_c036deef79_115 = _roots.bind(_Cell(value_115))
                                    with _roots.heap.statement_context:
                                        value_117 = local_t2p_l689_b1b645e8d3_72.get()
                                        _stmt_stack[-1].append(value_117)
                                        value_118 = _Cell(value_117)
                                        _stmt_stack[-1].append(value_118)
                                        def value_119():
                                            with _roots.heap.scope_context:
                                                try:
                                                    local_t2p_l696_cdc11a75b6_119 = _roots.bind(_Cell(None, False))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    value_121 = None
                                                    try:
                                                        try:
                                                            with _roots.heap.statement_context:
                                                                value_123 = local_t2p_l695_c036deef79_115.get()
                                                                _stmt_stack[-1].append(value_123)
                                                                value_124 = _Cell(value_123)
                                                                _stmt_stack[-1].append(value_124)
                                                                value_125 = _Cell(0.0)
                                                                _stmt_stack[-1].append(value_125)
                                                                value_126 = unit_de618a50001c.fn_t2p_rt_core_ts_jsDestructureGet_397829___451f35a165(state, value_124, value_125)
                                                                _stmt_stack[-1].append(value_126)
                                                                local_t2p_l696_cdc11a75b6_119.value = value_126
                                                        except _Thrown as value_122:
                                                            if value_122.type_key == "_exception_e18b50ad06c684":
                                                                with _roots.heap.scope_context:
                                                                    local_t2p_l697_7c5a81d2ed_126 = _roots.bind(_Cell(value_122.value))
                                                                    with _roots.heap.statement_context:
                                                                        value_128 = None
                                                                        try:
                                                                            try:
                                                                                with _roots.heap.statement_context:
                                                                                    value_130 = None
                                                                                    try:
                                                                                        try:
                                                                                            def value_132():
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_133 = local_t2p_l695_c036deef79_115.get()
                                                                                                    _stmt_stack[-1].append(value_133)
                                                                                                    value_134 = _Cell(value_133)
                                                                                                    _stmt_stack[-1].append(value_134)
                                                                                                    value_135 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDestructureClose_399088_85db56ab3e(state, value_134)
                                                                                            value_132()
                                                                                        except _Thrown as value_131:
                                                                                            if value_131.type_key == "_exception_e18b50ad06c684":
                                                                                                with _roots.heap.scope_context:
                                                                                                    local_t2p_l698_842daee19c_135 = _roots.bind(_Cell(value_131.value))
                                                                                            else:
                                                                                                raise
                                                                                    except BaseException as value_131:
                                                                                        value_130 = value_131
                                                                                    if not isinstance(value_130, (_Exit, _Abort)):
                                                                                        try:
                                                                                            with _Unwinding(state, value_130):
                                                                                                pass
                                                                                        except BaseException as value_131:
                                                                                            value_130 = value_131
                                                                                    if value_130 is not None:
                                                                                        raise value_130
                                                                            except _Thrown as value_129:
                                                                                if value_129.type_key == "_exception_e18b50ad06c684":
                                                                                    with _roots.heap.scope_context:
                                                                                        local_t2p_l699_7be156771c_136 = _roots.bind(_Cell(value_129.value))
                                                                                else:
                                                                                    raise
                                                                        except BaseException as value_129:
                                                                            value_128 = value_129
                                                                        if not isinstance(value_128, (_Exit, _Abort)):
                                                                            try:
                                                                                with _Unwinding(state, value_128):
                                                                                    pass
                                                                            except BaseException as value_129:
                                                                                value_128 = value_129
                                                                        if value_128 is not None:
                                                                            raise value_128
                                                                    with _roots.heap.statement_context:
                                                                        value_138 = local_t2p_l697_7c5a81d2ed_126.get()
                                                                        _stmt_stack[-1].append(value_138)
                                                                        raise _Thrown("_exception_e18b50ad06c684", value_138, True)
                                                            else:
                                                                raise
                                                    except BaseException as value_122:
                                                        value_121 = value_122
                                                    if not isinstance(value_121, (_Exit, _Abort)):
                                                        try:
                                                            with _Unwinding(state, value_121):
                                                                pass
                                                        except BaseException as value_122:
                                                            value_121 = value_122
                                                    if value_121 is not None:
                                                        raise value_121
                                                value_139 = local_t2p_l696_cdc11a75b6_119.get()
                                                _stmt_stack[-1].append(value_139)
                                                value_140 = value_139
                                            return value_140
                                        value_141 = _roots.keep(value_119())
                                        value_142 = _Cell(value_141)
                                        _stmt_stack[-1].append(value_142)
                                        value_143 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_118, value_142)
                                    with _roots.heap.statement_context:
                                        value_144 = local_t2p_l690_e5fb00f723_76.get()
                                        _stmt_stack[-1].append(value_144)
                                        value_145 = _Cell(value_144)
                                        _stmt_stack[-1].append(value_145)
                                        def value_146():
                                            with _roots.heap.scope_context:
                                                try:
                                                    local_t2p_l700_7aaa304b72_146 = _roots.bind(_Cell(None, False))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    value_148 = None
                                                    try:
                                                        try:
                                                            with _roots.heap.statement_context:
                                                                value_150 = local_t2p_l695_c036deef79_115.get()
                                                                _stmt_stack[-1].append(value_150)
                                                                value_151 = _Cell(value_150)
                                                                _stmt_stack[-1].append(value_151)
                                                                value_152 = _Cell(1.0)
                                                                _stmt_stack[-1].append(value_152)
                                                                value_153 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsDestructureRest_398275__c153ce8f6d(state, value_151, value_152)
                                                                _stmt_stack[-1].append(value_153)
                                                                local_t2p_l700_7aaa304b72_146.value = value_153
                                                        except _Thrown as value_149:
                                                            if value_149.type_key == "_exception_e18b50ad06c684":
                                                                with _roots.heap.scope_context:
                                                                    local_t2p_l701_5f794eb7c4_153 = _roots.bind(_Cell(value_149.value))
                                                                    with _roots.heap.statement_context:
                                                                        value_155 = None
                                                                        try:
                                                                            try:
                                                                                with _roots.heap.statement_context:
                                                                                    value_157 = None
                                                                                    try:
                                                                                        try:
                                                                                            def value_159():
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_160 = local_t2p_l695_c036deef79_115.get()
                                                                                                    _stmt_stack[-1].append(value_160)
                                                                                                    value_161 = _Cell(value_160)
                                                                                                    _stmt_stack[-1].append(value_161)
                                                                                                    value_162 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDestructureClose_399088_85db56ab3e(state, value_161)
                                                                                            value_159()
                                                                                        except _Thrown as value_158:
                                                                                            if value_158.type_key == "_exception_e18b50ad06c684":
                                                                                                with _roots.heap.scope_context:
                                                                                                    local_t2p_l702_aeca9e656a_162 = _roots.bind(_Cell(value_158.value))
                                                                                            else:
                                                                                                raise
                                                                                    except BaseException as value_158:
                                                                                        value_157 = value_158
                                                                                    if not isinstance(value_157, (_Exit, _Abort)):
                                                                                        try:
                                                                                            with _Unwinding(state, value_157):
                                                                                                pass
                                                                                        except BaseException as value_158:
                                                                                            value_157 = value_158
                                                                                    if value_157 is not None:
                                                                                        raise value_157
                                                                            except _Thrown as value_156:
                                                                                if value_156.type_key == "_exception_e18b50ad06c684":
                                                                                    with _roots.heap.scope_context:
                                                                                        local_t2p_l703_80f3c30de0_163 = _roots.bind(_Cell(value_156.value))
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
                                                                    with _roots.heap.statement_context:
                                                                        value_165 = local_t2p_l701_5f794eb7c4_153.get()
                                                                        _stmt_stack[-1].append(value_165)
                                                                        raise _Thrown("_exception_e18b50ad06c684", value_165, True)
                                                            else:
                                                                raise
                                                    except BaseException as value_149:
                                                        value_148 = value_149
                                                    if not isinstance(value_148, (_Exit, _Abort)):
                                                        try:
                                                            with _Unwinding(state, value_148):
                                                                pass
                                                        except BaseException as value_149:
                                                            value_148 = value_149
                                                    if value_148 is not None:
                                                        raise value_148
                                                value_166 = local_t2p_l700_7aaa304b72_146.get()
                                                _stmt_stack[-1].append(value_166)
                                                value_167 = value_166
                                            return value_167
                                        value_168 = _roots.keep(value_146())
                                        value_169 = _Cell(value_168)
                                        _stmt_stack[-1].append(value_169)
                                        value_170 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_145, value_169)
                                    _stmt_stack.append([])
                                    try:
                                        value_171 = local_t2p_l695_c036deef79_115.get()
                                        _stmt_stack[-1].append(value_171)
                                        value_172 = _Cell(value_171)
                                        _stmt_stack[-1].append(value_172)
                                        value_173 = _Cell(2.0)
                                        _stmt_stack[-1].append(value_173)
                                        value_174 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsDestructureFinish_39875_9482055e31(state, value_172, value_173)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        value_175 = state.global_vendor_loader_src_config_utils_ts_t2p_mo_a45689dff7.get()
                                        _stmt_stack[-1].append(value_175)
                                        value_176 = _Cell(value_175)
                                        _stmt_stack[-1].append(value_176)
                                        value_177 = _Cell("relocate")
                                        _stmt_stack[-1].append(value_177)
                                        value_178 = _Cell("relocate")
                                        _stmt_stack[-1].append(value_178)
                                        value_179 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_176, value_177, value_178)
                                        _stmt_stack[-1].append(value_179)
                                        value_180 = _Cell(value_179)
                                        _stmt_stack[-1].append(value_180)
                                        value_181 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        _stmt_stack[-1].append(value_181)
                                        value_182 = _Cell(value_181)
                                        _stmt_stack[-1].append(value_182)
                                        def value_183():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_184 = local_t2p_l682_ba80ab6d2f_2.get()
                                                    _stmt_stack[-1].append(value_184)
                                                    value_185 = _Cell(value_184)
                                                    _stmt_stack[-1].append(value_185)
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_186 = _Vector([], 0)
                                                                    local_t2p_l704_98633b8250_186 = _roots.bind(_Cell(value_186))
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                with _roots.heap.statement_context:
                                                                    value_188 = local_t2p_l704_98633b8250_186.get()
                                                                    _stmt_stack[-1].append(value_188)
                                                                    value_189 = ""
                                                                    value_190 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_189,))
                                                                    _stmt_stack[-1].append(value_190)
                                                                    value_191 = _Cell(value_190)
                                                                    _stmt_stack[-1].append(value_191)
                                                                    value_192 = local_t2p_l689_b1b645e8d3_72.get()
                                                                    _stmt_stack[-1].append(value_192)
                                                                    value_193 = _Cell(value_192)
                                                                    _stmt_stack[-1].append(value_193)
                                                                    value_194 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_193)
                                                                    _stmt_stack[-1].append(value_194)
                                                                    value_195 = _Cell(value_194)
                                                                    _stmt_stack[-1].append(value_195)
                                                                    value_196 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_195)
                                                                    _stmt_stack[-1].append(value_196)
                                                                    value_197 = _Cell(value_196)
                                                                    _stmt_stack[-1].append(value_197)
                                                                    value_198 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsAdd_364686____2f524fcd58(state, value_191, value_197)
                                                                    _stmt_stack[-1].append(value_198)
                                                                    value_199 = _Cell(value_198)
                                                                    _stmt_stack[-1].append(value_199)
                                                                    value_200 = " (at name, "
                                                                    value_201 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_200,))
                                                                    _stmt_stack[-1].append(value_201)
                                                                    value_202 = _Cell(value_201)
                                                                    _stmt_stack[-1].append(value_202)
                                                                    value_203 = state.global_vendor_loader_src_config_utils_ts_t2p_mo_a45689dff7.get()
                                                                    _stmt_stack[-1].append(value_203)
                                                                    value_204 = _Cell(value_203)
                                                                    _stmt_stack[-1].append(value_204)
                                                                    value_205 = _Cell("formatLocation")
                                                                    _stmt_stack[-1].append(value_205)
                                                                    value_206 = _Cell("formatLocation")
                                                                    _stmt_stack[-1].append(value_206)
                                                                    value_207 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_204, value_205, value_206)
                                                                    _stmt_stack[-1].append(value_207)
                                                                    value_208 = _Cell(value_207)
                                                                    _stmt_stack[-1].append(value_208)
                                                                    value_209 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                    _stmt_stack[-1].append(value_209)
                                                                    value_210 = _Cell(value_209)
                                                                    _stmt_stack[-1].append(value_210)
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_211 = local_t2p_l683_80b808841d_19.get()
                                                                            _stmt_stack[-1].append(value_211)
                                                                            value_212 = _Cell(value_211)
                                                                            _stmt_stack[-1].append(value_212)
                                                                            value_213 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_212)
                                                                            _stmt_stack[-1].append(value_213)
                                                                            value_214 = _Cell(value_213)
                                                                            _stmt_stack[-1].append(value_214)
                                                                            value_215 = _roots.keep(_Vector([value_214], 1))
                                                                            local_t2p_l705_e7f5534963_215 = _roots.bind(_Cell(value_215))
                                                                        value_217 = _roots.keep(local_t2p_l705_e7f5534963_215)
                                                                        value_218 = value_217
                                                                    value_219 = _Cell(value_218)
                                                                    _stmt_stack[-1].append(value_219)
                                                                    value_220 = _Cell("formatLocation")
                                                                    _stmt_stack[-1].append(value_220)
                                                                    value_221 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_221)
                                                                    value_222 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_208, value_210, value_219, value_220, value_221)
                                                                    _stmt_stack[-1].append(value_222)
                                                                    value_223 = _Cell(value_222)
                                                                    _stmt_stack[-1].append(value_223)
                                                                    value_224 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_223)
                                                                    _stmt_stack[-1].append(value_224)
                                                                    value_225 = _Cell(value_224)
                                                                    _stmt_stack[-1].append(value_225)
                                                                    value_226 = ")"
                                                                    value_227 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_226,))
                                                                    _stmt_stack[-1].append(value_227)
                                                                    value_228 = _Cell(value_227)
                                                                    _stmt_stack[-1].append(value_228)
                                                                    value_229 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsAdd_364686____2f524fcd58(state, value_225, value_228)
                                                                    _stmt_stack[-1].append(value_229)
                                                                    value_230 = _Cell(value_229)
                                                                    _stmt_stack[-1].append(value_230)
                                                                    value_231 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsAdd_364686____2f524fcd58(state, value_202, value_230)
                                                                    _stmt_stack[-1].append(value_231)
                                                                    value_232 = _Cell(value_231)
                                                                    _stmt_stack[-1].append(value_232)
                                                                    value_233 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsAdd_364686____2f524fcd58(state, value_199, value_232)
                                                                    _stmt_stack[-1].append(value_233)
                                                                    value_234 = value_188.capacity
                                                                    try:
                                                                        value_188.cells.append(_Cell(value_233))
                                                                        value_235 = len(value_188.cells)
                                                                        value_188.capacity = value_234 if value_235 <= value_234 else max(value_235, max(1, value_234 * 2))
                                                                        if value_188.capacity != value_234:
                                                                            value_188.owner = object()
                                                                    except (MemoryError, OverflowError):
                                                                        raise PortableFault(1, None)
                                                                with _roots.heap.statement_context:
                                                                    value_236 = _roots.keep(local_t2p_l704_98633b8250_186)
                                                                    value_237 = _Cell(value_236)
                                                                    _stmt_stack[-1].append(value_237)
                                                                    value_238 = local_t2p_l690_e5fb00f723_76.get()
                                                                    _stmt_stack[-1].append(value_238)
                                                                    value_239 = _Cell(value_238)
                                                                    _stmt_stack[-1].append(value_239)
                                                                    value_240 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_239)
                                                                    _stmt_stack[-1].append(value_240)
                                                                    value_241 = _Cell(value_240)
                                                                    _stmt_stack[-1].append(value_241)
                                                                    value_242 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSpreadInto_288096____98a90c0f8f(state, value_237, value_241)
                                                                value_243 = _roots.keep(local_t2p_l704_98633b8250_186)
                                                                value_244 = value_243
                                                            value_245 = _Cell(value_244)
                                                            _stmt_stack[-1].append(value_245)
                                                            value_246 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_245)
                                                            _stmt_stack[-1].append(value_246)
                                                            local_t2p_l706_09657225a7_246 = value_246
                                                            _roots.scopes[-1].append(local_t2p_l706_09657225a7_246)
                                                        with _roots.heap.statement_context:
                                                            value_248 = local_t2p_l706_09657225a7_246
                                                            value_249 = _Cell(value_248)
                                                            _stmt_stack[-1].append(value_249)
                                                            value_250 = "join"
                                                            value_251 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_250,))
                                                            _stmt_stack[-1].append(value_251)
                                                            value_252 = _Cell(value_251)
                                                            _stmt_stack[-1].append(value_252)
                                                            value_253 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_249, value_252)
                                                            _stmt_stack[-1].append(value_253)
                                                            local_t2p_l707_808941561b_253 = value_253
                                                            _roots.scopes[-1].append(local_t2p_l707_808941561b_253)
                                                        with _roots.heap.statement_context:
                                                            value_255 = local_t2p_l706_09657225a7_246
                                                            value_256 = _Cell(value_255)
                                                            _stmt_stack[-1].append(value_256)
                                                            value_257 = local_t2p_l707_808941561b_253
                                                            value_258 = _Cell(value_257)
                                                            _stmt_stack[-1].append(value_258)
                                                            value_259 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_256, value_258)
                                                            _stmt_stack[-1].append(value_259)
                                                            local_t2p_l708_5e30f2c0b4_259 = value_259
                                                            _roots.scopes[-1].append(local_t2p_l708_5e30f2c0b4_259)
                                                        value_261 = local_t2p_l708_5e30f2c0b4_259
                                                        value_262 = _Cell(value_261)
                                                        _stmt_stack[-1].append(value_262)
                                                        value_263 = local_t2p_l706_09657225a7_246
                                                        value_264 = _Cell(value_263)
                                                        _stmt_stack[-1].append(value_264)
                                                        value_265 = local_t2p_l707_808941561b_253
                                                        value_266 = _Cell(value_265)
                                                        _stmt_stack[-1].append(value_266)
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_267 = "\n"
                                                                value_268 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_267,))
                                                                value_269 = _Cell(value_268)
                                                                value_270 = _Vector([value_269], 1)
                                                                local_t2p_l709_b1faa52625_270 = _roots.bind(_Cell(value_270))
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            value_272 = _roots.keep(local_t2p_l709_b1faa52625_270)
                                                            value_273 = value_272
                                                        value_274 = _Cell(value_273)
                                                        _stmt_stack[-1].append(value_274)
                                                        value_275 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_262, value_264, value_266, value_274)
                                                        _stmt_stack[-1].append(value_275)
                                                        value_276 = value_275
                                                    value_277 = _Cell(value_276)
                                                    _stmt_stack[-1].append(value_277)
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_278 = local_t2p_l681_68a5fc9c41_1.get()
                                                            local_t2p_l710_4392852b6a_278 = value_278
                                                            _roots.scopes[-1].append(local_t2p_l710_4392852b6a_278)
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        with _roots.heap.statement_context:
                                                            value_280 = local_t2p_l710_4392852b6a_278
                                                            value_281 = _Cell(value_280)
                                                            _stmt_stack[-1].append(value_281)
                                                            value_282 = "getOuterStack"
                                                            value_283 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_282,))
                                                            _stmt_stack[-1].append(value_283)
                                                            value_284 = _Cell(value_283)
                                                            _stmt_stack[-1].append(value_284)
                                                            value_285 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_281, value_284)
                                                            _stmt_stack[-1].append(value_285)
                                                            local_t2p_l711_e6ca9a797e_285 = value_285
                                                            _roots.scopes[-1].append(local_t2p_l711_e6ca9a797e_285)
                                                        with _roots.heap.statement_context:
                                                            value_287 = local_t2p_l710_4392852b6a_278
                                                            value_288 = _Cell(value_287)
                                                            _stmt_stack[-1].append(value_288)
                                                            value_289 = local_t2p_l711_e6ca9a797e_285
                                                            value_290 = _Cell(value_289)
                                                            _stmt_stack[-1].append(value_290)
                                                            value_291 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_288, value_290)
                                                            _stmt_stack[-1].append(value_291)
                                                            local_t2p_l712_bf83713cf2_291 = value_291
                                                            _roots.scopes[-1].append(local_t2p_l712_bf83713cf2_291)
                                                        value_293 = local_t2p_l712_bf83713cf2_291
                                                        value_294 = _Cell(value_293)
                                                        _stmt_stack[-1].append(value_294)
                                                        value_295 = local_t2p_l710_4392852b6a_278
                                                        value_296 = _Cell(value_295)
                                                        _stmt_stack[-1].append(value_296)
                                                        value_297 = local_t2p_l711_e6ca9a797e_285
                                                        value_298 = _Cell(value_297)
                                                        _stmt_stack[-1].append(value_298)
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_299 = _Vector([], 0)
                                                                local_t2p_l713_5ca124dbfe_299 = _roots.bind(_Cell(value_299))
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            value_301 = _roots.keep(local_t2p_l713_5ca124dbfe_299)
                                                            value_302 = value_301
                                                        value_303 = _Cell(value_302)
                                                        _stmt_stack[-1].append(value_303)
                                                        value_304 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_294, value_296, value_298, value_303)
                                                        _stmt_stack[-1].append(value_304)
                                                        value_305 = value_304
                                                    value_306 = _Cell(value_305)
                                                    _stmt_stack[-1].append(value_306)
                                                    value_307 = _roots.keep(_Vector([value_185, value_277, value_306], 3))
                                                    local_t2p_l714_8cfc59fefb_307 = _roots.bind(_Cell(value_307))
                                                value_309 = _roots.keep(local_t2p_l714_8cfc59fefb_307)
                                                value_310 = value_309
                                            return value_310
                                        value_311 = _roots.keep(value_183())
                                        value_312 = _Cell(value_311)
                                        _stmt_stack[-1].append(value_312)
                                        value_313 = _Cell("relocate")
                                        _stmt_stack[-1].append(value_313)
                                        value_314 = _Cell(True)
                                        _stmt_stack[-1].append(value_314)
                                        value_315 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_180, value_182, value_312, value_313, value_314)
                                        _stmt_stack[-1].append(value_315)
                            else:
                                pass
                else:
                    pass
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_316 = local_t2p_l681_68a5fc9c41_1.get()
                        _stmt_stack[-1].append(value_316)
                        value_317 = _Cell(value_316)
                        _stmt_stack[-1].append(value_317)
                        value_318 = _Cell("ctx")
                        _stmt_stack[-1].append(value_318)
                        value_319 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_317, value_318)
                        _stmt_stack[-1].append(value_319)
                        value_320 = _Cell(value_319)
                        _stmt_stack[-1].append(value_320)
                        value_321 = _Cell("logger")
                        _stmt_stack[-1].append(value_321)
                        value_322 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_320, value_321)
                        _stmt_stack[-1].append(value_322)
                        local_t2p_l715_cfe8407563_322 = value_322
                        _roots.scopes[-1].append(local_t2p_l715_cfe8407563_322)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_324 = local_t2p_l715_cfe8407563_322
                        value_325 = _Cell(value_324)
                        _stmt_stack[-1].append(value_325)
                        value_326 = "error"
                        value_327 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_326,))
                        _stmt_stack[-1].append(value_327)
                        value_328 = _Cell(value_327)
                        _stmt_stack[-1].append(value_328)
                        value_329 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_325, value_328)
                        _stmt_stack[-1].append(value_329)
                        local_t2p_l716_627dc18c6e_329 = value_329
                        _roots.scopes[-1].append(local_t2p_l716_627dc18c6e_329)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_331 = local_t2p_l715_cfe8407563_322
                        value_332 = _Cell(value_331)
                        _stmt_stack[-1].append(value_332)
                        value_333 = local_t2p_l716_627dc18c6e_329
                        value_334 = _Cell(value_333)
                        _stmt_stack[-1].append(value_334)
                        value_335 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_332, value_334)
                        _stmt_stack[-1].append(value_335)
                        local_t2p_l717_52e2ccf3b4_335 = value_335
                        _roots.scopes[-1].append(local_t2p_l717_52e2ccf3b4_335)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_337 = local_t2p_l717_52e2ccf3b4_335
                    value_338 = _Cell(value_337)
                    _stmt_stack[-1].append(value_338)
                    value_339 = local_t2p_l715_cfe8407563_322
                    value_340 = _Cell(value_339)
                    _stmt_stack[-1].append(value_340)
                    value_341 = local_t2p_l716_627dc18c6e_329
                    value_342 = _Cell(value_341)
                    _stmt_stack[-1].append(value_342)
                    with _roots.heap.scope_context:
                        try:
                            value_343 = local_t2p_l682_ba80ab6d2f_2.get()
                            value_344 = _Cell(value_343)
                            value_345 = _Vector([value_344], 1)
                            local_t2p_l718_7619bdef54_345 = _roots.bind(_Cell(value_345))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_347 = _roots.keep(local_t2p_l718_7619bdef54_345)
                        value_348 = value_347
                    value_349 = _Cell(value_348)
                    _stmt_stack[-1].append(value_349)
                    value_350 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_338, value_340, value_342, value_349)
                    _stmt_stack[-1].append(value_350)
                    value_351 = value_350
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_352 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_352)
                raise _Return(value_352)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_9e3012f8e7 = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_9e3012f8e7(state, local_t2p_l772_01e028b4d2_0, local_t2p_l773_25a2d54c13_1) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_9e3012f8e7"
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_9e3012f8e7, unit_2ba5cc3acfc5, unit_9cf40e83cb9a, unit_a28d0c353178, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_9e3012f8e7:
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_1 as unit_2ba5cc3acfc5
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_9e3012f8e7 = True
    with state._heap.frame(state, (local_t2p_l772_01e028b4d2_0, local_t2p_l773_25a2d54c13_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_3 = local_t2p_l773_25a2d54c13_1.get()
                        _stmt_stack[-1].append(value_3)
                        value_4 = _Cell(value_3)
                        _stmt_stack[-1].append(value_4)
                        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_4)
                        _stmt_stack[-1].append(value_5)
                        local_t2p_l774_f1bfee5ad1_5 = value_5
                        _roots.scopes[-1].append(local_t2p_l774_f1bfee5ad1_5)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_7 = "_initTask"
                        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_7,))
                        local_t2p_l775_706758f197_8 = value_8
                        _roots.scopes[-1].append(local_t2p_l775_706758f197_8)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_10 = _Cell("undefined")
                            _stmt_stack[-1].append(value_10)
                            value_11 = _Cell(True)
                            _stmt_stack[-1].append(value_11)
                            value_12 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_10, value_11)
                            _stmt_stack[-1].append(value_12)
                            local_t2p_l776_8a3d472d54_12 = value_12
                            _roots.scopes[-1].append(local_t2p_l776_8a3d472d54_12)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_14 = local_t2p_l774_f1bfee5ad1_5
                            value_15 = _Cell(value_14)
                            _stmt_stack[-1].append(value_15)
                            value_16 = local_t2p_l775_706758f197_8
                            value_17 = _Cell(value_16)
                            _stmt_stack[-1].append(value_17)
                            value_18 = local_t2p_l776_8a3d472d54_12
                            value_19 = _Cell(value_18)
                            _stmt_stack[-1].append(value_19)
                            value_20 = _Cell(True)
                            _stmt_stack[-1].append(value_20)
                            value_21 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSetKeyMode_350339____2fb91fc3d3(state, value_15, value_17, value_19, value_20)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_22 = local_t2p_l776_8a3d472d54_12
                        value_23 = value_22
                    value_24 = _roots.keep(value_23)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_25 = local_t2p_l773_25a2d54c13_1.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l772_01e028b4d2_0.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                def value_29(capture0):
                    def invoke(argument1):
                        return unit_2ba5cc3acfc5.fn_vendor_loader_src_config_entry_ts_t2p_as_10ccf4ff09(state, capture0, _Cell(argument1))
                    def clone():
                        value_30 = capture0.get()
                        value_31 = _Cell(value_30)
                        return value_29(value_31)
                    return _Function(unit_2ba5cc3acfc5.fn_vendor_loader_src_config_entry_ts_t2p_as_10ccf4ff09, invoke, clone, state._function_code(unit_2ba5cc3acfc5.fn_vendor_loader_src_config_entry_ts_t2p_as_10ccf4ff09), (state, capture0,))
                value_32 = _roots.keep(value_29(value_28))
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_26, value_33)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_50f062efc2 = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_50f062efc2(state, local_t2p_l802_ff0ab0d4d6_0, local_t2p_l803_d977491218_1) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_50f062efc2"
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_50f062efc2, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_50f062efc2:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_50f062efc2 = True
    with state._heap.frame(state, (local_t2p_l802_ff0ab0d4d6_0, local_t2p_l803_d977491218_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l803_d977491218_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_4, value_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_26f840b79e = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_26f840b79e(state, local_t2p_l860_be2c5d7a16_0, local_t2p_l861_4b34706d3a_1) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_26f840b79e"
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_26f840b79e, unit_5286cd2fb179, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_26f840b79e:
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_a as unit_5286cd2fb179
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_26f840b79e = True
    with state._heap.frame(state, (local_t2p_l860_be2c5d7a16_0, local_t2p_l861_4b34706d3a_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l861_4b34706d3a_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l861_4b34706d3a_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l860_be2c5d7a16_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                def value_11(capture0):
                    def invoke(argument1):
                        return unit_5286cd2fb179.fn_vendor_loader_src_config_entry_ts_t2p_as_006379dd53(state, capture0, _Cell(argument1))
                    def clone():
                        value_12 = capture0.get()
                        value_13 = _Cell(value_12)
                        return value_11(value_13)
                    return _Function(unit_5286cd2fb179.fn_vendor_loader_src_config_entry_ts_t2p_as_006379dd53, invoke, clone, state._function_code(unit_5286cd2fb179.fn_vendor_loader_src_config_entry_ts_t2p_as_006379dd53), (state, capture0,))
                value_14 = _roots.keep(value_11(value_10))
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_4, value_8, value_15)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_Entry__8c73833f02 = False
def fn_vendor_loader_src_config_entry_ts_Entry__8c73833f02(state):
    "Generated function: fn_vendor_loader_src_config_entry_ts_Entry__8c73833f02"
    global _linked_fn_vendor_loader_src_config_entry_ts_Entry__8c73833f02, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_config_entry_ts_Entry__8c73833f02:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_config_entry_ts_Entry__8c73833f02 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("Entry")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(True)
                _stmt_stack[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1, value_2)
                _stmt_stack[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value
