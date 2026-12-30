# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_immer._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_immer import _values as _storage
from pcc_js.runtime._support import _Context, _default_context
from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_d as unit_27d69b177c91
from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_f as unit_2bc0b27e3f94
from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_5 as unit_36bf0d881db7
from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_c as unit_609a8d483fcd
from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_9 as unit_96befe66df6e
from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_3 as unit_9efdf695ef3d
from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_7 as unit_c3722fe670d9
from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_0 as unit_d3902b21be09
from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_1 as unit_de913ad79b15
from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_e as unit_e2be5241c219
from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_2 as unit_f240a93cc29d
from pcc_js.runtime._program import _initialize as initialize_pcc_js
from pcc_node_runtime.runtime._program import _initialize as initialize_pcc_node_runtime
def _initialize_globals(state):
    with state._heap.frame(state, ()) as _roots:
        pass
        value_1 = _roots.keep(_storage._zero_e18b50ad06c684())
        state.global____npm_cache_packages_77ff974cddf37ce0f2_c16c6dda3f = _Cell(value_1, True)
        state._global_roots.append(state.global____npm_cache_packages_77ff974cddf37ce0f2_c16c6dda3f)
        value_2 = _roots.keep(None)
        state.global____npm_cache_packages_77ff974cddf37ce0f2_afd67f157c = _Cell(value_2, True)
        state._global_roots.append(state.global____npm_cache_packages_77ff974cddf37ce0f2_afd67f157c)
        value_3 = _roots.keep(None)
        state.global____npm_cache_packages_77ff974cddf37ce0f2_b3e974251f = _Cell(value_3, True)
        state._global_roots.append(state.global____npm_cache_packages_77ff974cddf37ce0f2_b3e974251f)
        value_4 = _roots.keep(None)
        state.global____npm_cache_packages_77ff974cddf37ce0f2_978b8cd868 = _Cell(value_4, True)
        state._global_roots.append(state.global____npm_cache_packages_77ff974cddf37ce0f2_978b8cd868)
        value_5 = _roots.keep(None)
        state.global____npm_cache_packages_77ff974cddf37ce0f2_a478fc89a0 = _Cell(value_5, True)
        state._global_roots.append(state.global____npm_cache_packages_77ff974cddf37ce0f2_a478fc89a0)
        value_6 = _roots.keep(None)
        state.global____npm_cache_packages_77ff974cddf37ce0f2_08252c2175 = _Cell(value_6, True)
        state._global_roots.append(state.global____npm_cache_packages_77ff974cddf37ce0f2_08252c2175)
        value_7 = _roots.keep(None)
        state.global____npm_cache_packages_77ff974cddf37ce0f2_dad38cebab = _Cell(value_7, True)
        state._global_roots.append(state.global____npm_cache_packages_77ff974cddf37ce0f2_dad38cebab)
        value_8 = _roots.keep(None)
        state.global____npm_cache_packages_77ff974cddf37ce0f2_baa2ea0370 = _Cell(value_8, True)
        state._global_roots.append(state.global____npm_cache_packages_77ff974cddf37ce0f2_baa2ea0370)
        value_9 = _roots.keep(None)
        state.global____npm_cache_packages_77ff974cddf37ce0f2_1d0b73d8d1 = _Cell(value_9, True)
        state._global_roots.append(state.global____npm_cache_packages_77ff974cddf37ce0f2_1d0b73d8d1)
        value_10 = _roots.keep(None)
        state.global____npm_cache_packages_77ff974cddf37ce0f2_0ceb060b8a = _Cell(value_10, True)
        state._global_roots.append(state.global____npm_cache_packages_77ff974cddf37ce0f2_0ceb060b8a)
        value_11 = _roots.keep(None)
        state.global____npm_cache_packages_77ff974cddf37ce0f2_025b7389d6 = _Cell(value_11, True)
        state._global_roots.append(state.global____npm_cache_packages_77ff974cddf37ce0f2_025b7389d6)
        value_12 = _roots.keep(None)
        state.global____npm_cache_packages_77ff974cddf37ce0f2_e85b3a9bbe = _Cell(value_12, True)
        state._global_roots.append(state.global____npm_cache_packages_77ff974cddf37ce0f2_e85b3a9bbe)
        value_13 = _roots.keep(None)
        state.global____npm_cache_packages_77ff974cddf37ce0f2_8402dd4b5d = _Cell(value_13, True)
        state._global_roots.append(state.global____npm_cache_packages_77ff974cddf37ce0f2_8402dd4b5d)
        value_14 = _roots.keep(None)
        state.global____npm_cache_packages_77ff974cddf37ce0f2_233fc34fa8 = _Cell(value_14, True)
        state._global_roots.append(state.global____npm_cache_packages_77ff974cddf37ce0f2_233fc34fa8)
        value_15 = _roots.keep(None)
        state.global____npm_cache_packages_77ff974cddf37ce0f2_2bca04daa1 = _Cell(value_15, True)
        state._global_roots.append(state.global____npm_cache_packages_77ff974cddf37ce0f2_2bca04daa1)
        value_16 = _roots.keep(None)
        state.global____npm_cache_packages_77ff974cddf37ce0f2_c8d09766e0 = _Cell(value_16, True)
        state._global_roots.append(state.global____npm_cache_packages_77ff974cddf37ce0f2_c8d09766e0)
        value_17 = _roots.keep(None)
        state.global____npm_cache_packages_77ff974cddf37ce0f2_0e70ab304f = _Cell(value_17, True)
        state._global_roots.append(state.global____npm_cache_packages_77ff974cddf37ce0f2_0e70ab304f)
        value_18 = _roots.keep(None)
        state.global____npm_cache_packages_77ff974cddf37ce0f2_a9daddf5ea = _Cell(value_18, True)
        state._global_roots.append(state.global____npm_cache_packages_77ff974cddf37ce0f2_a9daddf5ea)
        value_19 = _roots.keep(None)
        state.global____npm_cache_packages_77ff974cddf37ce0f2_eeed3aa5c6 = _Cell(value_19, True)
        state._global_roots.append(state.global____npm_cache_packages_77ff974cddf37ce0f2_eeed3aa5c6)
        value_20 = _roots.keep(None)
        state.global____npm_cache_packages_77ff974cddf37ce0f2_dfa185372c = _Cell(value_20, True)
        state._global_roots.append(state.global____npm_cache_packages_77ff974cddf37ce0f2_dfa185372c)
        value_21 = _roots.keep(None)
        state.global____npm_cache_packages_77ff974cddf37ce0f2_325694c031 = _Cell(value_21, True)
        state._global_roots.append(state.global____npm_cache_packages_77ff974cddf37ce0f2_325694c031)
        value_22 = _roots.keep(None)
        state.global____npm_cache_packages_77ff974cddf37ce0f2_3361ff0dcc = _Cell(value_22, True)
        state._global_roots.append(state.global____npm_cache_packages_77ff974cddf37ce0f2_3361ff0dcc)
        value_23 = _roots.keep(None)
        state.global____npm_cache_packages_77ff974cddf37ce0f2_86321cdbd2 = _Cell(value_23, True)
        state._global_roots.append(state.global____npm_cache_packages_77ff974cddf37ce0f2_86321cdbd2)
        value_24 = _roots.keep(None)
        state.global____npm_cache_packages_77ff974cddf37ce0f2_7ecbc2fbd6 = _Cell(value_24, True)
        state._global_roots.append(state.global____npm_cache_packages_77ff974cddf37ce0f2_7ecbc2fbd6)
        value_25 = _roots.keep(None)
        state.global____npm_cache_packages_77ff974cddf37ce0f2_f778a86d0c = _Cell(value_25, True)
        state._global_roots.append(state.global____npm_cache_packages_77ff974cddf37ce0f2_f778a86d0c)
        value_26 = unit_d3902b21be09.fn____npm_cache_packages_77ff974cddf37ce0f2_4e7d767edf(state)
        _roots.operands[-1].append(value_26)
        state.global____npm_cache_packages_77ff974cddf37ce0f2_c16c6dda3f.value = value_26
        value_27 = unit_2bc0b27e3f94.fn____npm_cache_packages_77ff974cddf37ce0f2_c61c872583(state)
        _roots.operands[-1].append(value_27)
        state.global____npm_cache_packages_77ff974cddf37ce0f2_afd67f157c.value = value_27
        value_28 = unit_609a8d483fcd.fn____npm_cache_packages_77ff974cddf37ce0f2_5f159a65c8(state)
        _roots.operands[-1].append(value_28)
        state.global____npm_cache_packages_77ff974cddf37ce0f2_b3e974251f.value = value_28
        value_29 = unit_9efdf695ef3d.fn____npm_cache_packages_77ff974cddf37ce0f2_9efc665b0b(state)
        _roots.operands[-1].append(value_29)
        state.global____npm_cache_packages_77ff974cddf37ce0f2_978b8cd868.value = value_29
        value_30 = unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_3a09e55de4(state)
        _roots.operands[-1].append(value_30)
        state.global____npm_cache_packages_77ff974cddf37ce0f2_a478fc89a0.value = value_30
        value_31 = unit_e2be5241c219.fn____npm_cache_packages_77ff974cddf37ce0f2_b51e8088e3(state)
        _roots.operands[-1].append(value_31)
        state.global____npm_cache_packages_77ff974cddf37ce0f2_08252c2175.value = value_31
        value_32 = unit_9efdf695ef3d.fn____npm_cache_packages_77ff974cddf37ce0f2_73779866b8(state)
        _roots.operands[-1].append(value_32)
        state.global____npm_cache_packages_77ff974cddf37ce0f2_dad38cebab.value = value_32
        value_33 = unit_2bc0b27e3f94.fn____npm_cache_packages_77ff974cddf37ce0f2_181aee22d5(state)
        _roots.operands[-1].append(value_33)
        state.global____npm_cache_packages_77ff974cddf37ce0f2_baa2ea0370.value = value_33
        value_34 = unit_36bf0d881db7.fn____npm_cache_packages_77ff974cddf37ce0f2_b7457a9f2f(state)
        _roots.operands[-1].append(value_34)
        state.global____npm_cache_packages_77ff974cddf37ce0f2_1d0b73d8d1.value = value_34
        value_35 = unit_9efdf695ef3d.fn____npm_cache_packages_77ff974cddf37ce0f2_f6515b80b0(state)
        _roots.operands[-1].append(value_35)
        state.global____npm_cache_packages_77ff974cddf37ce0f2_0ceb060b8a.value = value_35
        value_36 = unit_de913ad79b15.fn____npm_cache_packages_77ff974cddf37ce0f2_d769b54274(state)
        _roots.operands[-1].append(value_36)
        state.global____npm_cache_packages_77ff974cddf37ce0f2_025b7389d6.value = value_36
        value_37 = unit_27d69b177c91.fn____npm_cache_packages_77ff974cddf37ce0f2_7103466cc8(state)
        _roots.operands[-1].append(value_37)
        state.global____npm_cache_packages_77ff974cddf37ce0f2_e85b3a9bbe.value = value_37
        value_38 = unit_2bc0b27e3f94.fn____npm_cache_packages_77ff974cddf37ce0f2_3be233ef1f(state)
        _roots.operands[-1].append(value_38)
        state.global____npm_cache_packages_77ff974cddf37ce0f2_8402dd4b5d.value = value_38
        value_39 = unit_2bc0b27e3f94.fn____npm_cache_packages_77ff974cddf37ce0f2_84b9641d49(state)
        _roots.operands[-1].append(value_39)
        state.global____npm_cache_packages_77ff974cddf37ce0f2_233fc34fa8.value = value_39
        value_40 = unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_9546bc745f(state)
        _roots.operands[-1].append(value_40)
        state.global____npm_cache_packages_77ff974cddf37ce0f2_2bca04daa1.value = value_40
        value_41 = unit_de913ad79b15.fn____npm_cache_packages_77ff974cddf37ce0f2_e59c0e1a43(state)
        _roots.operands[-1].append(value_41)
        state.global____npm_cache_packages_77ff974cddf37ce0f2_c8d09766e0.value = value_41
        value_42 = unit_f240a93cc29d.fn____npm_cache_packages_77ff974cddf37ce0f2_2ea7f7e691(state)
        _roots.operands[-1].append(value_42)
        state.global____npm_cache_packages_77ff974cddf37ce0f2_0e70ab304f.value = value_42
        value_43 = unit_96befe66df6e.fn____npm_cache_packages_77ff974cddf37ce0f2_77f75fa214(state)
        _roots.operands[-1].append(value_43)
        state.global____npm_cache_packages_77ff974cddf37ce0f2_a9daddf5ea.value = value_43
        value_44 = unit_de913ad79b15.fn____npm_cache_packages_77ff974cddf37ce0f2_dab4a34949(state)
        _roots.operands[-1].append(value_44)
        state.global____npm_cache_packages_77ff974cddf37ce0f2_eeed3aa5c6.value = value_44
        value_45 = unit_9efdf695ef3d.fn____npm_cache_packages_77ff974cddf37ce0f2_4edb047b95(state)
        _roots.operands[-1].append(value_45)
        state.global____npm_cache_packages_77ff974cddf37ce0f2_dfa185372c.value = value_45
        value_46 = unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_3fad0efda8(state)
        _roots.operands[-1].append(value_46)
        state.global____npm_cache_packages_77ff974cddf37ce0f2_325694c031.value = value_46
        value_47 = unit_f240a93cc29d.fn____npm_cache_packages_77ff974cddf37ce0f2_f9105dc953(state)
        _roots.operands[-1].append(value_47)
        state.global____npm_cache_packages_77ff974cddf37ce0f2_3361ff0dcc.value = value_47
        value_48 = unit_609a8d483fcd.fn____npm_cache_packages_77ff974cddf37ce0f2_d45a0d44c3(state)
        _roots.operands[-1].append(value_48)
        state.global____npm_cache_packages_77ff974cddf37ce0f2_86321cdbd2.value = value_48
        value_49 = unit_de913ad79b15.fn____npm_cache_packages_77ff974cddf37ce0f2_6ad4baa926(state)
        _roots.operands[-1].append(value_49)
        state.global____npm_cache_packages_77ff974cddf37ce0f2_7ecbc2fbd6.value = value_49
        value_50 = unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_5e8d2914bf(state)
        state.global____npm_cache_packages_77ff974cddf37ce0f2_f778a86d0c.value = value_50

def _initialize(state):
    with state._lock:
        state._require_open()
        if "pcc_npm_immer" in state._packages: return
        if "pcc_npm_immer" in state._package_errors: raise state._package_errors["pcc_npm_immer"]
        initialize_pcc_js(state)
        initialize_pcc_node_runtime(state)
        try:
            _initialize_globals(state)
        except BaseException as error:
            state._package_errors["pcc_npm_immer"] = error
            raise
        state._packages.add("pcc_npm_immer")

class Program:
    def __init__(self, context=None, *, entry_mode=None):
        self.context = _Context(False if entry_mode is None else entry_mode) if context is None else context
        if not isinstance(self.context, _Context): raise TypeError('incompatible execution context')
        if entry_mode is not None and self.context._entry_mode != entry_mode: raise ValueError('context entry role differs')
        with self.context._lock:
            _initialize(self.context)

    def close(self):
        self.context.close()

    def __enter__(self):
        self.context._require_open()
        return self

    def __exit__(self, *ignored):
        self.close()

    def call(self, name, *args):
        state = self.context
        with state._lock:
            state._require_open()
            raise KeyError(name)

    def run(self):
        return None
