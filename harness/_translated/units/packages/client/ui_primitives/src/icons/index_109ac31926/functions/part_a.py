# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_packages_client_ui_primitives_src_icons__bdae57de6b = False
def fn_packages_client_ui_primitives_src_icons__bdae57de6b(state, local_t2p_l16840_ac98e8eec1_0, local_t2p_l16841_89e65e09e1_1, local_t2p_l16842_45853b16af_2, local_t2p_l16843_04cbdea0e9_3, local_t2p_l16844_8b0b111002_4, local_t2p_l16845_f7e6a8c776_5):
    "Generated function: fn_packages_client_ui_primitives_src_icons__bdae57de6b"
    global _linked_fn_packages_client_ui_primitives_src_icons__bdae57de6b, unit_054bbff41b18, unit_232313f05355, unit_5f1acd6a945c, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_ui_primitives_src_icons__bdae57de6b:
        from pcc_npm_react.units import jsx_runtime_1d47d8bc14 as unit_054bbff41b18
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_ui_primitives_src_icons__bdae57de6b = True
    with state._heap.frame(state, (local_t2p_l16840_ac98e8eec1_0, local_t2p_l16841_89e65e09e1_1, local_t2p_l16842_45853b16af_2, local_t2p_l16843_04cbdea0e9_3, local_t2p_l16844_8b0b111002_4, local_t2p_l16845_f7e6a8c776_5,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_7 = local_t2p_l16845_f7e6a8c776_5.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = unit_232313f05355.fn_t2p_rt_core_ts_jsDestructurable_284751___f723c11477(state, value_9)
                _roots.operands[-1].append(value_10)
                local_t2p_l16846_421f5815bf_10 = _roots.bind(_Cell(value_10))
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_12 = local_t2p_l16846_421f5815bf_10.get()
                        _roots.operands[-1].append(value_12)
                        value_13 = _storage._copy_37f69ecb266d05(value_12, False)
                        _roots.operands[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _roots.operands[-1].append(value_14)
                        value_15 = _Cell("compact")
                        _roots.operands[-1].append(value_15)
                        value_16 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_14, value_15)
                        _roots.operands[-1].append(value_16)
                        local_t2p_l16847_663a715303_16 = _roots.bind(_Cell(value_16))
                    value_18 = local_t2p_l16847_663a715303_16.get()
                    _roots.operands[-1].append(value_18)
                    value_19 = _storage._copy_37f69ecb266d05(value_18, False)
                    _roots.operands[-1].append(value_19)
                    value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                    _roots.operands[-1].append(value_20)
                    value_21 = _storage._equal_37f69ecb266d05(value_19, value_20)
                    if value_21:
                        value_23 = False
                        value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_23,))
                        _roots.operands[-1].append(value_24)
                        value_22 = value_24
                    else:
                        value_25 = local_t2p_l16847_663a715303_16.get()
                        _roots.operands[-1].append(value_25)
                        value_26 = _storage._copy_37f69ecb266d05(value_25, False)
                        _roots.operands[-1].append(value_26)
                        value_22 = value_26
                    value_27 = _roots.keep(value_22)
                local_t2p_l16848_7355fdf3ca_27 = _roots.bind(_Cell(value_27))
            with _roots.heap.statement_context:
                value_29 = local_t2p_l16846_421f5815bf_10.get()
                _roots.operands[-1].append(value_29)
                value_30 = _storage._copy_37f69ecb266d05(value_29, False)
                _roots.operands[-1].append(value_30)
                value_31 = _Cell(value_30)
                _roots.operands[-1].append(value_31)
                with _roots.heap.scope_context:
                    try:
                        value_32 = "compact"
                        value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_32,))
                        value_34 = _Cell(value_33)
                        value_35 = _Vector([value_34], 1)
                        local_t2p_l16849_3d28bffcf5_35 = _roots.bind(_Cell(value_35))
                    finally:
                        _roots.heap.poll()
                    value_37 = _roots.keep(local_t2p_l16849_3d28bffcf5_35)
                    value_38 = _roots.keep(value_37)
                value_39 = _Cell(value_38)
                _roots.operands[-1].append(value_39)
                value_40 = unit_73e301235121.fn_t2p_rt_core_ts_jsObjectRest_287724____81291be2f3(state, value_31, value_39)
                _roots.operands[-1].append(value_40)
                local_t2p_l16850_cd38ec5995_40 = _roots.bind(_Cell(value_40))
            with _roots.heap.statement_context:
                value_42 = local_t2p_l16848_7355fdf3ca_27.get()
                _roots.operands[-1].append(value_42)
                value_43 = _storage._copy_37f69ecb266d05(value_42, False)
                _roots.operands[-1].append(value_43)
                value_44 = _Cell(value_43)
                _roots.operands[-1].append(value_44)
                value_45 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_44)
                if value_45:
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_47 = state.global____tagcompiler_target_npm_catalog_eviden_1e2880fe9a.get()
                            _roots.operands[-1].append(value_47)
                            value_48 = _Cell(value_47)
                            _roots.operands[-1].append(value_48)
                            value_49 = _Cell("__moduleExports")
                            _roots.operands[-1].append(value_49)
                            value_50 = _Cell("__moduleExports")
                            _roots.operands[-1].append(value_50)
                            value_51 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_b936ff0b3e(state, value_48, value_49, value_50)
                            _roots.operands[-1].append(value_51)
                            local_t2p_l16851_219c9c1207_51 = _roots.bind(_Cell(value_51))
                        with _roots.heap.statement_context:
                            value_53 = state.global____tagcompiler_target_npm_catalog_eviden_1e2880fe9a.get()
                            _roots.operands[-1].append(value_53)
                            value_54 = _Cell(value_53)
                            _roots.operands[-1].append(value_54)
                            value_55 = _Cell("jsx")
                            _roots.operands[-1].append(value_55)
                            value_56 = _Cell("react/jsx-runtime")
                            _roots.operands[-1].append(value_56)
                            value_57 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_b936ff0b3e(state, value_54, value_55, value_56)
                            _roots.operands[-1].append(value_57)
                            local_t2p_l16852_e450190703_57 = _roots.bind(_Cell(value_57))
                        with _roots.heap.statement_context:
                            value_59 = local_t2p_l16841_89e65e09e1_1.get()
                            _roots.operands[-1].append(value_59)
                            value_60 = _Cell(value_59)
                            _roots.operands[-1].append(value_60)
                            value_61 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_60)
                            _roots.operands[-1].append(value_61)
                            local_t2p_l16853_d1da0fad90_61 = _roots.bind(_Cell(value_61))
                        with _roots.heap.statement_context:
                            value_63 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                            _roots.operands[-1].append(value_63)
                            local_t2p_l16854_0a595459b6_63 = _roots.bind(_Cell(value_63))
                        with _roots.heap.statement_context:
                            value_65 = local_t2p_l16854_0a595459b6_63.get()
                            _roots.operands[-1].append(value_65)
                            value_66 = _storage._copy_37f69ecb266d05(value_65, False)
                            _roots.operands[-1].append(value_66)
                            value_67 = _Cell(value_66)
                            _roots.operands[-1].append(value_67)
                            value_68 = local_t2p_l16850_cd38ec5995_40.get()
                            _roots.operands[-1].append(value_68)
                            value_69 = _storage._copy_37f69ecb266d05(value_68, False)
                            _roots.operands[-1].append(value_69)
                            value_70 = _Cell(value_69)
                            _roots.operands[-1].append(value_70)
                            value_71 = unit_232313f05355.fn_t2p_rt_core_ts_jsCopyDataProperties_2813_f9cc4195ea(state, value_67, value_70)
                        try:
                            value_72 = _Vector([], 0)
                            local_t2p_l16855_c1253d00da_72 = _roots.bind(_Cell(value_72))
                        finally:
                            _roots.heap.poll()
                        value_74 = local_t2p_l16852_e450190703_57.get()
                        _roots.operands[-1].append(value_74)
                        value_75 = _storage._copy_37f69ecb266d05(value_74, False)
                        _roots.operands[-1].append(value_75)
                        value_76 = _Cell(value_75)
                        _roots.operands[-1].append(value_76)
                        value_77 = local_t2p_l16851_219c9c1207_51.get()
                        _roots.operands[-1].append(value_77)
                        value_78 = _storage._copy_37f69ecb266d05(value_77, False)
                        _roots.operands[-1].append(value_78)
                        value_79 = _Cell(value_78)
                        _roots.operands[-1].append(value_79)
                        with _roots.heap.scope_context:
                            try:
                                value_80 = local_t2p_l16853_d1da0fad90_61.get()
                                value_81 = _storage._copy_37f69ecb266d05(value_80, False)
                                value_82 = _Cell(value_81)
                                value_83 = local_t2p_l16854_0a595459b6_63.get()
                                value_84 = _storage._copy_37f69ecb266d05(value_83, False)
                                value_85 = _Cell(value_84)
                                value_86 = _Vector([value_82, value_85], 2)
                                local_t2p_l16856_1e44222bd4_86 = _roots.bind(_Cell(value_86))
                            finally:
                                _roots.heap.poll()
                            value_88 = _roots.keep(local_t2p_l16856_1e44222bd4_86)
                            value_89 = _roots.keep(value_88)
                        value_90 = _Cell(value_89)
                        _roots.operands[-1].append(value_90)
                        value_91 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_76, value_79, value_90)
                        _roots.operands[-1].append(value_91)
                        value_92 = _roots.keep(value_91)
                    value_46 = value_92
                else:
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_93 = state.global____tagcompiler_target_npm_catalog_eviden_1e2880fe9a.get()
                            _roots.operands[-1].append(value_93)
                            value_94 = _Cell(value_93)
                            _roots.operands[-1].append(value_94)
                            value_95 = _Cell("__moduleExports")
                            _roots.operands[-1].append(value_95)
                            value_96 = _Cell("__moduleExports")
                            _roots.operands[-1].append(value_96)
                            value_97 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_b936ff0b3e(state, value_94, value_95, value_96)
                            _roots.operands[-1].append(value_97)
                            local_t2p_l16857_5d11643bfe_97 = _roots.bind(_Cell(value_97))
                        with _roots.heap.statement_context:
                            value_99 = state.global____tagcompiler_target_npm_catalog_eviden_1e2880fe9a.get()
                            _roots.operands[-1].append(value_99)
                            value_100 = _Cell(value_99)
                            _roots.operands[-1].append(value_100)
                            value_101 = _Cell("jsx")
                            _roots.operands[-1].append(value_101)
                            value_102 = _Cell("react/jsx-runtime")
                            _roots.operands[-1].append(value_102)
                            value_103 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_b936ff0b3e(state, value_100, value_101, value_102)
                            _roots.operands[-1].append(value_103)
                            local_t2p_l16858_55177e29b2_103 = _roots.bind(_Cell(value_103))
                        with _roots.heap.statement_context:
                            value_105 = local_t2p_l16840_ac98e8eec1_0.get()
                            _roots.operands[-1].append(value_105)
                            value_106 = _Cell(value_105)
                            _roots.operands[-1].append(value_106)
                            value_107 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_106)
                            _roots.operands[-1].append(value_107)
                            local_t2p_l16859_b9d2bd9117_107 = _roots.bind(_Cell(value_107))
                        with _roots.heap.statement_context:
                            value_109 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                            _roots.operands[-1].append(value_109)
                            local_t2p_l16860_9ea4a7f788_109 = _roots.bind(_Cell(value_109))
                        with _roots.heap.statement_context:
                            value_111 = local_t2p_l16860_9ea4a7f788_109.get()
                            _roots.operands[-1].append(value_111)
                            value_112 = _storage._copy_37f69ecb266d05(value_111, False)
                            _roots.operands[-1].append(value_112)
                            value_113 = _Cell(value_112)
                            _roots.operands[-1].append(value_113)
                            value_114 = local_t2p_l16850_cd38ec5995_40.get()
                            _roots.operands[-1].append(value_114)
                            value_115 = _storage._copy_37f69ecb266d05(value_114, False)
                            _roots.operands[-1].append(value_115)
                            value_116 = _Cell(value_115)
                            _roots.operands[-1].append(value_116)
                            value_117 = unit_232313f05355.fn_t2p_rt_core_ts_jsCopyDataProperties_2813_f9cc4195ea(state, value_113, value_116)
                        try:
                            value_118 = _Vector([], 0)
                            local_t2p_l16861_65cf08ab12_118 = _roots.bind(_Cell(value_118))
                        finally:
                            _roots.heap.poll()
                        value_120 = local_t2p_l16858_55177e29b2_103.get()
                        _roots.operands[-1].append(value_120)
                        value_121 = _storage._copy_37f69ecb266d05(value_120, False)
                        _roots.operands[-1].append(value_121)
                        value_122 = _Cell(value_121)
                        _roots.operands[-1].append(value_122)
                        value_123 = local_t2p_l16857_5d11643bfe_97.get()
                        _roots.operands[-1].append(value_123)
                        value_124 = _storage._copy_37f69ecb266d05(value_123, False)
                        _roots.operands[-1].append(value_124)
                        value_125 = _Cell(value_124)
                        _roots.operands[-1].append(value_125)
                        with _roots.heap.scope_context:
                            try:
                                value_126 = local_t2p_l16859_b9d2bd9117_107.get()
                                value_127 = _storage._copy_37f69ecb266d05(value_126, False)
                                value_128 = _Cell(value_127)
                                value_129 = local_t2p_l16860_9ea4a7f788_109.get()
                                value_130 = _storage._copy_37f69ecb266d05(value_129, False)
                                value_131 = _Cell(value_130)
                                value_132 = _Vector([value_128, value_131], 2)
                                local_t2p_l16862_e08a07ec2a_132 = _roots.bind(_Cell(value_132))
                            finally:
                                _roots.heap.poll()
                            value_134 = _roots.keep(local_t2p_l16862_e08a07ec2a_132)
                            value_135 = _roots.keep(value_134)
                        value_136 = _Cell(value_135)
                        _roots.operands[-1].append(value_136)
                        value_137 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_122, value_125, value_136)
                        _roots.operands[-1].append(value_137)
                        value_138 = _roots.keep(value_137)
                    value_46 = value_138
                _roots.operands[0].append(value_46)
                return value_46
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__67d52c4bc3 = False
def fn_packages_client_ui_primitives_src_icons__67d52c4bc3(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__67d52c4bc3"
    global _linked_fn_packages_client_ui_primitives_src_icons__67d52c4bc3, unit_efc8b2d32c4d
    if not _linked_fn_packages_client_ui_primitives_src_icons__67d52c4bc3:
        from harness._translated.units.packages.client.ui_primitives.src.icons import index_109ac31926 as unit_efc8b2d32c4d
        _linked_fn_packages_client_ui_primitives_src_icons__67d52c4bc3 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_icons__4a55134aab.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_icons__7ad08948f6 = False
def fn_packages_client_ui_primitives_src_icons__7ad08948f6(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__7ad08948f6"
    global _linked_fn_packages_client_ui_primitives_src_icons__7ad08948f6, unit_efc8b2d32c4d
    if not _linked_fn_packages_client_ui_primitives_src_icons__7ad08948f6:
        from harness._translated.units.packages.client.ui_primitives.src.icons import index_109ac31926 as unit_efc8b2d32c4d
        _linked_fn_packages_client_ui_primitives_src_icons__7ad08948f6 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_icons__c34acc7fd9.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_icons__07b9a2077e = False
def fn_packages_client_ui_primitives_src_icons__07b9a2077e(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__07b9a2077e"
    global _linked_fn_packages_client_ui_primitives_src_icons__07b9a2077e, unit_efc8b2d32c4d
    if not _linked_fn_packages_client_ui_primitives_src_icons__07b9a2077e:
        from harness._translated.units.packages.client.ui_primitives.src.icons import index_109ac31926 as unit_efc8b2d32c4d
        _linked_fn_packages_client_ui_primitives_src_icons__07b9a2077e = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_icons__63476bbf64.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_icons__3e214f2863 = False
def fn_packages_client_ui_primitives_src_icons__3e214f2863(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__3e214f2863"
    global _linked_fn_packages_client_ui_primitives_src_icons__3e214f2863, unit_efc8b2d32c4d
    if not _linked_fn_packages_client_ui_primitives_src_icons__3e214f2863:
        from harness._translated.units.packages.client.ui_primitives.src.icons import index_109ac31926 as unit_efc8b2d32c4d
        _linked_fn_packages_client_ui_primitives_src_icons__3e214f2863 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_icons__3f15ebe9ed.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_icons__1aa19bb2bf = False
def fn_packages_client_ui_primitives_src_icons__1aa19bb2bf(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__1aa19bb2bf"
    global _linked_fn_packages_client_ui_primitives_src_icons__1aa19bb2bf, unit_efc8b2d32c4d
    if not _linked_fn_packages_client_ui_primitives_src_icons__1aa19bb2bf:
        from harness._translated.units.packages.client.ui_primitives.src.icons import index_109ac31926 as unit_efc8b2d32c4d
        _linked_fn_packages_client_ui_primitives_src_icons__1aa19bb2bf = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_icons__1b97f350f4.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_icons__94e4fb1088 = False
def fn_packages_client_ui_primitives_src_icons__94e4fb1088(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__94e4fb1088"
    global _linked_fn_packages_client_ui_primitives_src_icons__94e4fb1088, unit_efc8b2d32c4d
    if not _linked_fn_packages_client_ui_primitives_src_icons__94e4fb1088:
        from harness._translated.units.packages.client.ui_primitives.src.icons import index_109ac31926 as unit_efc8b2d32c4d
        _linked_fn_packages_client_ui_primitives_src_icons__94e4fb1088 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_icons__a2d10e20f4.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_icons__f58760ce56 = False
def fn_packages_client_ui_primitives_src_icons__f58760ce56(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__f58760ce56"
    global _linked_fn_packages_client_ui_primitives_src_icons__f58760ce56, unit_efc8b2d32c4d
    if not _linked_fn_packages_client_ui_primitives_src_icons__f58760ce56:
        from harness._translated.units.packages.client.ui_primitives.src.icons import index_109ac31926 as unit_efc8b2d32c4d
        _linked_fn_packages_client_ui_primitives_src_icons__f58760ce56 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_icons__1945759d7a.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_icons__4c2d2a8ec1 = False
def fn_packages_client_ui_primitives_src_icons__4c2d2a8ec1(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__4c2d2a8ec1"
    global _linked_fn_packages_client_ui_primitives_src_icons__4c2d2a8ec1, unit_efc8b2d32c4d
    if not _linked_fn_packages_client_ui_primitives_src_icons__4c2d2a8ec1:
        from harness._translated.units.packages.client.ui_primitives.src.icons import index_109ac31926 as unit_efc8b2d32c4d
        _linked_fn_packages_client_ui_primitives_src_icons__4c2d2a8ec1 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_icons__4dc7242755.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_icons__c24dee2de2 = False
def fn_packages_client_ui_primitives_src_icons__c24dee2de2(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__c24dee2de2"
    global _linked_fn_packages_client_ui_primitives_src_icons__c24dee2de2, unit_efc8b2d32c4d
    if not _linked_fn_packages_client_ui_primitives_src_icons__c24dee2de2:
        from harness._translated.units.packages.client.ui_primitives.src.icons import index_109ac31926 as unit_efc8b2d32c4d
        _linked_fn_packages_client_ui_primitives_src_icons__c24dee2de2 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_icons__b55c59a9e8.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_icons__ecb56ea643 = False
def fn_packages_client_ui_primitives_src_icons__ecb56ea643(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__ecb56ea643"
    global _linked_fn_packages_client_ui_primitives_src_icons__ecb56ea643, unit_efc8b2d32c4d
    if not _linked_fn_packages_client_ui_primitives_src_icons__ecb56ea643:
        from harness._translated.units.packages.client.ui_primitives.src.icons import index_109ac31926 as unit_efc8b2d32c4d
        _linked_fn_packages_client_ui_primitives_src_icons__ecb56ea643 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_icons__d4c30f6274.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_icons__98147626fc = False
def fn_packages_client_ui_primitives_src_icons__98147626fc(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__98147626fc"
    global _linked_fn_packages_client_ui_primitives_src_icons__98147626fc, unit_efc8b2d32c4d
    if not _linked_fn_packages_client_ui_primitives_src_icons__98147626fc:
        from harness._translated.units.packages.client.ui_primitives.src.icons import index_109ac31926 as unit_efc8b2d32c4d
        _linked_fn_packages_client_ui_primitives_src_icons__98147626fc = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_icons__189995f2b0.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_icons__6b2d1e82c7 = False
def fn_packages_client_ui_primitives_src_icons__6b2d1e82c7(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__6b2d1e82c7"
    global _linked_fn_packages_client_ui_primitives_src_icons__6b2d1e82c7, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_icons__6b2d1e82c7:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_icons__6b2d1e82c7 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = _Cell("IconPanelLeftOutlineRegular")
                _roots.operands[-1].append(value_1)
                value_2 = _Cell(False)
                _roots.operands[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_1, value_2)
                _roots.operands[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__685fda9d34 = False
def fn_packages_client_ui_primitives_src_icons__685fda9d34(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__685fda9d34"
    global _linked_fn_packages_client_ui_primitives_src_icons__685fda9d34, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_icons__685fda9d34:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_icons__685fda9d34 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = _Cell("IconEllipsisOutlineRegular")
                _roots.operands[-1].append(value_1)
                value_2 = _Cell(False)
                _roots.operands[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_1, value_2)
                _roots.operands[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__bfcc162f6c = False
def fn_packages_client_ui_primitives_src_icons__bfcc162f6c(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__bfcc162f6c"
    global _linked_fn_packages_client_ui_primitives_src_icons__bfcc162f6c, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_icons__bfcc162f6c:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_icons__bfcc162f6c = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = _Cell("IconCheckOutlineRegular")
                _roots.operands[-1].append(value_1)
                value_2 = _Cell(False)
                _roots.operands[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_1, value_2)
                _roots.operands[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__c88c5af8d3 = False
def fn_packages_client_ui_primitives_src_icons__c88c5af8d3(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__c88c5af8d3"
    global _linked_fn_packages_client_ui_primitives_src_icons__c88c5af8d3, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_icons__c88c5af8d3:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_icons__c88c5af8d3 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = _Cell("IconTriangleRightFillMedium")
                _roots.operands[-1].append(value_1)
                value_2 = _Cell(False)
                _roots.operands[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_1, value_2)
                _roots.operands[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__5df5b4afac = False
def fn_packages_client_ui_primitives_src_icons__5df5b4afac(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__5df5b4afac"
    global _linked_fn_packages_client_ui_primitives_src_icons__5df5b4afac, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_icons__5df5b4afac:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_icons__5df5b4afac = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = _Cell("IconRefreshOutlineMedium")
                _roots.operands[-1].append(value_1)
                value_2 = _Cell(False)
                _roots.operands[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_1, value_2)
                _roots.operands[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__dea8d2cee5 = False
def fn_packages_client_ui_primitives_src_icons__dea8d2cee5(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__dea8d2cee5"
    global _linked_fn_packages_client_ui_primitives_src_icons__dea8d2cee5, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_icons__dea8d2cee5:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_icons__dea8d2cee5 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = _Cell("IconLikeOutlineRegular")
                _roots.operands[-1].append(value_1)
                value_2 = _Cell(False)
                _roots.operands[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_1, value_2)
                _roots.operands[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__f8a3b7787b = False
def fn_packages_client_ui_primitives_src_icons__f8a3b7787b(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__f8a3b7787b"
    global _linked_fn_packages_client_ui_primitives_src_icons__f8a3b7787b, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_icons__f8a3b7787b:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_icons__f8a3b7787b = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = _Cell("IconDislikeFillMedium")
                _roots.operands[-1].append(value_1)
                value_2 = _Cell(False)
                _roots.operands[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_1, value_2)
                _roots.operands[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__71c196eb48 = False
def fn_packages_client_ui_primitives_src_icons__71c196eb48(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__71c196eb48"
    global _linked_fn_packages_client_ui_primitives_src_icons__71c196eb48, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_icons__71c196eb48:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_icons__71c196eb48 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = _Cell("IconWarningOutlineMedium")
                _roots.operands[-1].append(value_1)
                value_2 = _Cell(False)
                _roots.operands[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_1, value_2)
                _roots.operands[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__a7f2b3cd02 = False
def fn_packages_client_ui_primitives_src_icons__a7f2b3cd02(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__a7f2b3cd02"
    global _linked_fn_packages_client_ui_primitives_src_icons__a7f2b3cd02, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_icons__a7f2b3cd02:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_icons__a7f2b3cd02 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = _Cell("IconUserOutlineMedium")
                _roots.operands[-1].append(value_1)
                value_2 = _Cell(False)
                _roots.operands[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_1, value_2)
                _roots.operands[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__8e02733757 = False
def fn_packages_client_ui_primitives_src_icons__8e02733757(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__8e02733757"
    global _linked_fn_packages_client_ui_primitives_src_icons__8e02733757, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_icons__8e02733757:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_icons__8e02733757 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = _Cell("IconDatabaseOutlineRegular")
                _roots.operands[-1].append(value_1)
                value_2 = _Cell(False)
                _roots.operands[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_1, value_2)
                _roots.operands[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__8386f9777f = False
def fn_packages_client_ui_primitives_src_icons__8386f9777f(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__8386f9777f"
    global _linked_fn_packages_client_ui_primitives_src_icons__8386f9777f, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_icons__8386f9777f:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_icons__8386f9777f = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = _Cell("IconDatabaseOutlineMedium")
                _roots.operands[-1].append(value_1)
                value_2 = _Cell(False)
                _roots.operands[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_1, value_2)
                _roots.operands[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__bad5dce361 = False
def fn_packages_client_ui_primitives_src_icons__bad5dce361(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__bad5dce361"
    global _linked_fn_packages_client_ui_primitives_src_icons__bad5dce361, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_icons__bad5dce361:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_icons__bad5dce361 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = _Cell("IconSparkleMedium")
                _roots.operands[-1].append(value_1)
                value_2 = _Cell(False)
                _roots.operands[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_1, value_2)
                _roots.operands[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__5315a04c55 = False
def fn_packages_client_ui_primitives_src_icons__5315a04c55(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__5315a04c55"
    global _linked_fn_packages_client_ui_primitives_src_icons__5315a04c55, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_icons__5315a04c55:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_icons__5315a04c55 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = _Cell("IconQuestionOutlineRegular")
                _roots.operands[-1].append(value_1)
                value_2 = _Cell(False)
                _roots.operands[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_1, value_2)
                _roots.operands[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__8f96c1210c = False
def fn_packages_client_ui_primitives_src_icons__8f96c1210c(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__8f96c1210c"
    global _linked_fn_packages_client_ui_primitives_src_icons__8f96c1210c, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_icons__8f96c1210c:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_icons__8f96c1210c = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = _Cell("IconWrapLinesOutlineRegular")
                _roots.operands[-1].append(value_1)
                value_2 = _Cell(False)
                _roots.operands[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_1, value_2)
                _roots.operands[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__d218a8f69b = False
def fn_packages_client_ui_primitives_src_icons__d218a8f69b(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__d218a8f69b"
    global _linked_fn_packages_client_ui_primitives_src_icons__d218a8f69b, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_icons__d218a8f69b:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_icons__d218a8f69b = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = _Cell("IconArchiveCheckOutlineMedium")
                _roots.operands[-1].append(value_1)
                value_2 = _Cell(False)
                _roots.operands[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_1, value_2)
                _roots.operands[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__b8efb79eef = False
def fn_packages_client_ui_primitives_src_icons__b8efb79eef(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__b8efb79eef"
    global _linked_fn_packages_client_ui_primitives_src_icons__b8efb79eef, unit_160d15c33710
    if not _linked_fn_packages_client_ui_primitives_src_icons__b8efb79eef:
        from harness._translated.units.packages.client.ui_primitives.src.icons.index_109ac31926.functions import part_3 as unit_160d15c33710
        _linked_fn_packages_client_ui_primitives_src_icons__b8efb79eef = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = unit_160d15c33710.fn_packages_client_ui_primitives_src_icons__e452b8cc02(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__90121bd5b7 = False
def fn_packages_client_ui_primitives_src_icons__90121bd5b7(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__90121bd5b7"
    global _linked_fn_packages_client_ui_primitives_src_icons__90121bd5b7, unit_f9d988191924
    if not _linked_fn_packages_client_ui_primitives_src_icons__90121bd5b7:
        from harness._translated.units.packages.client.ui_primitives.src.icons.index_109ac31926.functions import part_1 as unit_f9d988191924
        _linked_fn_packages_client_ui_primitives_src_icons__90121bd5b7 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = unit_f9d988191924.fn_packages_client_ui_primitives_src_icons__699ab51dd4(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__e94b4e0299 = False
def fn_packages_client_ui_primitives_src_icons__e94b4e0299(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__e94b4e0299"
    global _linked_fn_packages_client_ui_primitives_src_icons__e94b4e0299, unit_160d15c33710
    if not _linked_fn_packages_client_ui_primitives_src_icons__e94b4e0299:
        from harness._translated.units.packages.client.ui_primitives.src.icons.index_109ac31926.functions import part_3 as unit_160d15c33710
        _linked_fn_packages_client_ui_primitives_src_icons__e94b4e0299 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = unit_160d15c33710.fn_packages_client_ui_primitives_src_icons__e13db22997(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__760d7f4f99 = False
def fn_packages_client_ui_primitives_src_icons__760d7f4f99(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__760d7f4f99"
    global _linked_fn_packages_client_ui_primitives_src_icons__760d7f4f99, unit_d720db95867d
    if not _linked_fn_packages_client_ui_primitives_src_icons__760d7f4f99:
        from harness._translated.units.packages.client.ui_primitives.src.icons.index_109ac31926.functions import part_8 as unit_d720db95867d
        _linked_fn_packages_client_ui_primitives_src_icons__760d7f4f99 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = unit_d720db95867d.fn_packages_client_ui_primitives_src_icons__1135ae0a7a(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__6b8ece7cc5 = False
def fn_packages_client_ui_primitives_src_icons__6b8ece7cc5(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__6b8ece7cc5"
    global _linked_fn_packages_client_ui_primitives_src_icons__6b8ece7cc5, unit_2d850822fe1e
    if not _linked_fn_packages_client_ui_primitives_src_icons__6b8ece7cc5:
        from harness._translated.units.packages.client.ui_primitives.src.icons.index_109ac31926.functions import part_0 as unit_2d850822fe1e
        _linked_fn_packages_client_ui_primitives_src_icons__6b8ece7cc5 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__38a4975160(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__d635db9bb3 = False
def fn_packages_client_ui_primitives_src_icons__d635db9bb3(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__d635db9bb3"
    global _linked_fn_packages_client_ui_primitives_src_icons__d635db9bb3, unit_407354bf54fd
    if not _linked_fn_packages_client_ui_primitives_src_icons__d635db9bb3:
        from harness._translated.units.packages.client.ui_primitives.src.icons.index_109ac31926.functions import part_5 as unit_407354bf54fd
        _linked_fn_packages_client_ui_primitives_src_icons__d635db9bb3 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = unit_407354bf54fd.fn_packages_client_ui_primitives_src_icons__01761e6807(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__e29ce39fd7 = False
def fn_packages_client_ui_primitives_src_icons__e29ce39fd7(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__e29ce39fd7"
    global _linked_fn_packages_client_ui_primitives_src_icons__e29ce39fd7, unit_f9d988191924
    if not _linked_fn_packages_client_ui_primitives_src_icons__e29ce39fd7:
        from harness._translated.units.packages.client.ui_primitives.src.icons.index_109ac31926.functions import part_1 as unit_f9d988191924
        _linked_fn_packages_client_ui_primitives_src_icons__e29ce39fd7 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = unit_f9d988191924.fn_packages_client_ui_primitives_src_icons__af36d4b74f(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__48970185c9 = False
def fn_packages_client_ui_primitives_src_icons__48970185c9(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__48970185c9"
    global _linked_fn_packages_client_ui_primitives_src_icons__48970185c9, unit_e0efbffcbf9d
    if not _linked_fn_packages_client_ui_primitives_src_icons__48970185c9:
        from harness._translated.units.packages.client.ui_primitives.src.icons.index_109ac31926.functions import part_6 as unit_e0efbffcbf9d
        _linked_fn_packages_client_ui_primitives_src_icons__48970185c9 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = unit_e0efbffcbf9d.fn_packages_client_ui_primitives_src_icons__0a13a0a8c9(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__e275865e6c = False
def fn_packages_client_ui_primitives_src_icons__e275865e6c(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__e275865e6c"
    global _linked_fn_packages_client_ui_primitives_src_icons__e275865e6c, unit_d720db95867d
    if not _linked_fn_packages_client_ui_primitives_src_icons__e275865e6c:
        from harness._translated.units.packages.client.ui_primitives.src.icons.index_109ac31926.functions import part_8 as unit_d720db95867d
        _linked_fn_packages_client_ui_primitives_src_icons__e275865e6c = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = unit_d720db95867d.fn_packages_client_ui_primitives_src_icons__7fe212b369(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__15ae6461c7 = False
def fn_packages_client_ui_primitives_src_icons__15ae6461c7(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__15ae6461c7"
    global _linked_fn_packages_client_ui_primitives_src_icons__15ae6461c7, unit_2d850822fe1e
    if not _linked_fn_packages_client_ui_primitives_src_icons__15ae6461c7:
        from harness._translated.units.packages.client.ui_primitives.src.icons.index_109ac31926.functions import part_0 as unit_2d850822fe1e
        _linked_fn_packages_client_ui_primitives_src_icons__15ae6461c7 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__80a120ddc3(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__bea2571f03 = False
def fn_packages_client_ui_primitives_src_icons__bea2571f03(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__bea2571f03"
    global _linked_fn_packages_client_ui_primitives_src_icons__bea2571f03, unit_4b2ea7e94c91
    if not _linked_fn_packages_client_ui_primitives_src_icons__bea2571f03:
        from harness._translated.units.packages.client.ui_primitives.src.icons.index_109ac31926.functions import part_c as unit_4b2ea7e94c91
        _linked_fn_packages_client_ui_primitives_src_icons__bea2571f03 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = unit_4b2ea7e94c91.fn_packages_client_ui_primitives_src_icons__636b67d10f(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__c71c73cc5b = False
def fn_packages_client_ui_primitives_src_icons__c71c73cc5b(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__c71c73cc5b"
    global _linked_fn_packages_client_ui_primitives_src_icons__c71c73cc5b, unit_3cdd0762b0a2
    if not _linked_fn_packages_client_ui_primitives_src_icons__c71c73cc5b:
        from harness._translated.units.packages.client.ui_primitives.src.icons.index_109ac31926.functions import part_7 as unit_3cdd0762b0a2
        _linked_fn_packages_client_ui_primitives_src_icons__c71c73cc5b = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = unit_3cdd0762b0a2.fn_packages_client_ui_primitives_src_icons__deb5ed870a(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_packages_client_ui_primitives_src_icons__22c728fcd2(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__22c728fcd2"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_packages_client_ui_primitives_src_icons__8f96c1210c(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__a8d6d981be = False
def fn_packages_client_ui_primitives_src_icons__a8d6d981be(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__a8d6d981be"
    global _linked_fn_packages_client_ui_primitives_src_icons__a8d6d981be, unit_33c21925dadd
    if not _linked_fn_packages_client_ui_primitives_src_icons__a8d6d981be:
        from harness._translated.units.packages.client.ui_primitives.src.icons.index_109ac31926.functions import part_d as unit_33c21925dadd
        _linked_fn_packages_client_ui_primitives_src_icons__a8d6d981be = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = unit_33c21925dadd.fn_packages_client_ui_primitives_src_icons__3f39babcff(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__484a79b4d8 = False
def fn_packages_client_ui_primitives_src_icons__484a79b4d8(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__484a79b4d8"
    global _linked_fn_packages_client_ui_primitives_src_icons__484a79b4d8, unit_428c4b5d13d2
    if not _linked_fn_packages_client_ui_primitives_src_icons__484a79b4d8:
        from harness._translated.units.packages.client.ui_primitives.src.icons.index_109ac31926.functions import part_4 as unit_428c4b5d13d2
        _linked_fn_packages_client_ui_primitives_src_icons__484a79b4d8 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = unit_428c4b5d13d2.fn_packages_client_ui_primitives_src_icons__ba8f5b263c(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value
