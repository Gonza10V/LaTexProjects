function draw_phaseplane()
    pars = [0, 1, 2];
    figure;
    for i = 1:length(pars)
        subplot(1, length(pars), i);
        hold on;
        plot_nullclines(@fhn, pars(i), -2, 2, 50, -2, 4, 50);
        plot_flow_field(@fhn, pars(i), -2, 2, 10, -2, 4, 10);
        plot_trajectory(@fhn, [0, 0], pars(i), 50, 40, 'k');
        title(sprintf('$I=%d$', pars(i)), 'Interpreter', 'latex');
        hold off;
    end
    xlabel('State $v$', 'Interpreter', 'latex');
    ylabel('State $w$', 'Interpreter', 'latex');
    set(gcf, 'Position', [100, 100, 800, 350]);
end

function dx = fhn(~, x, par)
    epsilon = 0.08;
    v = x(1);
    w = x(2);
    v_dot = v - v^3 / 3 - w + par;
    w_dot = epsilon * (v + 0.7 - 0.8 * w);
    dx = [v_dot; w_dot];
end

function plot_nullclines(func, par, xlo, xhi, nx, ylo, yhi, ny)
    [xx, yy] = meshgrid(linspace(xlo, xhi, nx), linspace(ylo, yhi, ny));
    coords = [xx(:), yy(:)];
    ode_rhs = arrayfun(@(idx) func(0, coords(idx, :)', par), 1:size(coords, 1), 'UniformOutput', false);
    ode_rhs = cell2mat(ode_rhs);
    v_dot = reshape(ode_rhs(1, :), size(xx));
    w_dot = reshape(ode_rhs(2, :), size(yy));
    contour(xx, yy, v_dot, [0 0], 'r'); % v nullcline
    contour(xx, yy, w_dot, [0 0], 'b'); % w nullcline
end

function plot_flow_field(func, par, xlo, xhi, nx, ylo, yhi, ny)
    [xx, yy] = meshgrid(linspace(xlo, xhi, nx), linspace(ylo, yhi, ny));
    coords = [xx(:), yy(:)];
    ode_rhs = arrayfun(@(idx) func(0, coords(idx, :)', par), 1:size(coords, 1), 'UniformOutput', false);
    ode_rhs = cell2mat(ode_rhs);
    v_dot = reshape(ode_rhs(1, :), size(xx));
    w_dot = reshape(ode_rhs(2, :), size(yy));
    quiver(xx, yy, v_dot, w_dot, 'k');
end

function plot_trajectory(func, initial_cond, par, transient_time, sim_time, color)
    % Integrate transient period
    [~, soln] = ode45(@(t, x) func(t, x, par), [-transient_time, 0], initial_cond);
    % Integrate the main period
    [~, soln] = ode45(@(t, x) func(t, x, par), [0, sim_time], soln(end, :));
    plot(soln(:, 1), soln(:, 2), color);
end

% Run the main function
draw_phaseplane();
