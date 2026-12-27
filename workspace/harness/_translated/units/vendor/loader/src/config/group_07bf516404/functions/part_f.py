# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_loader_src_config_group_ts_t2p_mo_7bdce5100e = False
def fn_vendor_loader_src_config_group_ts_t2p_mo_7bdce5100e(state) -> None:
    "Generated function: fn_vendor_loader_src_config_group_ts_t2p_mo_7bdce5100e"
    global _linked_fn_vendor_loader_src_config_group_ts_t2p_mo_7bdce5100e, unit_201ee838ff6f, unit_22183e80031a, unit_232313f05355, unit_3d0c4d3b503e, unit_4851991deb95, unit_4d89f1d7a209, unit_51fda80c043a, unit_55be0e491afa, unit_5f1acd6a945c, unit_5f712ce56f7a, unit_73e301235121, unit_7b3fe7ddb961, unit_8708833b1cd3, unit_8996efbea591, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a08a743a62ea, unit_a653669a8ed1, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_cb71145493b5, unit_d79bc5f7d0bd, unit_de5d9bd8d77f, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_config_group_ts_t2p_mo_7bdce5100e:
        from harness._translated.units.vendor.loader.src.config.group_07bf516404.functions import part_a as unit_201ee838ff6f
        from harness._translated.units.vendor.loader.src.config.group_07bf516404.functions import part_b as unit_22183e80031a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from harness._translated.units.vendor.loader.src.config import group_07bf516404 as unit_4851991deb95
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.loader.src.config.group_07bf516404.functions import part_2 as unit_55be0e491afa
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.vendor.loader.src.config.group_07bf516404.functions import part_c as unit_5f712ce56f7a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from harness._translated.units.vendor.cordis.src import index_f603e153a4 as unit_8708833b1cd3
        from harness._translated.units.vendor.loader.src.config.group_07bf516404.functions import part_0 as unit_8996efbea591
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from harness._translated.units.vendor.loader.src.config.group_07bf516404.functions import part_7 as unit_a08a743a62ea
        from harness._translated.units.vendor.loader.src.config.group_07bf516404.functions import part_9 as unit_a653669a8ed1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from harness._translated.units.vendor.loader.src.config.group_07bf516404.functions import part_3 as unit_cb71145493b5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import async_generator_e0f8d319fe as unit_de5d9bd8d77f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_config_group_ts_t2p_mo_7bdce5100e = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_vendor_loader_src_config_group_ts_EntryG_883dcd0bdc.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_3 = _Cell("EntryGroup")
                        _stmt_stack[-1].append(value_3)
                        value_4 = _Cell(False)
                        _stmt_stack[-1].append(value_4)
                        value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_3, value_4)
                        _stmt_stack[-1].append(value_5)
                        local_t2p_l1_135d58562b_5 = value_5
                        _roots.scopes[-1].append(local_t2p_l1_135d58562b_5)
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
                        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                        local_t2p_l2_2f5406a576_7 = value_7
                        _roots.scopes[-1].append(local_t2p_l2_2f5406a576_7)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_9 = _Cell("EntryGroup")
                        _stmt_stack[-1].append(value_9)
                        value_10 = local_t2p_l1_135d58562b_5
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        def value_12(capture0):
                            def invoke(argument1, argument2, argument3):
                                return fn_vendor_loader_src_config_group_ts_t2p_co_088ff6876b(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                value_13 = capture0.get()
                                value_14 = _Cell(value_13)
                                return value_12(value_14)
                            return _Function(fn_vendor_loader_src_config_group_ts_t2p_co_088ff6876b, invoke, clone, state._function_code(fn_vendor_loader_src_config_group_ts_t2p_co_088ff6876b), (state, capture0,))
                        value_15 = _roots.keep(value_12(value_11))
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = local_t2p_l2_2f5406a576_7
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_232313f05355.fn_t2p_rt_core_ts_jsSourceClassNew_84369____8865bd7be9(state, value_9, value_16, value_18)
                        _stmt_stack[-1].append(value_19)
                        local_t2p_l3_4724bf89c3_19 = value_19
                        _roots.scopes[-1].append(local_t2p_l3_4724bf89c3_19)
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
                        value_21 = local_t2p_l3_4724bf89c3_19
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell("prototype")
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_22, value_23)
                        _stmt_stack[-1].append(value_24)
                        local_t2p_l4_683efe3e44_24 = value_24
                        _roots.scopes[-1].append(local_t2p_l4_683efe3e44_24)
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
                        value_26 = local_t2p_l4_683efe3e44_24
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell("context")
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell("")
                        _stmt_stack[-1].append(value_29)
                        value_30 = local_t2p_l1_135d58562b_5
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        def value_32(capture0):
                            def invoke(argument1, argument2):
                                return unit_201ee838ff6f.fn_vendor_loader_src_config_group_ts_t2p_ca_c6381ee6ed(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_33 = capture0.get()
                                value_34 = _Cell(value_33)
                                return value_32(value_34)
                            return _Function(unit_201ee838ff6f.fn_vendor_loader_src_config_group_ts_t2p_ca_c6381ee6ed, invoke, clone, state._function_code(unit_201ee838ff6f.fn_vendor_loader_src_config_group_ts_t2p_ca_c6381ee6ed), (state, capture0,))
                        value_35 = _roots.keep(value_32(value_31))
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFunctionNew_67177____80b1222c1c(state, value_29, value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                        _stmt_stack[-1].append(value_39)
                        value_40 = _Cell(value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = _Cell(False)
                        _stmt_stack[-1].append(value_41)
                        value_42 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsDefineAccessor_36332____715de1a10c(state, value_27, value_28, value_38, value_40, value_41)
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
                        value_43 = local_t2p_l4_683efe3e44_24
                        value_44 = _Cell(value_43)
                        _stmt_stack[-1].append(value_44)
                        value_45 = _Cell("create")
                        _stmt_stack[-1].append(value_45)
                        value_46 = _Cell("create")
                        _stmt_stack[-1].append(value_46)
                        value_47 = _Cell(1.0)
                        _stmt_stack[-1].append(value_47)
                        value_48 = local_t2p_l1_135d58562b_5
                        value_49 = _Cell(value_48)
                        _stmt_stack[-1].append(value_49)
                        def value_50(capture0):
                            def invoke(argument1, argument2):
                                return unit_5f712ce56f7a.fn_vendor_loader_src_config_group_ts_t2p_as_73d780cc82(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_51 = capture0.get()
                                value_52 = _Cell(value_51)
                                return value_50(value_52)
                            return _Function(unit_5f712ce56f7a.fn_vendor_loader_src_config_group_ts_t2p_as_73d780cc82, invoke, clone, state._function_code(unit_5f712ce56f7a.fn_vendor_loader_src_config_group_ts_t2p_as_73d780cc82), (state, capture0,))
                        value_53 = _roots.keep(value_50(value_49))
                        value_54 = _Cell(value_53)
                        _stmt_stack[-1].append(value_54)
                        value_55 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsAsyncFunction_71437____738c0ca80b(state, value_46, value_47, value_54)
                        _stmt_stack[-1].append(value_55)
                        value_56 = _Cell(value_55)
                        _stmt_stack[-1].append(value_56)
                        value_57 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsDefineMethod_36088____8416e59a9f(state, value_44, value_45, value_56)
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
                        value_58 = local_t2p_l4_683efe3e44_24
                        value_59 = _Cell(value_58)
                        _stmt_stack[-1].append(value_59)
                        value_60 = _Cell("getOuterStack")
                        _stmt_stack[-1].append(value_60)
                        value_61 = _Cell("getOuterStack")
                        _stmt_stack[-1].append(value_61)
                        value_62 = _Cell(1.0)
                        _stmt_stack[-1].append(value_62)
                        value_63 = local_t2p_l1_135d58562b_5
                        value_64 = _Cell(value_63)
                        _stmt_stack[-1].append(value_64)
                        def value_65(capture0):
                            def invoke(argument1, argument2):
                                return unit_8996efbea591.fn_vendor_loader_src_config_group_ts_t2p_ca_551b669dad(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_66 = capture0.get()
                                value_67 = _Cell(value_66)
                                return value_65(value_67)
                            return _Function(unit_8996efbea591.fn_vendor_loader_src_config_group_ts_t2p_ca_551b669dad, invoke, clone, state._function_code(unit_8996efbea591.fn_vendor_loader_src_config_group_ts_t2p_ca_551b669dad), (state, capture0,))
                        value_68 = _roots.keep(value_65(value_64))
                        value_69 = _Cell(value_68)
                        _stmt_stack[-1].append(value_69)
                        value_70 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSourceFunction_67556____092f9ef093(state, value_61, value_62, value_69)
                        _stmt_stack[-1].append(value_70)
                        value_71 = _Cell(value_70)
                        _stmt_stack[-1].append(value_71)
                        value_72 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsDefineMethod_36088____8416e59a9f(state, value_59, value_60, value_71)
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
                        value_73 = local_t2p_l4_683efe3e44_24
                        value_74 = _Cell(value_73)
                        _stmt_stack[-1].append(value_74)
                        value_75 = _Cell("_reject")
                        _stmt_stack[-1].append(value_75)
                        value_76 = _Cell("_reject")
                        _stmt_stack[-1].append(value_76)
                        value_77 = _Cell(2.0)
                        _stmt_stack[-1].append(value_77)
                        value_78 = local_t2p_l1_135d58562b_5
                        value_79 = _Cell(value_78)
                        _stmt_stack[-1].append(value_79)
                        def value_80(capture0):
                            def invoke(argument1, argument2):
                                return unit_22183e80031a.fn_vendor_loader_src_config_group_ts_t2p_ca_3c112bd86d(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_81 = capture0.get()
                                value_82 = _Cell(value_81)
                                return value_80(value_82)
                            return _Function(unit_22183e80031a.fn_vendor_loader_src_config_group_ts_t2p_ca_3c112bd86d, invoke, clone, state._function_code(unit_22183e80031a.fn_vendor_loader_src_config_group_ts_t2p_ca_3c112bd86d), (state, capture0,))
                        value_83 = _roots.keep(value_80(value_79))
                        value_84 = _Cell(value_83)
                        _stmt_stack[-1].append(value_84)
                        value_85 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSourceFunction_67556____092f9ef093(state, value_76, value_77, value_84)
                        _stmt_stack[-1].append(value_85)
                        value_86 = _Cell(value_85)
                        _stmt_stack[-1].append(value_86)
                        value_87 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsDefineMethod_36088____8416e59a9f(state, value_74, value_75, value_86)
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
                        value_88 = local_t2p_l4_683efe3e44_24
                        value_89 = _Cell(value_88)
                        _stmt_stack[-1].append(value_89)
                        value_90 = _Cell("unlink")
                        _stmt_stack[-1].append(value_90)
                        value_91 = _Cell("unlink")
                        _stmt_stack[-1].append(value_91)
                        value_92 = _Cell(1.0)
                        _stmt_stack[-1].append(value_92)
                        value_93 = local_t2p_l1_135d58562b_5
                        value_94 = _Cell(value_93)
                        _stmt_stack[-1].append(value_94)
                        def value_95(capture0):
                            def invoke(argument1, argument2):
                                return unit_a653669a8ed1.fn_vendor_loader_src_config_group_ts_t2p_ca_b86c818945(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_96 = capture0.get()
                                value_97 = _Cell(value_96)
                                return value_95(value_97)
                            return _Function(unit_a653669a8ed1.fn_vendor_loader_src_config_group_ts_t2p_ca_b86c818945, invoke, clone, state._function_code(unit_a653669a8ed1.fn_vendor_loader_src_config_group_ts_t2p_ca_b86c818945), (state, capture0,))
                        value_98 = _roots.keep(value_95(value_94))
                        value_99 = _Cell(value_98)
                        _stmt_stack[-1].append(value_99)
                        value_100 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSourceFunction_67556____092f9ef093(state, value_91, value_92, value_99)
                        _stmt_stack[-1].append(value_100)
                        value_101 = _Cell(value_100)
                        _stmt_stack[-1].append(value_101)
                        value_102 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsDefineMethod_36088____8416e59a9f(state, value_89, value_90, value_101)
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
                        value_103 = local_t2p_l4_683efe3e44_24
                        value_104 = _Cell(value_103)
                        _stmt_stack[-1].append(value_104)
                        value_105 = _Cell("remove")
                        _stmt_stack[-1].append(value_105)
                        value_106 = _Cell("remove")
                        _stmt_stack[-1].append(value_106)
                        value_107 = _Cell(1.0)
                        _stmt_stack[-1].append(value_107)
                        value_108 = local_t2p_l1_135d58562b_5
                        value_109 = _Cell(value_108)
                        _stmt_stack[-1].append(value_109)
                        def value_110(capture0):
                            def invoke(argument1, argument2):
                                return unit_55be0e491afa.fn_vendor_loader_src_config_group_ts_t2p_ca_00491d5fc3(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_111 = capture0.get()
                                value_112 = _Cell(value_111)
                                return value_110(value_112)
                            return _Function(unit_55be0e491afa.fn_vendor_loader_src_config_group_ts_t2p_ca_00491d5fc3, invoke, clone, state._function_code(unit_55be0e491afa.fn_vendor_loader_src_config_group_ts_t2p_ca_00491d5fc3), (state, capture0,))
                        value_113 = _roots.keep(value_110(value_109))
                        value_114 = _Cell(value_113)
                        _stmt_stack[-1].append(value_114)
                        value_115 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSourceFunction_67556____092f9ef093(state, value_106, value_107, value_114)
                        _stmt_stack[-1].append(value_115)
                        value_116 = _Cell(value_115)
                        _stmt_stack[-1].append(value_116)
                        value_117 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsDefineMethod_36088____8416e59a9f(state, value_104, value_105, value_116)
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
                        value_118 = local_t2p_l4_683efe3e44_24
                        value_119 = _Cell(value_118)
                        _stmt_stack[-1].append(value_119)
                        value_120 = _Cell("update")
                        _stmt_stack[-1].append(value_120)
                        value_121 = _Cell("update")
                        _stmt_stack[-1].append(value_121)
                        value_122 = _Cell(1.0)
                        _stmt_stack[-1].append(value_122)
                        value_123 = local_t2p_l1_135d58562b_5
                        value_124 = _Cell(value_123)
                        _stmt_stack[-1].append(value_124)
                        def value_125(capture0):
                            def invoke(argument1, argument2):
                                return unit_cb71145493b5.fn_vendor_loader_src_config_group_ts_t2p_as_7e904717df(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_126 = capture0.get()
                                value_127 = _Cell(value_126)
                                return value_125(value_127)
                            return _Function(unit_cb71145493b5.fn_vendor_loader_src_config_group_ts_t2p_as_7e904717df, invoke, clone, state._function_code(unit_cb71145493b5.fn_vendor_loader_src_config_group_ts_t2p_as_7e904717df), (state, capture0,))
                        value_128 = _roots.keep(value_125(value_124))
                        value_129 = _Cell(value_128)
                        _stmt_stack[-1].append(value_129)
                        value_130 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsAsyncFunction_71437____738c0ca80b(state, value_121, value_122, value_129)
                        _stmt_stack[-1].append(value_130)
                        value_131 = _Cell(value_130)
                        _stmt_stack[-1].append(value_131)
                        value_132 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsDefineMethod_36088____8416e59a9f(state, value_119, value_120, value_131)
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
                        value_133 = local_t2p_l4_683efe3e44_24
                        value_134 = _Cell(value_133)
                        _stmt_stack[-1].append(value_134)
                        value_135 = _Cell("stop")
                        _stmt_stack[-1].append(value_135)
                        value_136 = _Cell("stop")
                        _stmt_stack[-1].append(value_136)
                        value_137 = _Cell(0.0)
                        _stmt_stack[-1].append(value_137)
                        value_138 = local_t2p_l1_135d58562b_5
                        value_139 = _Cell(value_138)
                        _stmt_stack[-1].append(value_139)
                        def value_140(capture0):
                            def invoke(argument1, argument2):
                                return fn_vendor_loader_src_config_group_ts_t2p_ca_4d66f7a3fc(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_141 = capture0.get()
                                value_142 = _Cell(value_141)
                                return value_140(value_142)
                            return _Function(fn_vendor_loader_src_config_group_ts_t2p_ca_4d66f7a3fc, invoke, clone, state._function_code(fn_vendor_loader_src_config_group_ts_t2p_ca_4d66f7a3fc), (state, capture0,))
                        value_143 = _roots.keep(value_140(value_139))
                        value_144 = _Cell(value_143)
                        _stmt_stack[-1].append(value_144)
                        value_145 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSourceFunction_67556____092f9ef093(state, value_136, value_137, value_144)
                        _stmt_stack[-1].append(value_145)
                        value_146 = _Cell(value_145)
                        _stmt_stack[-1].append(value_146)
                        value_147 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsDefineMethod_36088____8416e59a9f(state, value_134, value_135, value_146)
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
                        value_148 = local_t2p_l1_135d58562b_5
                        value_149 = _Cell(value_148)
                        _stmt_stack[-1].append(value_149)
                        value_150 = local_t2p_l3_4724bf89c3_19
                        value_151 = _Cell(value_150)
                        _stmt_stack[-1].append(value_151)
                        value_152 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_149, value_151)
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
                        value_153 = local_t2p_l3_4724bf89c3_19
                        value_154 = _Cell(value_153)
                        _stmt_stack[-1].append(value_154)
                        value_155 = _Cell("key")
                        _stmt_stack[-1].append(value_155)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_156 = _Cell("Symbol")
                                _stmt_stack[-1].append(value_156)
                                value_157 = _Cell(True)
                                _stmt_stack[-1].append(value_157)
                                value_158 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_156, value_157)
                                _stmt_stack[-1].append(value_158)
                                local_t2p_l5_b0cb50bf84_158 = value_158
                                _roots.scopes[-1].append(local_t2p_l5_b0cb50bf84_158)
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
                                value_160 = local_t2p_l5_b0cb50bf84_158
                                value_161 = _Cell(value_160)
                                _stmt_stack[-1].append(value_161)
                                value_162 = "for"
                                value_163 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_162,))
                                _stmt_stack[-1].append(value_163)
                                value_164 = _Cell(value_163)
                                _stmt_stack[-1].append(value_164)
                                value_165 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_161, value_164)
                                _stmt_stack[-1].append(value_165)
                                local_t2p_l6_67104717c4_165 = value_165
                                _roots.scopes[-1].append(local_t2p_l6_67104717c4_165)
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
                                value_167 = local_t2p_l5_b0cb50bf84_158
                                value_168 = _Cell(value_167)
                                _stmt_stack[-1].append(value_168)
                                value_169 = local_t2p_l6_67104717c4_165
                                value_170 = _Cell(value_169)
                                _stmt_stack[-1].append(value_170)
                                value_171 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_168, value_170)
                                _stmt_stack[-1].append(value_171)
                                local_t2p_l7_cf2c831fd4_171 = value_171
                                _roots.scopes[-1].append(local_t2p_l7_cf2c831fd4_171)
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
                            value_173 = local_t2p_l7_cf2c831fd4_171
                            value_174 = _Cell(value_173)
                            _stmt_stack[-1].append(value_174)
                            value_175 = local_t2p_l5_b0cb50bf84_158
                            value_176 = _Cell(value_175)
                            _stmt_stack[-1].append(value_176)
                            value_177 = local_t2p_l6_67104717c4_165
                            value_178 = _Cell(value_177)
                            _stmt_stack[-1].append(value_178)
                            with _roots.heap.scope_context:
                                try:
                                    value_179 = "cordis.group"
                                    value_180 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_179,))
                                    value_181 = _Cell(value_180)
                                    value_182 = _Vector([value_181], 1)
                                    local_t2p_l8_73d7c64049_182 = _roots.bind(_Cell(value_182))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_184 = _roots.keep(local_t2p_l8_73d7c64049_182)
                                value_185 = value_184
                            value_186 = _Cell(value_185)
                            _stmt_stack[-1].append(value_186)
                            value_187 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_174, value_176, value_178, value_186)
                            _stmt_stack[-1].append(value_187)
                            value_188 = value_187
                        value_189 = _Cell(value_188)
                        _stmt_stack[-1].append(value_189)
                        value_190 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsDefineClassField_35896__e6129cd46f(state, value_154, value_155, value_189)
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
                    value_191 = local_t2p_l3_4724bf89c3_19
                    value_192 = value_191
                value_193 = _Cell(value_192)
                _stmt_stack[-1].append(value_193)
                value_194 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_2, value_193)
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
                value_195 = state.global_vendor_loader_src_config_group_ts_Group__5db8eb8afe.get()
                _stmt_stack[-1].append(value_195)
                value_196 = _Cell(value_195)
                _stmt_stack[-1].append(value_196)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_197 = _Cell("Group")
                        _stmt_stack[-1].append(value_197)
                        value_198 = _Cell(False)
                        _stmt_stack[-1].append(value_198)
                        value_199 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_197, value_198)
                        _stmt_stack[-1].append(value_199)
                        local_t2p_l9_48b1474cb7_199 = value_199
                        _roots.scopes[-1].append(local_t2p_l9_48b1474cb7_199)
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
                        value_201 = state.global_vendor_loader_src_config_group_ts_EntryG_883dcd0bdc.get()
                        _stmt_stack[-1].append(value_201)
                        value_202 = _Cell(value_201)
                        _stmt_stack[-1].append(value_202)
                        value_203 = _Cell("EntryGroup")
                        _stmt_stack[-1].append(value_203)
                        value_204 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_202, value_203)
                        _stmt_stack[-1].append(value_204)
                        local_t2p_l10_bfb1783f2d_204 = value_204
                        _roots.scopes[-1].append(local_t2p_l10_bfb1783f2d_204)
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
                        value_206 = _Cell("Group")
                        _stmt_stack[-1].append(value_206)
                        value_207 = local_t2p_l9_48b1474cb7_199
                        value_208 = _Cell(value_207)
                        _stmt_stack[-1].append(value_208)
                        value_209 = local_t2p_l10_bfb1783f2d_204
                        value_210 = _Cell(value_209)
                        _stmt_stack[-1].append(value_210)
                        def value_211(capture0, capture1):
                            def invoke(argument2, argument3, argument4):
                                return unit_a08a743a62ea.fn_vendor_loader_src_config_group_ts_t2p_co_a48e33af2e(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4))
                            def clone():
                                value_212 = capture0.get()
                                value_213 = _Cell(value_212)
                                value_214 = capture1.get()
                                value_215 = _storage._copy_1aae260824799b(value_214, True)
                                value_216 = _Cell(value_215)
                                return value_211(value_213, value_216)
                            return _Function(unit_a08a743a62ea.fn_vendor_loader_src_config_group_ts_t2p_co_a48e33af2e, invoke, clone, state._function_code(unit_a08a743a62ea.fn_vendor_loader_src_config_group_ts_t2p_co_a48e33af2e), (state, capture0, capture1,))
                        value_217 = _roots.keep(value_211(value_208, value_210))
                        value_218 = _Cell(value_217)
                        _stmt_stack[-1].append(value_218)
                        value_219 = local_t2p_l10_bfb1783f2d_204
                        value_220 = _Cell(value_219)
                        _stmt_stack[-1].append(value_220)
                        value_221 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSourceDerivedClassNew_8_dc9e4d571b(state, value_206, value_218, value_220)
                        _stmt_stack[-1].append(value_221)
                        local_t2p_l11_3de17e38ad_221 = value_221
                        _roots.scopes[-1].append(local_t2p_l11_3de17e38ad_221)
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
                        value_223 = local_t2p_l11_3de17e38ad_221
                        value_224 = _Cell(value_223)
                        _stmt_stack[-1].append(value_224)
                        value_225 = _Cell("prototype")
                        _stmt_stack[-1].append(value_225)
                        value_226 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_224, value_225)
                        _stmt_stack[-1].append(value_226)
                        local_t2p_l12_ce5cecb714_226 = value_226
                        _roots.scopes[-1].append(local_t2p_l12_ce5cecb714_226)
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
                        value_228 = state.global_vendor_loader_src_config_group_ts_EntryG_883dcd0bdc.get()
                        _stmt_stack[-1].append(value_228)
                        value_229 = _Cell(value_228)
                        _stmt_stack[-1].append(value_229)
                        value_230 = _Cell("EntryGroup")
                        _stmt_stack[-1].append(value_230)
                        value_231 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_229, value_230)
                        _stmt_stack[-1].append(value_231)
                        value_232 = _Cell(value_231)
                        _stmt_stack[-1].append(value_232)
                        value_233 = _Cell("key")
                        _stmt_stack[-1].append(value_233)
                        value_234 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_232, value_233)
                        _stmt_stack[-1].append(value_234)
                        value_235 = _Cell(value_234)
                        _stmt_stack[-1].append(value_235)
                        value_236 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsToOwnKey_122280____5a4ffd26f1(state, value_235)
                        _stmt_stack[-1].append(value_236)
                        local_t2p_l13_7c5e0b83ce_236 = value_236
                        _roots.scopes[-1].append(local_t2p_l13_7c5e0b83ce_236)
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
                        value_238 = local_t2p_l13_7c5e0b83ce_236
                        value_239 = _Cell(value_238)
                        _stmt_stack[-1].append(value_239)
                        value_240 = "prototype"
                        value_241 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_240,))
                        _stmt_stack[-1].append(value_241)
                        value_242 = _Cell(value_241)
                        _stmt_stack[-1].append(value_242)
                        value_243 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_239, value_242)
                        if value_243:
                            _stmt_stack.append([])
                            try:
                                value_244 = _Cell("Classes may not have a static property named 'prototype'")
                                _stmt_stack[-1].append(value_244)
                                value_245 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsThrowTypeError_110919___7308f81e29(state, value_244)
                                _stmt_stack[-1].append(value_245)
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
                        else:
                            pass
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
                        value_246 = local_t2p_l12_ce5cecb714_226
                        value_247 = _Cell(value_246)
                        _stmt_stack[-1].append(value_247)
                        value_248 = state.global_vendor_cordis_src_index_ts_t2p_module_re_27b59e2664.get()
                        _stmt_stack[-1].append(value_248)
                        value_249 = _Cell(value_248)
                        _stmt_stack[-1].append(value_249)
                        value_250 = _Cell("Service")
                        _stmt_stack[-1].append(value_250)
                        value_251 = _Cell("Service")
                        _stmt_stack[-1].append(value_251)
                        value_252 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_249, value_250, value_251)
                        _stmt_stack[-1].append(value_252)
                        value_253 = _Cell(value_252)
                        _stmt_stack[-1].append(value_253)
                        value_254 = _Cell("init")
                        _stmt_stack[-1].append(value_254)
                        value_255 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_253, value_254)
                        _stmt_stack[-1].append(value_255)
                        value_256 = _Cell(value_255)
                        _stmt_stack[-1].append(value_256)
                        value_257 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsToOwnKey_122280____5a4ffd26f1(state, value_256)
                        _stmt_stack[-1].append(value_257)
                        value_258 = _Cell(value_257)
                        _stmt_stack[-1].append(value_258)
                        value_259 = _Cell("")
                        _stmt_stack[-1].append(value_259)
                        value_260 = _Cell(0.0)
                        _stmt_stack[-1].append(value_260)
                        value_261 = _Cell("")
                        _stmt_stack[-1].append(value_261)
                        value_262 = local_t2p_l9_48b1474cb7_199
                        value_263 = _Cell(value_262)
                        _stmt_stack[-1].append(value_263)
                        def value_264(capture0):
                            def invoke(argument1, argument2, argument3):
                                return unit_a653669a8ed1.fn_vendor_loader_src_config_group_ts_t2p_ge_eb1f839fa6(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                value_265 = capture0.get()
                                value_266 = _Cell(value_265)
                                return value_264(value_266)
                            return _Function(unit_a653669a8ed1.fn_vendor_loader_src_config_group_ts_t2p_ge_eb1f839fa6, invoke, clone, state._function_code(unit_a653669a8ed1.fn_vendor_loader_src_config_group_ts_t2p_ge_eb1f839fa6), (state, capture0,))
                        value_267 = _roots.keep(value_264(value_263))
                        value_268 = _Cell(value_267)
                        _stmt_stack[-1].append(value_268)
                        value_269 = unit_de5d9bd8d77f.fn_t2p_rt_async_generator_ts_jsAsyncGenerat_37473d4474(state, value_259, value_260, value_261, value_268)
                        _stmt_stack[-1].append(value_269)
                        value_270 = _Cell(value_269)
                        _stmt_stack[-1].append(value_270)
                        value_271 = _Cell("method")
                        _stmt_stack[-1].append(value_271)
                        value_272 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefineComputedClassMeth_f9ecd76d62(state, value_247, value_258, value_270, value_271)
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
                        value_273 = local_t2p_l9_48b1474cb7_199
                        value_274 = _Cell(value_273)
                        _stmt_stack[-1].append(value_274)
                        value_275 = local_t2p_l11_3de17e38ad_221
                        value_276 = _Cell(value_275)
                        _stmt_stack[-1].append(value_276)
                        value_277 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_274, value_276)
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
                        value_278 = local_t2p_l11_3de17e38ad_221
                        value_279 = _Cell(value_278)
                        _stmt_stack[-1].append(value_279)
                        value_280 = _Cell("initial")
                        _stmt_stack[-1].append(value_280)
                        with _roots.heap.scope_context:
                            try:
                                value_281 = _Vector([], 0)
                                local_t2p_l14_1e0578a88a_281 = _roots.bind(_Cell(value_281))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_283 = _roots.keep(local_t2p_l14_1e0578a88a_281)
                            value_284 = value_283
                        value_285 = _Cell(value_284)
                        _stmt_stack[-1].append(value_285)
                        value_286 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArrayNew_63255____9703e4e836(state, value_285)
                        _stmt_stack[-1].append(value_286)
                        value_287 = _Cell(value_286)
                        _stmt_stack[-1].append(value_287)
                        value_288 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsDefineClassField_35896__e6129cd46f(state, value_279, value_280, value_287)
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
                        with _roots.heap.scope_context:
                            try:
                                value_289 = local_t2p_l11_3de17e38ad_221
                                local_t2p_l15_c11a0aeb31_289 = value_289
                                _roots.scopes[-1].append(local_t2p_l15_c11a0aeb31_289)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_291 = local_t2p_l11_3de17e38ad_221
                                value_292 = _Cell(value_291)
                                _stmt_stack[-1].append(value_292)
                                value_293 = local_t2p_l13_7c5e0b83ce_236
                                value_294 = _Cell(value_293)
                                _stmt_stack[-1].append(value_294)
                                value_295 = True
                                value_296 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_295,))
                                _stmt_stack[-1].append(value_296)
                                value_297 = _Cell(value_296)
                                _stmt_stack[-1].append(value_297)
                                value_298 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefineKeyValue_123560___fe1f9e5b95(state, value_292, value_294, value_297)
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
                    value_299 = local_t2p_l11_3de17e38ad_221
                    value_300 = value_299
                value_301 = _Cell(value_300)
                _stmt_stack[-1].append(value_301)
                value_302 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_196, value_301)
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

