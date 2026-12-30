# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_packages_client_ui_primitives_src_client_85d5c6e8ab = False
def fn_packages_client_ui_primitives_src_client_85d5c6e8ab(state, local_t2p_l32464_262f20a9e4_0, local_t2p_l32465_d5f139dbf2_1, local_t2p_l32466_5c425783ac_2, local_t2p_l32467_8e92835011_3, local_t2p_l32468_f92a2a19fb_4, local_t2p_l32469_7ee5b3e29b_5):
    "Generated function: fn_packages_client_ui_primitives_src_client_85d5c6e8ab"
    global _linked_fn_packages_client_ui_primitives_src_client_85d5c6e8ab, unit_232313f05355, unit_54c15ed27d95, unit_5f1acd6a945c, unit_73e301235121, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f27a6b9cd6f7
    if not _linked_fn_packages_client_ui_primitives_src_client_85d5c6e8ab:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_react.units import jsx_runtime_f863ed3915 as unit_54c15ed27d95
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_packages_client_ui_primitives_src_client_85d5c6e8ab = True
    with state._heap.frame(state, (local_t2p_l32464_262f20a9e4_0, local_t2p_l32465_d5f139dbf2_1, local_t2p_l32466_5c425783ac_2, local_t2p_l32467_8e92835011_3, local_t2p_l32468_f92a2a19fb_4, local_t2p_l32469_7ee5b3e29b_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l32469_7ee5b3e29b_5.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_73e301235121.fn_t2p_rt_core_ts_jsDestructurable_400083___7dbb4cf19b(state, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l32470_be5dcf45d3_10 = value_10
                _roots.scopes[-1].append(local_t2p_l32470_be5dcf45d3_10)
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
                    _stmt_stack.append([])
                    try:
                        value_12 = local_t2p_l32470_be5dcf45d3_10
                        value_13 = _storage._copy_722c8d56560652(value_12, False)
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell("compact")
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_14, value_15)
                        _stmt_stack[-1].append(value_16)
                        local_t2p_l32471_ca021c40cb_16 = value_16
                        _roots.scopes[-1].append(local_t2p_l32471_ca021c40cb_16)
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
                    value_18 = local_t2p_l32471_ca021c40cb_16
                    value_19 = _storage._copy_722c8d56560652(value_18, False)
                    _stmt_stack[-1].append(value_19)
                    value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_20)
                    value_21 = _storage._equal_722c8d56560652(value_19, value_20)
                    if value_21:
                        value_23 = False
                        value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_23,))
                        _stmt_stack[-1].append(value_24)
                        value_22 = value_24
                    else:
                        value_25 = local_t2p_l32471_ca021c40cb_16
                        value_26 = _storage._copy_722c8d56560652(value_25, False)
                        _stmt_stack[-1].append(value_26)
                        value_22 = value_26
                    value_27 = _roots.keep(value_22)
                local_t2p_l32472_7693bb94f4_27 = value_27
                _roots.scopes[-1].append(local_t2p_l32472_7693bb94f4_27)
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
                value_29 = local_t2p_l32470_be5dcf45d3_10
                value_30 = _storage._copy_722c8d56560652(value_29, False)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                with _roots.heap.scope_context:
                    try:
                        value_32 = "compact"
                        value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_32,))
                        value_34 = _Cell(value_33)
                        value_35 = _Vector([value_34], 1)
                        local_t2p_l32473_06240af659_35 = _roots.bind(_Cell(value_35))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_37 = _roots.keep(local_t2p_l32473_06240af659_35)
                    value_38 = value_37
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsObjectRest_403809____235554c5cf(state, value_31, value_39)
                _stmt_stack[-1].append(value_40)
                local_t2p_l32474_d9633b3480_40 = value_40
                _roots.scopes[-1].append(local_t2p_l32474_d9633b3480_40)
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
                value_42 = local_t2p_l32472_7693bb94f4_27
                value_43 = _storage._copy_722c8d56560652(value_42, False)
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_44)
                if value_45:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_47 = state.global____npm_cache_packages_40d85676dee7ae0556_0b488082c3.get()
                            _stmt_stack[-1].append(value_47)
                            value_48 = _Cell(value_47)
                            _stmt_stack[-1].append(value_48)
                            value_49 = _Cell("__moduleExports")
                            _stmt_stack[-1].append(value_49)
                            value_50 = _Cell("__moduleExports")
                            _stmt_stack[-1].append(value_50)
                            value_51 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_48, value_49, value_50)
                            _stmt_stack[-1].append(value_51)
                            local_t2p_l32475_4528996975_51 = value_51
                            _roots.scopes[-1].append(local_t2p_l32475_4528996975_51)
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
                            value_53 = state.global____npm_cache_packages_40d85676dee7ae0556_0b488082c3.get()
                            _stmt_stack[-1].append(value_53)
                            value_54 = _Cell(value_53)
                            _stmt_stack[-1].append(value_54)
                            value_55 = _Cell("jsx")
                            _stmt_stack[-1].append(value_55)
                            value_56 = _Cell("react/jsx-runtime")
                            _stmt_stack[-1].append(value_56)
                            value_57 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_54, value_55, value_56)
                            _stmt_stack[-1].append(value_57)
                            local_t2p_l32476_cf926f0723_57 = value_57
                            _roots.scopes[-1].append(local_t2p_l32476_cf926f0723_57)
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
                            value_59 = local_t2p_l32465_d5f139dbf2_1.get()
                            _stmt_stack[-1].append(value_59)
                            value_60 = _Cell(value_59)
                            _stmt_stack[-1].append(value_60)
                            value_61 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_60)
                            _stmt_stack[-1].append(value_61)
                            local_t2p_l32477_1c60a6d7c1_61 = value_61
                            _roots.scopes[-1].append(local_t2p_l32477_1c60a6d7c1_61)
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
                            value_63 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                            _stmt_stack[-1].append(value_63)
                            local_t2p_l32478_42d5230b80_63 = value_63
                            _roots.scopes[-1].append(local_t2p_l32478_42d5230b80_63)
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
                            value_65 = local_t2p_l32478_42d5230b80_63
                            value_66 = _storage._copy_722c8d56560652(value_65, False)
                            _stmt_stack[-1].append(value_66)
                            value_67 = _Cell(value_66)
                            _stmt_stack[-1].append(value_67)
                            value_68 = local_t2p_l32474_d9633b3480_40
                            value_69 = _storage._copy_722c8d56560652(value_68, False)
                            _stmt_stack[-1].append(value_69)
                            value_70 = _Cell(value_69)
                            _stmt_stack[-1].append(value_70)
                            value_71 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367(state, value_67, value_70)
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
                            value_72 = _Vector([], 0)
                            local_t2p_l32479_a460caaab4_72 = value_72
                            _roots.scopes[-1].append(local_t2p_l32479_a460caaab4_72)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_74 = local_t2p_l32476_cf926f0723_57
                        value_75 = _storage._copy_722c8d56560652(value_74, False)
                        _stmt_stack[-1].append(value_75)
                        value_76 = _Cell(value_75)
                        _stmt_stack[-1].append(value_76)
                        value_77 = local_t2p_l32475_4528996975_51
                        value_78 = _storage._copy_722c8d56560652(value_77, False)
                        _stmt_stack[-1].append(value_78)
                        value_79 = _Cell(value_78)
                        _stmt_stack[-1].append(value_79)
                        with _roots.heap.scope_context:
                            try:
                                value_80 = local_t2p_l32477_1c60a6d7c1_61
                                value_81 = _storage._copy_722c8d56560652(value_80, False)
                                value_82 = _Cell(value_81)
                                value_83 = local_t2p_l32478_42d5230b80_63
                                value_84 = _storage._copy_722c8d56560652(value_83, False)
                                value_85 = _Cell(value_84)
                                value_86 = _Vector([value_82, value_85], 2)
                                local_t2p_l32480_f480a505f8_86 = _roots.bind(_Cell(value_86))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_88 = _roots.keep(local_t2p_l32480_f480a505f8_86)
                            value_89 = value_88
                        value_90 = _Cell(value_89)
                        _stmt_stack[-1].append(value_90)
                        value_91 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_76, value_79, value_90)
                        _stmt_stack[-1].append(value_91)
                        value_92 = value_91
                    value_46 = value_92
                else:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_93 = state.global____npm_cache_packages_40d85676dee7ae0556_0b488082c3.get()
                            _stmt_stack[-1].append(value_93)
                            value_94 = _Cell(value_93)
                            _stmt_stack[-1].append(value_94)
                            value_95 = _Cell("__moduleExports")
                            _stmt_stack[-1].append(value_95)
                            value_96 = _Cell("__moduleExports")
                            _stmt_stack[-1].append(value_96)
                            value_97 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_94, value_95, value_96)
                            _stmt_stack[-1].append(value_97)
                            local_t2p_l32481_71c676487f_97 = value_97
                            _roots.scopes[-1].append(local_t2p_l32481_71c676487f_97)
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
                            value_99 = state.global____npm_cache_packages_40d85676dee7ae0556_0b488082c3.get()
                            _stmt_stack[-1].append(value_99)
                            value_100 = _Cell(value_99)
                            _stmt_stack[-1].append(value_100)
                            value_101 = _Cell("jsx")
                            _stmt_stack[-1].append(value_101)
                            value_102 = _Cell("react/jsx-runtime")
                            _stmt_stack[-1].append(value_102)
                            value_103 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_100, value_101, value_102)
                            _stmt_stack[-1].append(value_103)
                            local_t2p_l32482_74199b531d_103 = value_103
                            _roots.scopes[-1].append(local_t2p_l32482_74199b531d_103)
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
                            value_105 = local_t2p_l32464_262f20a9e4_0.get()
                            _stmt_stack[-1].append(value_105)
                            value_106 = _Cell(value_105)
                            _stmt_stack[-1].append(value_106)
                            value_107 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_106)
                            _stmt_stack[-1].append(value_107)
                            local_t2p_l32483_a4254cf4ce_107 = value_107
                            _roots.scopes[-1].append(local_t2p_l32483_a4254cf4ce_107)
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
                            value_109 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                            _stmt_stack[-1].append(value_109)
                            local_t2p_l32484_bc99961866_109 = value_109
                            _roots.scopes[-1].append(local_t2p_l32484_bc99961866_109)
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
                            value_111 = local_t2p_l32484_bc99961866_109
                            value_112 = _storage._copy_722c8d56560652(value_111, False)
                            _stmt_stack[-1].append(value_112)
                            value_113 = _Cell(value_112)
                            _stmt_stack[-1].append(value_113)
                            value_114 = local_t2p_l32474_d9633b3480_40
                            value_115 = _storage._copy_722c8d56560652(value_114, False)
                            _stmt_stack[-1].append(value_115)
                            value_116 = _Cell(value_115)
                            _stmt_stack[-1].append(value_116)
                            value_117 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367(state, value_113, value_116)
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
                            value_118 = _Vector([], 0)
                            local_t2p_l32485_c717f3769e_118 = value_118
                            _roots.scopes[-1].append(local_t2p_l32485_c717f3769e_118)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_120 = local_t2p_l32482_74199b531d_103
                        value_121 = _storage._copy_722c8d56560652(value_120, False)
                        _stmt_stack[-1].append(value_121)
                        value_122 = _Cell(value_121)
                        _stmt_stack[-1].append(value_122)
                        value_123 = local_t2p_l32481_71c676487f_97
                        value_124 = _storage._copy_722c8d56560652(value_123, False)
                        _stmt_stack[-1].append(value_124)
                        value_125 = _Cell(value_124)
                        _stmt_stack[-1].append(value_125)
                        with _roots.heap.scope_context:
                            try:
                                value_126 = local_t2p_l32483_a4254cf4ce_107
                                value_127 = _storage._copy_722c8d56560652(value_126, False)
                                value_128 = _Cell(value_127)
                                value_129 = local_t2p_l32484_bc99961866_109
                                value_130 = _storage._copy_722c8d56560652(value_129, False)
                                value_131 = _Cell(value_130)
                                value_132 = _Vector([value_128, value_131], 2)
                                local_t2p_l32486_4af5de086c_132 = _roots.bind(_Cell(value_132))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_134 = _roots.keep(local_t2p_l32486_4af5de086c_132)
                            value_135 = value_134
                        value_136 = _Cell(value_135)
                        _stmt_stack[-1].append(value_136)
                        value_137 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_122, value_125, value_136)
                        _stmt_stack[-1].append(value_137)
                        value_138 = value_137
                    value_46 = value_138
                _roots.operands[0].append(value_46)
                return value_46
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

