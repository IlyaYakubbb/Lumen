#pragma once

#include <concepts>
#include <cstdint>
#include <format>
#include <memory>
#include <source_location>
#include <string_view>
#include <type_traits>

/**
    Thx LifeExe for this log, github: https://github.com/life-exe/LifeExeEngine
*/

namespace Lumen
{
// verbosity ->
enum class LogVerbosity : std::uint8_t
{
    NoLogging,
    Display,
    Warning,
    Error,
    Fatal
};

inline constexpr LogVerbosity c_minVerbosity = LogVerbosity::Display;
inline constexpr LogVerbosity c_maxVerbosity = LogVerbosity::Fatal;

// category ->
struct LogCategory
{
    explicit constexpr LogCategory(std::string_view name) : m_name(name) {}
    constexpr std::string_view name() const { return m_name; }

private:
    std::string_view m_name;
};

// concepts ->
template <typename T>
concept ValidLogCategory = std::same_as<std::remove_cvref_t<T>, LogCategory>;

template <typename T>
concept LoggableMessage = std::convertible_to<T, std::string_view>;

template <LogVerbosity V>
concept ValidVerbosityLevel = V >= LogVerbosity::NoLogging && V <= LogVerbosity::Fatal;

// interface ->
class Logger final
{
public:
    Logger(const Logger&)            = delete;
    Logger& operator=(const Logger&) = delete;
    Logger(Logger&&)                 = delete;
    Logger& operator=(Logger&&)      = delete;

    static Logger& getInstance();

    void log(const LogCategory& category,              //
        LogVerbosity            verbosity,             //
        std::string_view        message,               //
        bool                    showLocation = false,  //
        std::source_location    location     = std::source_location::current()) const;

private:
    Logger();
    ~Logger();

    class Impl;
    std::unique_ptr<Impl> m_impl;
};
}  // namespace Lumen

// macros ->
#define DEFINE_LOG_CATEGORY_STATIC(category) static constexpr ::Lumen::LogCategory category{#category};

#define LUMEN_LOG_IMPL(category, verbosity, showLocation, formatStr, ...)                                                                  \
    do                                                                                                                                     \
    {                                                                                                                                      \
        constexpr auto lumenVerbosity = ::Lumen::LogVerbosity::verbosity;                                                                  \
        static_assert(::Lumen::ValidVerbosityLevel<lumenVerbosity>, "Invalid log verbosity");                                              \
        static_assert(::Lumen::ValidLogCategory<decltype(category)>, "Expected a LogCategory");                                            \
        static_assert(::Lumen::LoggableMessage<decltype(formatStr)>, "Expected a string format");                                          \
        if constexpr (lumenVerbosity >= ::Lumen::c_minVerbosity && lumenVerbosity <= ::Lumen::c_maxVerbosity)                              \
        {                                                                                                                                  \
            ::Lumen::Logger::getInstance().log(category, lumenVerbosity, std::format(formatStr __VA_OPT__(, ) __VA_ARGS__), showLocation); \
        }                                                                                                                                  \
    } while (false)

#define LUMEN_LOG(category, verbosity, ...)       LUMEN_LOG_IMPL(category, verbosity, false, __VA_ARGS__)
#define LUMEN_LOG_DEBUG(category, verbosity, ...) LUMEN_LOG_IMPL(category, verbosity, true, __VA_ARGS__)