_linked_fn_vendor_loader_src_config_group_ts_t2p_as_22643734a3 = False
def fn_vendor_loader_src_config_group_ts_t2p_as_22643734a3(state, local_t2p_l28_fa5f01525c_0, local_t2p_l29_4c5d1997b2_1) -> None:
    "Generated function: fn_vendor_loader_src_config_group_ts_t2p_as_22643734a3"
    global _linked_fn_vendor_loader_src_config_group_ts_t2p_as_22643734a3, unit_a08a743a62ea, unit_a28d0c353178, unit_f3e69b8f1871
    if not _linked_fn_vendor_loader_src_config_group_ts_t2p_as_22643734a3:
        from harness._translated.units.vendor.loader.src.config.group_07bf516404.functions import part_7 as unit_a08a743a62ea
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_loader_src_config_group_ts_t2p_as_22643734a3 = True
    with state._heap.frame(state, (local_t2p_l28_fa5f01525c_0, local_t2p_l29_4c5d1997b2_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l29_4c5d1997b2_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l29_4c5d1997b2_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("entry_1118")
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("id")
                _stmt_stack[-1].append(value_10)
                value_11 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_4, value_12)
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
                value_14 = local_t2p_l29_4c5d1997b2_1.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l28_fa5f01525c_0.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                def value_18(capture0):
                    def invoke(argument1):
                        return unit_a08a743a62ea.fn_vendor_loader_src_config_group_ts_t2p_as_2dd71140b3(state, capture0, _Cell(argument1))
                    def clone():
                        value_19 = capture0.get()
                        value_20 = _Cell(value_19)
                        return value_18(value_20)
                    return _Function(unit_a08a743a62ea.fn_vendor_loader_src_config_group_ts_t2p_as_2dd71140b3, invoke, clone, state._function_code(unit_a08a743a62ea.fn_vendor_loader_src_config_group_ts_t2p_as_2dd71140b3), (state, capture0,))
                value_21 = _roots.keep(value_18(value_17))
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_15, value_22)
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

