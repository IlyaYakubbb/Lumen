#pragma once

#if defined(_WIN32) && defined(_MSC_VER)
    #include <intrin.h>
    #define LUMEN_PLATFORM_BREAK() __debugbreak()
#elif defined(_WIN32)
    #include <debugapi.h>
    #define LUMEN_PLATFORM_BREAK() ::DebugBreak()
#elif defined(__linux__)
    #include <csignal>
    #define LUMEN_PLATFORM_BREAK() std::raise(SIGTRAP)
#else
    #error "Lumen does not support this platform."
#endif
