{{-- Navbar Component (design.md §4.3) --}}
<nav class="bg-forest-900 sticky top-0 z-50 shadow-lg overflow-hidden" id="main-navbar">
    {{-- Decorative leaf (right side) --}}
    <div class="absolute top-0 right-0 w-40 h-full opacity-10 pointer-events-none">
        <svg viewBox="0 0 160 80" fill="none" class="w-full h-full" preserveAspectRatio="xMaxYMid slice">
            <path d="M120 0C100 20 110 50 130 70C140 55 155 30 160 0Z" fill="#4C8C5C"/>
            <path d="M140 10C125 30 130 55 145 75C155 60 165 40 170 15Z" fill="#1B3A2B"/>
            <path d="M100 5C85 25 95 50 110 65C120 50 130 30 135 5Z" fill="#4C8C5C" opacity="0.6"/>
        </svg>
    </div>

    <div class="relative max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div class="flex items-center justify-between h-18 lg:h-22">

            {{-- Logo + Brand --}}
            <a href="{{ url('/') }}" class="flex items-center gap-4 group shrink-0">
                <img src="{{ asset('images/logo-simatra.png') }}"
                     alt="SIMATRA Logo"
                     class="w-12 h-12 lg:w-14 lg:h-14 rounded-full object-cover ring-2 ring-cream-50/20
                            transition-transform duration-300 group-hover:scale-105">
                <div class="border-l border-cream-100/30 pl-4 hidden sm:block">
                    <span class="block text-cream-50 font-heading text-xl lg:text-2xl font-bold tracking-wide leading-tight">SIMATRA</span>
                    <span class="block text-cream-100/50 text-[10px] lg:text-xs leading-tight mt-0.5">Sistem Informasi Deteksi dan<br>Klasifikasi Satwa Liar Sumatera</span>
                </div>
            </a>

            {{-- Desktop Menu --}}
            <div class="hidden lg:flex items-center gap-1">
                @php
                    $menuItems = [
                        ['url' => '/', 'label' => 'Beranda', 'pattern' => '/'],
                        ['url' => '/tentang', 'label' => 'Tentang', 'pattern' => 'tentang*'],
                        ['url' => '/satwa', 'label' => 'Satwa Liar', 'pattern' => 'satwa*'],
                        ['url' => '/deteksi', 'label' => 'Deteksi', 'pattern' => 'deteksi*'],
                        ['url' => '/peta-biomassa', 'label' => 'MapBiomas', 'pattern' => 'peta-biomassa*'],
                        ['url' => '/kontak', 'label' => 'Kontak', 'pattern' => 'kontak*'],
                    ];
                @endphp

                @foreach ($menuItems as $item)
                    <a href="{{ url($item['url']) }}"
                       class="px-4 py-2 text-sm font-medium rounded-full transition-all duration-300
                              {{ request()->is($item['pattern']) 
                                 ? 'text-cream-50 bg-canopy-500/80' 
                                 : 'text-cream-100/80 hover:text-cream-50 hover:bg-forest-700/50' }}">
                        {{ $item['label'] }}
                    </a>
                @endforeach

                {{-- CTA Button --}}
                <a href="{{ url('/deteksi') }}"
                   class="ml-4 inline-flex items-center gap-2 px-5 py-2.5 bg-canopy-500 text-cream-50 text-sm font-semibold rounded-full
                          hover:bg-forest-700 active:scale-95 transition-all duration-300 shadow-md hover:shadow-lg">
                    <svg class="w-4 h-4" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24">
                        <path stroke-linecap="round" stroke-linejoin="round"
                              d="M6.827 6.175A2.31 2.31 0 015.186 7.23c-.38.054-.757.112-1.134.175C2.999 7.58 2.25 8.507 2.25 9.574V18a2.25 2.25 0 002.25 2.25h15A2.25 2.25 0 0021.75 18V9.574c0-1.067-.75-1.994-1.802-2.169a47.865 47.865 0 00-1.134-.175 2.31 2.31 0 01-1.64-1.055l-.822-1.316a2.192 2.192 0 00-1.736-1.039 48.774 48.774 0 00-5.232 0 2.192 2.192 0 00-1.736 1.039l-.821 1.316z"/>
                        <path stroke-linecap="round" stroke-linejoin="round"
                              d="M16.5 12.75a4.5 4.5 0 11-9 0 4.5 4.5 0 019 0z"/>
                    </svg>
                    Coba Deteksi
                </a>
            </div>

            {{-- Mobile Menu Button --}}
            <button type="button" id="mobile-menu-btn"
                    class="lg:hidden p-2 rounded-lg text-cream-100/80 hover:text-cream-50 hover:bg-forest-700/50
                           transition-all duration-300"
                    aria-label="Toggle menu"
                    aria-expanded="false">
                <svg id="menu-icon-open" class="w-6 h-6" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24">
                    <path stroke-linecap="round" stroke-linejoin="round" d="M4 6h16M4 12h16M4 18h16"/>
                </svg>
                <svg id="menu-icon-close" class="w-6 h-6 hidden" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24">
                    <path stroke-linecap="round" stroke-linejoin="round" d="M6 18L18 6M6 6l12 12"/>
                </svg>
            </button>
        </div>
    </div>

    {{-- Mobile Menu Panel --}}
    <div id="mobile-menu" class="lg:hidden overflow-hidden transition-all duration-300 ease-in-out"
         style="max-height: 0; opacity: 0;">
        <div class="px-4 pb-4 space-y-1 border-t border-forest-700/50">
            @foreach ($menuItems as $item)
                <a href="{{ url($item['url']) }}"
                   class="block px-4 py-3 text-sm font-medium rounded-lg transition-all duration-300
                          {{ request()->is($item['pattern']) 
                             ? 'text-cream-50 bg-canopy-500/80' 
                             : 'text-cream-100/80 hover:text-cream-50 hover:bg-forest-700/50' }}">
                    {{ $item['label'] }}
                </a>
            @endforeach

            <a href="{{ url('/deteksi') }}"
               class="flex items-center justify-center gap-2 mt-2 px-4 py-3 bg-canopy-500 text-cream-50 text-sm font-semibold rounded-lg
                      hover:bg-forest-700 active:scale-95 transition-all duration-300">
                <svg class="w-4 h-4" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24">
                    <path stroke-linecap="round" stroke-linejoin="round"
                          d="M6.827 6.175A2.31 2.31 0 015.186 7.23c-.38.054-.757.112-1.134.175C2.999 7.58 2.25 8.507 2.25 9.574V18a2.25 2.25 0 002.25 2.25h15A2.25 2.25 0 0021.75 18V9.574c0-1.067-.75-1.994-1.802-2.169a47.865 47.865 0 00-1.134-.175 2.31 2.31 0 01-1.64-1.055l-.822-1.316a2.192 2.192 0 00-1.736-1.039 48.774 48.774 0 00-5.232 0 2.192 2.192 0 00-1.736 1.039l-.821 1.316z"/>
                    <path stroke-linecap="round" stroke-linejoin="round"
                          d="M16.5 12.75a4.5 4.5 0 11-9 0 4.5 4.5 0 019 0z"/>
                </svg>
                Coba Deteksi
            </a>
        </div>
    </div>
</nav>

{{-- Mobile menu toggle script --}}
<script>
document.addEventListener('DOMContentLoaded', function () {
    const btn = document.getElementById('mobile-menu-btn');
    const menu = document.getElementById('mobile-menu');
    const iconOpen = document.getElementById('menu-icon-open');
    const iconClose = document.getElementById('menu-icon-close');
    let isOpen = false;

    btn.addEventListener('click', function () {
        isOpen = !isOpen;
        btn.setAttribute('aria-expanded', isOpen);

        if (isOpen) {
            menu.style.maxHeight = menu.scrollHeight + 'px';
            menu.style.opacity = '1';
            iconOpen.classList.add('hidden');
            iconClose.classList.remove('hidden');
        } else {
            menu.style.maxHeight = '0';
            menu.style.opacity = '0';
            iconOpen.classList.remove('hidden');
            iconClose.classList.add('hidden');
        }
    });
});
</script>