_linked_fn_packages_client_ui_primitives_src_client_14b2c59b0a = False
def fn_packages_client_ui_primitives_src_client_14b2c59b0a(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_14b2c59b0a"
    global _linked_fn_packages_client_ui_primitives_src_client_14b2c59b0a, unit_febf7ea6de20
    if not _linked_fn_packages_client_ui_primitives_src_client_14b2c59b0a:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons import index_6819f4bf6b as unit_febf7ea6de20
        _linked_fn_packages_client_ui_primitives_src_client_14b2c59b0a = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_client_3b9b648ad2.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_client_a08244cb9d = False
def fn_packages_client_ui_primitives_src_client_a08244cb9d(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_a08244cb9d"
    global _linked_fn_packages_client_ui_primitives_src_client_a08244cb9d, unit_febf7ea6de20
    if not _linked_fn_packages_client_ui_primitives_src_client_a08244cb9d:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons import index_6819f4bf6b as unit_febf7ea6de20
        _linked_fn_packages_client_ui_primitives_src_client_a08244cb9d = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_client_730c47095d.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_client_c8485f9a24 = False
def fn_packages_client_ui_primitives_src_client_c8485f9a24(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_c8485f9a24"
    global _linked_fn_packages_client_ui_primitives_src_client_c8485f9a24, unit_febf7ea6de20
    if not _linked_fn_packages_client_ui_primitives_src_client_c8485f9a24:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons import index_6819f4bf6b as unit_febf7ea6de20
        _linked_fn_packages_client_ui_primitives_src_client_c8485f9a24 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_client_1b4b3d4b08.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_client_56604b848e = False
def fn_packages_client_ui_primitives_src_client_56604b848e(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_56604b848e"
    global _linked_fn_packages_client_ui_primitives_src_client_56604b848e, unit_febf7ea6de20
    if not _linked_fn_packages_client_ui_primitives_src_client_56604b848e:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons import index_6819f4bf6b as unit_febf7ea6de20
        _linked_fn_packages_client_ui_primitives_src_client_56604b848e = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_client_163011cbbb.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_client_88e42d2aa6 = False
def fn_packages_client_ui_primitives_src_client_88e42d2aa6(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_88e42d2aa6"
    global _linked_fn_packages_client_ui_primitives_src_client_88e42d2aa6, unit_febf7ea6de20
    if not _linked_fn_packages_client_ui_primitives_src_client_88e42d2aa6:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons import index_6819f4bf6b as unit_febf7ea6de20
        _linked_fn_packages_client_ui_primitives_src_client_88e42d2aa6 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_client_333da71207.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_client_94659f9e01 = False
def fn_packages_client_ui_primitives_src_client_94659f9e01(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_94659f9e01"
    global _linked_fn_packages_client_ui_primitives_src_client_94659f9e01, unit_febf7ea6de20
    if not _linked_fn_packages_client_ui_primitives_src_client_94659f9e01:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons import index_6819f4bf6b as unit_febf7ea6de20
        _linked_fn_packages_client_ui_primitives_src_client_94659f9e01 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_client_d4214a0658.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_client_164047d210 = False
def fn_packages_client_ui_primitives_src_client_164047d210(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_164047d210"
    global _linked_fn_packages_client_ui_primitives_src_client_164047d210, unit_febf7ea6de20
    if not _linked_fn_packages_client_ui_primitives_src_client_164047d210:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons import index_6819f4bf6b as unit_febf7ea6de20
        _linked_fn_packages_client_ui_primitives_src_client_164047d210 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_client_a7c753f1a6.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_client_6b42644224 = False
def fn_packages_client_ui_primitives_src_client_6b42644224(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_6b42644224"
    global _linked_fn_packages_client_ui_primitives_src_client_6b42644224, unit_febf7ea6de20
    if not _linked_fn_packages_client_ui_primitives_src_client_6b42644224:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons import index_6819f4bf6b as unit_febf7ea6de20
        _linked_fn_packages_client_ui_primitives_src_client_6b42644224 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_client_d833d2897c.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_client_e05c4163ad = False
def fn_packages_client_ui_primitives_src_client_e05c4163ad(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_e05c4163ad"
    global _linked_fn_packages_client_ui_primitives_src_client_e05c4163ad, unit_febf7ea6de20
    if not _linked_fn_packages_client_ui_primitives_src_client_e05c4163ad:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons import index_6819f4bf6b as unit_febf7ea6de20
        _linked_fn_packages_client_ui_primitives_src_client_e05c4163ad = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_client_c9f64f6fe7.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_client_50d72d995a = False
def fn_packages_client_ui_primitives_src_client_50d72d995a(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_50d72d995a"
    global _linked_fn_packages_client_ui_primitives_src_client_50d72d995a, unit_febf7ea6de20
    if not _linked_fn_packages_client_ui_primitives_src_client_50d72d995a:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons import index_6819f4bf6b as unit_febf7ea6de20
        _linked_fn_packages_client_ui_primitives_src_client_50d72d995a = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_client_bd89b172e7.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_client_1f8e517391 = False
def fn_packages_client_ui_primitives_src_client_1f8e517391(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_1f8e517391"
    global _linked_fn_packages_client_ui_primitives_src_client_1f8e517391, unit_febf7ea6de20
    if not _linked_fn_packages_client_ui_primitives_src_client_1f8e517391:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons import index_6819f4bf6b as unit_febf7ea6de20
        _linked_fn_packages_client_ui_primitives_src_client_1f8e517391 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_client_078f30155a.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_client_099627bd34 = False
def fn_packages_client_ui_primitives_src_client_099627bd34(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_099627bd34"
    global _linked_fn_packages_client_ui_primitives_src_client_099627bd34, unit_febf7ea6de20
    if not _linked_fn_packages_client_ui_primitives_src_client_099627bd34:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons import index_6819f4bf6b as unit_febf7ea6de20
        _linked_fn_packages_client_ui_primitives_src_client_099627bd34 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_client_5fbd74dae1.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_client_c4c7ad583f = False
def fn_packages_client_ui_primitives_src_client_c4c7ad583f(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_c4c7ad583f"
    global _linked_fn_packages_client_ui_primitives_src_client_c4c7ad583f, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_c4c7ad583f:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_c4c7ad583f = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("IconEyeOutlineRegular")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(False)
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

_linked_fn_packages_client_ui_primitives_src_client_2574b5b606 = False
def fn_packages_client_ui_primitives_src_client_2574b5b606(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_2574b5b606"
    global _linked_fn_packages_client_ui_primitives_src_client_2574b5b606, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_2574b5b606:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_2574b5b606 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("IconGlobeOutlineRegular")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(False)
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

_linked_fn_packages_client_ui_primitives_src_client_1c4df31802 = False
def fn_packages_client_ui_primitives_src_client_1c4df31802(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_1c4df31802"
    global _linked_fn_packages_client_ui_primitives_src_client_1c4df31802, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_1c4df31802:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_1c4df31802 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("IconCloseFillMedium")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(False)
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

_linked_fn_packages_client_ui_primitives_src_client_64fa8037a6 = False
def fn_packages_client_ui_primitives_src_client_64fa8037a6(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_64fa8037a6"
    global _linked_fn_packages_client_ui_primitives_src_client_64fa8037a6, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_64fa8037a6:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_64fa8037a6 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("IconEditOutlineRegular")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(False)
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

_linked_fn_packages_client_ui_primitives_src_client_b7d941794f = False
def fn_packages_client_ui_primitives_src_client_b7d941794f(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_b7d941794f"
    global _linked_fn_packages_client_ui_primitives_src_client_b7d941794f, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_b7d941794f:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_b7d941794f = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("IconEditOutlineMedium")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(False)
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

_linked_fn_packages_client_ui_primitives_src_client_1539d86da9 = False
def fn_packages_client_ui_primitives_src_client_1539d86da9(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_1539d86da9"
    global _linked_fn_packages_client_ui_primitives_src_client_1539d86da9, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_1539d86da9:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_1539d86da9 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("IconThinkOutlineMedium")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(False)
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

_linked_fn_packages_client_ui_primitives_src_client_8908a442d5 = False
def fn_packages_client_ui_primitives_src_client_8908a442d5(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_8908a442d5"
    global _linked_fn_packages_client_ui_primitives_src_client_8908a442d5, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_8908a442d5:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_8908a442d5 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("IconBrowseOutlineRegular")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(False)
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

_linked_fn_packages_client_ui_primitives_src_client_255dbd32f7 = False
def fn_packages_client_ui_primitives_src_client_255dbd32f7(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_255dbd32f7"
    global _linked_fn_packages_client_ui_primitives_src_client_255dbd32f7, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_255dbd32f7:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_255dbd32f7 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("IconEnhanceOutlineMedium")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(False)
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

_linked_fn_packages_client_ui_primitives_src_client_d9a1102b39 = False
def fn_packages_client_ui_primitives_src_client_d9a1102b39(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_d9a1102b39"
    global _linked_fn_packages_client_ui_primitives_src_client_d9a1102b39, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_d9a1102b39:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_d9a1102b39 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("IconUserOutlineMedium")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(False)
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

_linked_fn_packages_client_ui_primitives_src_client_00d95ef196 = False
def fn_packages_client_ui_primitives_src_client_00d95ef196(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_00d95ef196"
    global _linked_fn_packages_client_ui_primitives_src_client_00d95ef196, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_00d95ef196:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_00d95ef196 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("IconFolderCloseRegular")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(False)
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

_linked_fn_packages_client_ui_primitives_src_client_21e9e2ede9 = False
def fn_packages_client_ui_primitives_src_client_21e9e2ede9(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_21e9e2ede9"
    global _linked_fn_packages_client_ui_primitives_src_client_21e9e2ede9, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_21e9e2ede9:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_21e9e2ede9 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("IconTreeCornerMedium")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(False)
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

_linked_fn_packages_client_ui_primitives_src_client_495b1d7786 = False
def fn_packages_client_ui_primitives_src_client_495b1d7786(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_495b1d7786"
    global _linked_fn_packages_client_ui_primitives_src_client_495b1d7786, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_495b1d7786:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_495b1d7786 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("IconDatabaseOutlineMedium")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(False)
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

_linked_fn_packages_client_ui_primitives_src_client_1ac03af03f = False
def fn_packages_client_ui_primitives_src_client_1ac03af03f(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_1ac03af03f"
    global _linked_fn_packages_client_ui_primitives_src_client_1ac03af03f, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_1ac03af03f:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_1ac03af03f = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("IconListPenOutlineMedium")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(False)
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

_linked_fn_packages_client_ui_primitives_src_client_f522159bca = False
def fn_packages_client_ui_primitives_src_client_f522159bca(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_f522159bca"
    global _linked_fn_packages_client_ui_primitives_src_client_f522159bca, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_f522159bca:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_f522159bca = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("IconFilesDiffOutlineMedium")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(False)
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

_linked_fn_packages_client_ui_primitives_src_client_06441dc163 = False
def fn_packages_client_ui_primitives_src_client_06441dc163(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_06441dc163"
    global _linked_fn_packages_client_ui_primitives_src_client_06441dc163, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_06441dc163:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_06441dc163 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("IconGoalOutlineRegular")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(False)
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

_linked_fn_packages_client_ui_primitives_src_client_5669dba985 = False
def fn_packages_client_ui_primitives_src_client_5669dba985(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_5669dba985"
    global _linked_fn_packages_client_ui_primitives_src_client_5669dba985, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_5669dba985:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_5669dba985 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("IconQuestionOutlineRegular")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(False)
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

_linked_fn_packages_client_ui_primitives_src_client_b38e4ff621 = False
def fn_packages_client_ui_primitives_src_client_b38e4ff621(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_b38e4ff621"
    global _linked_fn_packages_client_ui_primitives_src_client_b38e4ff621, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_b38e4ff621:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_b38e4ff621 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("IconArchiveOutlineRegular")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(False)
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

_linked_fn_packages_client_ui_primitives_src_client_8eea9377ba = False
def fn_packages_client_ui_primitives_src_client_8eea9377ba(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_8eea9377ba"
    global _linked_fn_packages_client_ui_primitives_src_client_8eea9377ba, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_8eea9377ba:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_8eea9377ba = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("IconWorkspaceTreeOutlineMedium")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(False)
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

_linked_fn_packages_client_ui_primitives_src_client_beebeeacd2 = False
def fn_packages_client_ui_primitives_src_client_beebeeacd2(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_beebeeacd2"
    global _linked_fn_packages_client_ui_primitives_src_client_beebeeacd2, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_beebeeacd2:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_beebeeacd2 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("IconAppsAddOutlineMedium")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(False)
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

_linked_fn_packages_client_ui_primitives_src_client_37dd34c4e7 = False
def fn_packages_client_ui_primitives_src_client_37dd34c4e7(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_37dd34c4e7"
    global _linked_fn_packages_client_ui_primitives_src_client_37dd34c4e7, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_37dd34c4e7:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_37dd34c4e7 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("IconKeyboardOutlineRegular")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(False)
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

_linked_fn_packages_client_ui_primitives_src_client_64e2fb1d1a = False
def fn_packages_client_ui_primitives_src_client_64e2fb1d1a(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_64e2fb1d1a"
    global _linked_fn_packages_client_ui_primitives_src_client_64e2fb1d1a, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_64e2fb1d1a:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_64e2fb1d1a = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("IconKeyboardOutlineMedium")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(False)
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

_linked_fn_packages_client_ui_primitives_src_client_acf1352a95 = False
def fn_packages_client_ui_primitives_src_client_acf1352a95(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_acf1352a95"
    global _linked_fn_packages_client_ui_primitives_src_client_acf1352a95, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_acf1352a95:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_acf1352a95 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("IconQuoteOutlineRegular")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(False)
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

_linked_fn_packages_client_ui_primitives_src_client_16086aeba6 = False
def fn_packages_client_ui_primitives_src_client_16086aeba6(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_16086aeba6"
    global _linked_fn_packages_client_ui_primitives_src_client_16086aeba6, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_16086aeba6:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_16086aeba6 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("IconCubeOutlineRegular")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(False)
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

_linked_fn_packages_client_ui_primitives_src_client_7ae3e28538 = False
def fn_packages_client_ui_primitives_src_client_7ae3e28538(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_7ae3e28538"
    global _linked_fn_packages_client_ui_primitives_src_client_7ae3e28538, unit_abb615b92f9a
    if not _linked_fn_packages_client_ui_primitives_src_client_7ae3e28538:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.index_6819f4bf6b.functions import part_3 as unit_abb615b92f9a
        _linked_fn_packages_client_ui_primitives_src_client_7ae3e28538 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_abb615b92f9a.fn_packages_client_ui_primitives_src_client_b3dfe11229(state)
                _stmt_stack[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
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

_linked_fn_packages_client_ui_primitives_src_client_728a39c0db = False
def fn_packages_client_ui_primitives_src_client_728a39c0db(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_728a39c0db"
    global _linked_fn_packages_client_ui_primitives_src_client_728a39c0db, unit_9535f770e89c
    if not _linked_fn_packages_client_ui_primitives_src_client_728a39c0db:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.index_6819f4bf6b.functions import part_2 as unit_9535f770e89c
        _linked_fn_packages_client_ui_primitives_src_client_728a39c0db = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_9535f770e89c.fn_packages_client_ui_primitives_src_client_d543497a18(state)
                _stmt_stack[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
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

_linked_fn_packages_client_ui_primitives_src_client_477991ca1d = False
def fn_packages_client_ui_primitives_src_client_477991ca1d(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_477991ca1d"
    global _linked_fn_packages_client_ui_primitives_src_client_477991ca1d, unit_5b85ea459f14
    if not _linked_fn_packages_client_ui_primitives_src_client_477991ca1d:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.index_6819f4bf6b.functions import part_b as unit_5b85ea459f14
        _linked_fn_packages_client_ui_primitives_src_client_477991ca1d = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_5b85ea459f14.fn_packages_client_ui_primitives_src_client_1a63ae0190(state)
                _stmt_stack[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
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

_linked_fn_packages_client_ui_primitives_src_client_102975b3c9 = False
def fn_packages_client_ui_primitives_src_client_102975b3c9(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_102975b3c9"
    global _linked_fn_packages_client_ui_primitives_src_client_102975b3c9, unit_ee4fbccb8fe4
    if not _linked_fn_packages_client_ui_primitives_src_client_102975b3c9:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.index_6819f4bf6b.functions import part_d as unit_ee4fbccb8fe4
        _linked_fn_packages_client_ui_primitives_src_client_102975b3c9 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_ee4fbccb8fe4.fn_packages_client_ui_primitives_src_client_4661bf8bef(state)
                _stmt_stack[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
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

_linked_fn_packages_client_ui_primitives_src_client_735ee0036a = False
def fn_packages_client_ui_primitives_src_client_735ee0036a(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_735ee0036a"
    global _linked_fn_packages_client_ui_primitives_src_client_735ee0036a, unit_5664c150485b
    if not _linked_fn_packages_client_ui_primitives_src_client_735ee0036a:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.index_6819f4bf6b.functions import part_0 as unit_5664c150485b
        _linked_fn_packages_client_ui_primitives_src_client_735ee0036a = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_5664c150485b.fn_packages_client_ui_primitives_src_client_b4cb562601(state)
                _stmt_stack[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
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

_linked_fn_packages_client_ui_primitives_src_client_095af3d196 = False
def fn_packages_client_ui_primitives_src_client_095af3d196(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_095af3d196"
    global _linked_fn_packages_client_ui_primitives_src_client_095af3d196, unit_1c46d888cf69
    if not _linked_fn_packages_client_ui_primitives_src_client_095af3d196:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.index_6819f4bf6b.functions import part_a as unit_1c46d888cf69
        _linked_fn_packages_client_ui_primitives_src_client_095af3d196 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_1c46d888cf69.fn_packages_client_ui_primitives_src_client_09284a08ce(state)
                _stmt_stack[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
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

_linked_fn_packages_client_ui_primitives_src_client_75e8dee2d3 = False
def fn_packages_client_ui_primitives_src_client_75e8dee2d3(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_75e8dee2d3"
    global _linked_fn_packages_client_ui_primitives_src_client_75e8dee2d3, unit_e45dc55aee0a
    if not _linked_fn_packages_client_ui_primitives_src_client_75e8dee2d3:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.index_6819f4bf6b.functions import part_1 as unit_e45dc55aee0a
        _linked_fn_packages_client_ui_primitives_src_client_75e8dee2d3 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_e45dc55aee0a.fn_packages_client_ui_primitives_src_client_ed22c2ec08(state)
                _stmt_stack[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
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

_linked_fn_packages_client_ui_primitives_src_client_b8923ed847 = False
def fn_packages_client_ui_primitives_src_client_b8923ed847(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_b8923ed847"
    global _linked_fn_packages_client_ui_primitives_src_client_b8923ed847, unit_e4775c2942e2
    if not _linked_fn_packages_client_ui_primitives_src_client_b8923ed847:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.index_6819f4bf6b.functions import part_e as unit_e4775c2942e2
        _linked_fn_packages_client_ui_primitives_src_client_b8923ed847 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_e4775c2942e2.fn_packages_client_ui_primitives_src_client_c28adde6fd(state)
                _stmt_stack[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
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

_linked_fn_packages_client_ui_primitives_src_client_284af98e91 = False
def fn_packages_client_ui_primitives_src_client_284af98e91(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_284af98e91"
    global _linked_fn_packages_client_ui_primitives_src_client_284af98e91, unit_0948e71edefb
    if not _linked_fn_packages_client_ui_primitives_src_client_284af98e91:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.index_6819f4bf6b.functions import part_4 as unit_0948e71edefb
        _linked_fn_packages_client_ui_primitives_src_client_284af98e91 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_0948e71edefb.fn_packages_client_ui_primitives_src_client_b8cc7976fe(state)
                _stmt_stack[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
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