_linked_fn_vendor_loader_src_config_group_ts_t2p_as_c915c2cc24 = False
def fn_vendor_loader_src_config_group_ts_t2p_as_c915c2cc24(state, local_t2p_l52_4223434bf1_0, local_t2p_l53_5fc9cb59f5_1) -> None:
    "Generated function: fn_vendor_loader_src_config_group_ts_t2p_as_c915c2cc24"
    global _linked_fn_vendor_loader_src_config_group_ts_t2p_as_c915c2cc24, unit_8996efbea591, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_group_ts_t2p_as_c915c2cc24:
        from harness._translated.units.vendor.loader.src.config.group_07bf516404.functions import part_0 as unit_8996efbea591
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_group_ts_t2p_as_c915c2cc24 = True
    with state._heap.frame(state, (local_t2p_l52_4223434bf1_0, local_t2p_l53_5fc9cb59f5_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l53_5fc9cb59f5_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("id_1075")
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l53_5fc9cb59f5_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_4, value_5, value_9)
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
                value_11 = local_t2p_l53_5fc9cb59f5_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l52_4223434bf1_0.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15(capture0):
                    def invoke(argument1):
                        return unit_8996efbea591.fn_vendor_loader_src_config_group_ts_t2p_as_08da5fdebf(state, capture0, _Cell(argument1))
                    def clone():
                        value_16 = capture0.get()
                        value_17 = _Cell(value_16)
                        return value_15(value_17)
                    return _Function(unit_8996efbea591.fn_vendor_loader_src_config_group_ts_t2p_as_08da5fdebf, invoke, clone, state._function_code(unit_8996efbea591.fn_vendor_loader_src_config_group_ts_t2p_as_08da5fdebf), (state, capture0,))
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

_linked_fn_vendor_loader_src_config_group_ts_t2p_me_f5af08fbae = False
def fn_vendor_loader_src_config_group_ts_t2p_me_f5af08fbae(state, local_t2p_l160_dba3228c45_0, local_t2p_l161_56399994a4_1, local_t2p_l162_8080691cd2_2):
    "Generated function: fn_vendor_loader_src_config_group_ts_t2p_me_f5af08fbae"
    global _linked_fn_vendor_loader_src_config_group_ts_t2p_me_f5af08fbae, unit_3d0c4d3b503e, unit_73e301235121, unit_a28d0c353178, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_config_group_ts_t2p_me_f5af08fbae:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_config_group_ts_t2p_me_f5af08fbae = True
    with state._heap.frame(state, (local_t2p_l160_dba3228c45_0, local_t2p_l161_56399994a4_1, local_t2p_l162_8080691cd2_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = _Cell("config")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(False)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l163_2b47db7f96_6 = value_6
                _roots.scopes[-1].append(local_t2p_l163_2b47db7f96_6)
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
                value_8 = _Cell("index")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(False)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l164_eedf7b2887_10 = value_10
                _roots.scopes[-1].append(local_t2p_l164_eedf7b2887_10)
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
                value_12 = local_t2p_l163_2b47db7f96_6
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l161_56399994a4_1.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell("data")
                _stmt_stack[-1].append(value_16)
                value_17 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_13, value_18)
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
                value_20 = local_t2p_l164_eedf7b2887_10
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_22 = local_t2p_l163_2b47db7f96_6
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_23)
                        _stmt_stack[-1].append(value_24)
                        local_t2p_l165_e9f40e69ab_24 = value_24
                        _roots.scopes[-1].append(local_t2p_l165_e9f40e69ab_24)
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
                        value_26 = local_t2p_l165_e9f40e69ab_24
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = "indexOf"
                        value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_28,))
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_27, value_30)
                        _stmt_stack[-1].append(value_31)
                        local_t2p_l166_17780fbaaa_31 = value_31
                        _roots.scopes[-1].append(local_t2p_l166_17780fbaaa_31)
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
                        value_33 = local_t2p_l165_e9f40e69ab_24
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = local_t2p_l166_17780fbaaa_31
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_34, value_36)
                        _stmt_stack[-1].append(value_37)
                        local_t2p_l167_539316a31d_37 = value_37
                        _roots.scopes[-1].append(local_t2p_l167_539316a31d_37)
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
                    value_39 = local_t2p_l167_539316a31d_37
                    value_40 = _Cell(value_39)
                    _stmt_stack[-1].append(value_40)
                    value_41 = local_t2p_l165_e9f40e69ab_24
                    value_42 = _Cell(value_41)
                    _stmt_stack[-1].append(value_42)
                    value_43 = local_t2p_l166_17780fbaaa_31
                    value_44 = _Cell(value_43)
                    _stmt_stack[-1].append(value_44)
                    with _roots.heap.scope_context:
                        try:
                            value_45 = local_t2p_l162_8080691cd2_2.get()
                            value_46 = _Cell(value_45)
                            value_47 = _Vector([value_46], 1)
                            local_t2p_l168_b0cb593167_47 = _roots.bind(_Cell(value_47))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_49 = _roots.keep(local_t2p_l168_b0cb593167_47)
                        value_50 = value_49
                    value_51 = _Cell(value_50)
                    _stmt_stack[-1].append(value_51)
                    value_52 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_40, value_42, value_44, value_51)
                    _stmt_stack[-1].append(value_52)
                    value_53 = value_52
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_21, value_54)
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
                value_56 = local_t2p_l164_eedf7b2887_10
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = 0.0
                value_61 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_60,))
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell("Ge")
                _stmt_stack[-1].append(value_63)
                value_64 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsRelational_357403____dadea94a1a(state, value_59, value_62, value_63)
                value_65 = value_64
                value_66 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_65,))
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_67)
                if value_68:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_69 = local_t2p_l163_2b47db7f96_6
                                value_70 = _Cell(value_69)
                                _stmt_stack[-1].append(value_70)
                                value_71 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_70)
                                _stmt_stack[-1].append(value_71)
                                local_t2p_l169_cfb1510321_71 = value_71
                                _roots.scopes[-1].append(local_t2p_l169_cfb1510321_71)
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
                                value_73 = local_t2p_l169_cfb1510321_71
                                value_74 = _Cell(value_73)
                                _stmt_stack[-1].append(value_74)
                                value_75 = "splice"
                                value_76 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_75,))
                                _stmt_stack[-1].append(value_76)
                                value_77 = _Cell(value_76)
                                _stmt_stack[-1].append(value_77)
                                value_78 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_74, value_77)
                                _stmt_stack[-1].append(value_78)
                                local_t2p_l170_ee05324780_78 = value_78
                                _roots.scopes[-1].append(local_t2p_l170_ee05324780_78)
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
                                value_80 = local_t2p_l169_cfb1510321_71
                                value_81 = _Cell(value_80)
                                _stmt_stack[-1].append(value_81)
                                value_82 = local_t2p_l170_ee05324780_78
                                value_83 = _Cell(value_82)
                                _stmt_stack[-1].append(value_83)
                                value_84 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_81, value_83)
                                _stmt_stack[-1].append(value_84)
                                local_t2p_l171_a234491217_84 = value_84
                                _roots.scopes[-1].append(local_t2p_l171_a234491217_84)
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
                            value_86 = local_t2p_l171_a234491217_84
                            value_87 = _Cell(value_86)
                            _stmt_stack[-1].append(value_87)
                            value_88 = local_t2p_l169_cfb1510321_71
                            value_89 = _Cell(value_88)
                            _stmt_stack[-1].append(value_89)
                            value_90 = local_t2p_l170_ee05324780_78
                            value_91 = _Cell(value_90)
                            _stmt_stack[-1].append(value_91)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_92 = local_t2p_l164_eedf7b2887_10
                                    value_93 = _Cell(value_92)
                                    _stmt_stack[-1].append(value_93)
                                    value_94 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_93)
                                    _stmt_stack[-1].append(value_94)
                                    value_95 = _Cell(value_94)
                                    _stmt_stack[-1].append(value_95)
                                    value_96 = 1.0
                                    value_97 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_96,))
                                    _stmt_stack[-1].append(value_97)
                                    value_98 = _Cell(value_97)
                                    _stmt_stack[-1].append(value_98)
                                    value_99 = _roots.keep(_Vector([value_95, value_98], 2))
                                    local_t2p_l172_329f1406cf_99 = _roots.bind(_Cell(value_99))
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
                                value_101 = _roots.keep(local_t2p_l172_329f1406cf_99)
                                value_102 = value_101
                            value_103 = _Cell(value_102)
                            _stmt_stack[-1].append(value_103)
                            value_104 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_87, value_89, value_91, value_103)
                            _stmt_stack[-1].append(value_104)
                            value_105 = value_104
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
                else:
                    pass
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
                value_106 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_106)
                return value_106
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_loader_src_config_group_ts_t2p_as_efaffbfe2e = False
def fn_vendor_loader_src_config_group_ts_t2p_as_efaffbfe2e(state, local_t2p_l359_4d42653e51_0, local_t2p_l360_0fb3d2e78f_1) -> None:
    "Generated function: fn_vendor_loader_src_config_group_ts_t2p_as_efaffbfe2e"
    global _linked_fn_vendor_loader_src_config_group_ts_t2p_as_efaffbfe2e, unit_048cfe28cd6a, unit_a28d0c353178, unit_f3e69b8f1871
    if not _linked_fn_vendor_loader_src_config_group_ts_t2p_as_efaffbfe2e:
        from harness._translated.units.vendor.loader.src.config.group_07bf516404.functions import part_8 as unit_048cfe28cd6a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_loader_src_config_group_ts_t2p_as_efaffbfe2e = True
    with state._heap.frame(state, (local_t2p_l359_4d42653e51_0, local_t2p_l360_0fb3d2e78f_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l360_0fb3d2e78f_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l360_0fb3d2e78f_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("data")
                _stmt_stack[-1].append(value_9)
                value_10 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_4, value_11)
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
                value_13 = local_t2p_l360_0fb3d2e78f_1.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l359_4d42653e51_0.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                def value_17(capture0):
                    def invoke(argument1):
                        return unit_048cfe28cd6a.fn_vendor_loader_src_config_group_ts_t2p_as_ed7543cf2d(state, capture0, _Cell(argument1))
                    def clone():
                        value_18 = capture0.get()
                        value_19 = _Cell(value_18)
                        return value_17(value_19)
                    return _Function(unit_048cfe28cd6a.fn_vendor_loader_src_config_group_ts_t2p_as_ed7543cf2d, invoke, clone, state._function_code(unit_048cfe28cd6a.fn_vendor_loader_src_config_group_ts_t2p_as_ed7543cf2d), (state, capture0,))
                value_20 = _roots.keep(value_17(value_16))
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_14, value_21)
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

_linked_fn_vendor_loader_src_config_group_ts_t2p_ca_4d66f7a3fc = False
def fn_vendor_loader_src_config_group_ts_t2p_ca_4d66f7a3fc(state, local_t2p_l383_c3ad26a57c_0, local_t2p_l384_0b8bfe78f7_1, local_t2p_l385_56d5c46ce1_2):
    "Generated function: fn_vendor_loader_src_config_group_ts_t2p_ca_4d66f7a3fc"
    global _linked_fn_vendor_loader_src_config_group_ts_t2p_ca_4d66f7a3fc, unit_a08a743a62ea
    if not _linked_fn_vendor_loader_src_config_group_ts_t2p_ca_4d66f7a3fc:
        from harness._translated.units.vendor.loader.src.config.group_07bf516404.functions import part_7 as unit_a08a743a62ea
        _linked_fn_vendor_loader_src_config_group_ts_t2p_ca_4d66f7a3fc = True
    with state._heap.frame(state, (local_t2p_l383_c3ad26a57c_0, local_t2p_l384_0b8bfe78f7_1, local_t2p_l385_56d5c46ce1_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l383_c3ad26a57c_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l384_0b8bfe78f7_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a08a743a62ea.fn_vendor_loader_src_config_group_ts_t2p_me_d32d9b7693(state, value_5, value_7)
                _stmt_stack[-1].append(value_8)
                _roots.operands[0].append(value_8)
                return value_8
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

_linked_fn_vendor_loader_src_config_group_ts_t2p_co_088ff6876b = False
def fn_vendor_loader_src_config_group_ts_t2p_co_088ff6876b(state, local_t2p_l396_9ca710b6bd_0, local_t2p_l397_42544d1d8d_1, local_t2p_l398_6356d2a8f4_2, local_t2p_l399_3667e9a70a_3):
    "Generated function: fn_vendor_loader_src_config_group_ts_t2p_co_088ff6876b"
    global _linked_fn_vendor_loader_src_config_group_ts_t2p_co_088ff6876b, unit_8996efbea591, unit_8bbb157562b1
    if not _linked_fn_vendor_loader_src_config_group_ts_t2p_co_088ff6876b:
        from harness._translated.units.vendor.loader.src.config.group_07bf516404.functions import part_0 as unit_8996efbea591
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_vendor_loader_src_config_group_ts_t2p_co_088ff6876b = True
    with state._heap.frame(state, (local_t2p_l396_9ca710b6bd_0, local_t2p_l397_42544d1d8d_1, local_t2p_l398_6356d2a8f4_2, local_t2p_l399_3667e9a70a_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l396_9ca710b6bd_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l397_42544d1d8d_1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l398_6356d2a8f4_2.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(0.0)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l398_6356d2a8f4_2.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(1.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l399_3667e9a70a_3.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_8996efbea591.fn_vendor_loader_src_config_group_ts_t2p_ct_092d3004af(state, value_6, value_8, value_13, value_18, value_20)
                _stmt_stack[-1].append(value_21)
                _roots.operands[0].append(value_21)
                return value_21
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

_linked_fn_vendor_loader_src_config_group_ts_EntryG_65048b2380 = False
def fn_vendor_loader_src_config_group_ts_EntryG_65048b2380(state):
    "Generated function: fn_vendor_loader_src_config_group_ts_EntryG_65048b2380"
    global _linked_fn_vendor_loader_src_config_group_ts_EntryG_65048b2380, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_config_group_ts_EntryG_65048b2380:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_config_group_ts_EntryG_65048b2380 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("EntryGroup")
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
